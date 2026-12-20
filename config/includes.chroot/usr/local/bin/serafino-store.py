#!/usr/bin/env python3
"""Serafino App Store - zeigt nur kuratierte Programme (Whitelist).

Oberfläche mit Qt6 (sieht aus wie KDE). Die Logik ist dieselbe wie
in der GTK-Fassung:
Installation bevorzugt als Debian-Paket (apt); nur wenn es kein
Debian-Paket gibt, wird die Flatpak-Version von Flathub genutzt.
Installieren und Entfernen braucht das Passwort eines Administrators (pkexec).
Ein Eintrag mit "bundle" (Liste von Programmnamen) installiert mehrere Programme
auf einmal, z. B. die Gaming-Liste (gp14). Entfernt wird jedes Programm einzeln.

Ersatz: Fehlt PyQt6, startet die alte GTK-Fassung (serafino-store-gtk.py).
"""
import json
import os
import re
import shlex
import subprocess
import sys
import threading

try:
    from PyQt6.QtCore import Qt, QObject, pyqtSignal, QSize
    from PyQt6.QtGui import QIcon, QFont
    from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
                                 QListWidget, QListWidgetItem, QLabel, QPushButton, QLineEdit,
                                 QMessageBox, QFrame, QSizePolicy)
except ImportError:
    gtk = "/usr/local/bin/serafino-store-gtk.py"
    if os.path.exists(gtk):
        os.execv(sys.executable, [sys.executable, gtk] + sys.argv[1:])
    sys.stderr.write("PyQt6 fehlt (python3-pyqt6)\n")
    sys.exit(1)

CATALOG = "/usr/share/serafino/store-apps.json"
LOGO = "/usr/share/serafino/icons/fino.png"
LOG = "/tmp/serafino-store.log"
DGPU = "/usr/local/bin/serafino-dgpu.sh"     # gp18: Spiele-Launcher auf die Nvidia-Karte
BY_NAME = {}                                 # Name -> Eintrag (für die Gaming-Liste)


def is_live():
    """Im Live-Modus lassen sich Flatpaks nicht installieren (zu wenig Platz im RAM)."""
    try:
        return "boot=live" in open("/proc/cmdline").read()
    except OSError:
        return False


LIVE = is_live()


def ist_kinderkonto():
    """Kinderkonten haben ein Profil mit Alter. Programme „nur für Erwachsene“
    (min_age 99, z. B. der Virenscanner) werden ihnen im Store gar nicht gezeigt."""
    try:
        import pwd
        name = pwd.getpwuid(os.getuid()).pw_name
    except Exception:
        return False
    return os.path.exists(os.path.join("/var/lib/serafino/profiles", name))


KIND = ist_kinderkonto()


def helfer(app):
    """Optionales Zusatz-Skript eines Eintrags ("helper"), z. B. für den
    Virenscanner: Flatpak-Oberfläche plus Debian-Paket clamav. Bei Debian-Paketen
    (z. B. Steam) übernimmt das Skript die ganze Installation. Nur Skripte
    aus /usr/local/bin/serafino-* werden akzeptiert."""
    h = app.get("helper") or ""
    if h.startswith("/usr/local/bin/serafino-") and os.path.exists(h):
        return shlex.quote(h)
    return None


def run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True)
    except OSError as e:              # Programm fehlt (z. B. flatpak)
        return subprocess.CompletedProcess(cmd, 127, "", str(e))


def apt_installed(pkg):
    r = run(["dpkg-query", "-W", "-f=${Status}", pkg])
    return r.returncode == 0 and "install ok installed" in r.stdout


def flatpak_installed(ref):
    return run(["flatpak", "info", "--system", ref]).returncode == 0


def apt_removal_set(pkg):
    """Simuliert 'apt-get remove' (ohne root) und liefert die Pakete,
    die dabei mit entfernt würden. pkg darf mehrere Namen (Leerzeichen) enthalten."""
    r = run(["apt-get", "-s", "remove"] + pkg.split())
    if r.returncode != 0:
        return None
    return [line.split()[1] for line in r.stdout.splitlines() if line.startswith("Remv ")]


def pick_source(app):
    """Debian-Paket hat immer Vorrang. Flatpak nur, wenn es für das
    Programm gar kein Debian-Paket gibt (Eintrag ohne "apt")."""
    if app.get("bundle"):
        return "bundle"
    if app.get("apt"):
        return "apt"
    if app.get("flatpak"):
        return "flatpak"
    return None


# 1.1-Schalter: Neues aus 1.1 ist erst sichtbar, wenn 1.1 freigegeben ist
# (Datei FREI_11 kommt mit dem 1.1-Paket) oder der Test-Bereich an ist.
FREI_11 = "/usr/share/serafino/freigabe-1.1"
NEU_11 = (os.path.exists(FREI_11)
          or os.path.exists("/etc/apt/sources.list.d/serafino-test.sources"))


def beschreibung(app):
    """Beschreibung für das 1.1-Layout: eigener Text ("text"), sonst "summary" ohne
    Alters-Zusätze – das Alter steht jetzt im Schild."""
    t = app.get("text") or app["summary"]
    t = re.sub(r"\s*–\s*nur für Eltern(?=, ohne Kinderschutz$)", "", t)
    t = re.sub(r"\s*–\s*nur für Eltern$", "", t)
    t = re.sub(r"\s*\(für Eltern\)$", "", t)
    t = t.replace(", ohne Kinderschutz", " – ohne Kinderschutz")
    return t.replace("E-Mail-Programm (für Eltern und Ältere)", "E-Mail-Programm")


def alter_text(app):
    """Text fürs Altersschild im Store (gp20)."""
    a = app.get("min_age", 0) or 0
    if a >= 99:
        return "Nur für Eltern"
    if a <= 0:
        return "Für alle"
    return "Ab %d Jahren" % a


def mitglieder(app):
    """Programme einer Liste (bundle), die es im Store wirklich gibt."""
    return [BY_NAME[n] for n in app.get("bundle", []) if n in BY_NAME]


def install_teil(app):
    """Shell-Befehle (als root), die ein Programm installieren."""
    h = helfer(app)
    if app["_src"] == "apt":
        if h:
            return "%s install" % h
        return ("export DEBIAN_FRONTEND=noninteractive; apt-get update -qq; "
                "apt-get install -y %s" % " ".join(shlex.quote(p) for p in apt_pkgs(app)))
    teil = "flatpak install -y --system flathub %s" % shlex.quote(app["flatpak"])
    return ("%s && %s install" % (teil, h)) if h else teil


def apt_pkgs(app):
    """„apt“ darf mehrere Pakete enthalten, z. B. "thunderbird thunderbird-l10n-de"
    (Programm plus deutsche Übersetzung). Das erste ist das Programm."""
    return app["apt"].split()


def is_installed(app):
    if app["_src"] == "apt":
        return apt_installed(apt_pkgs(app)[0])
    if app["_src"] == "flatpak":
        return flatpak_installed(app["flatpak"])
    if app["_src"] == "bundle":
        m = mitglieder(app)
        return bool(m) and all(is_installed(a) for a in m)
    return False


FALLBACK_ICONS = {"Internet": "applications-internet", "Spiele": "applications-games",
                  "Grafik": "applications-graphics", "Multimedia": "applications-multimedia",
                  "Büro": "applications-office", "Bildung": "applications-education",
                  "Programmieren": "applications-development",
                  "Dienstprogramme": "applications-utilities"}


def pick_icon(app):
    """Programm-Symbol, sonst ein passendes Kategorie-Symbol (statt Fehler-Bild)."""
    names = [app.get("icon") or "", (app.get("icon") or "").split(".")[-1].lower(),
             FALLBACK_ICONS.get(app.get("category"), "applications-other"),
             "applications-science", "application-x-executable"]
    for n in names:
        if n and QIcon.hasThemeIcon(n):
            return QIcon.fromTheme(n)
    return QIcon.fromTheme("application-x-executable")


class Worker(QObject):
    """Meldet das Ende von Installieren/Entfernen aus dem Hintergrund-Thread."""
    finished = pyqtSignal(object, int, str)


class IkonText(QWidget):
    """Statuszeile: KDE-Symbol links, Text rechts (statt Emojis im Text)."""
    def __init__(self):
        super().__init__()
        h = QHBoxLayout(self)
        h.setContentsMargins(0, 0, 0, 0)
        self.bild = QLabel()
        self.bild.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.bild.hide()
        self.txt = QLabel("")
        self.txt.setWordWrap(True)
        h.addWidget(self.bild)
        h.addWidget(self.txt, 1)

    def setText(self, t, ikon=None):
        self.txt.setText(t)
        if ikon:
            self.bild.setPixmap(QIcon.fromTheme(ikon).pixmap(16, 16))
            self.bild.show()
        else:
            self.bild.hide()

    def text(self):
        return self.txt.text()


class Store(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Serafino App Store")
        self.resize(900, 620)
        if os.path.exists(LOGO):
            self.setWindowIcon(QIcon(LOGO))

        with open(CATALOG, encoding="utf-8") as f:
            apps = json.load(f)
        seen, self.apps = set(), []
        for a in apps:
            a["_src"] = pick_source(a)
            keys = {a["name"].lower()}
            if a.get("apt"):
                keys.add("apt:" + a["apt"].split()[0])
            if a.get("flatpak"):
                keys.add("fp:" + a["flatpak"])
            if KIND and a.get("min_age", 0) >= 99:
                continue
            if a["_src"] and not (keys & seen):
                seen |= keys
                self.apps.append(a)
        BY_NAME.update({a["name"]: a for a in self.apps if a["_src"] != "bundle"})
        self.cats = ["Alle"] + sorted({a["category"] for a in self.apps})
        self.busy = False
        self.worker = Worker()
        self.worker.finished.connect(self.done)

        central = QWidget()
        self.setCentralWidget(central)
        outer = QVBoxLayout(central)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        # Kopf: Titel, Untertitel, Suche
        head = QWidget()
        hl = QHBoxLayout(head)
        hl.setContentsMargins(16, 12, 16, 12)
        titles = QVBoxLayout()
        t = QLabel("Serafino App Store")
        f = t.font(); f.setPointSizeF(f.pointSizeF() * 1.4); f.setBold(True); t.setFont(f)
        titles.addWidget(t)
        titles.addWidget(QLabel("Ausgesuchte Programme für dich"))
        hl.addLayout(titles)
        hl.addStretch(1)
        self.search = QLineEdit()
        self.search.setPlaceholderText("Suchen…")
        self.search.setClearButtonEnabled(True)
        self.search.setMinimumWidth(240)
        self.search.textChanged.connect(self.refresh)
        hl.addWidget(self.search)
        outer.addWidget(head)
        line = QFrame(); line.setFrameShape(QFrame.Shape.HLine); line.setFrameShadow(QFrame.Shadow.Sunken)
        outer.addWidget(line)

        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        self.catlist = QListWidget()
        self.catlist.setFixedWidth(190)
        self.catlist.setStyleSheet("QListWidget::item { padding-left: 12px; }")
        for c in self.cats:
            it = QListWidgetItem(c)
            it.setSizeHint(QSize(180, 40))
            self.catlist.addItem(it)
        self.catlist.currentRowChanged.connect(self.refresh)
        body.addWidget(self.catlist)

        self.applist = QListWidget()
        self.applist.setSelectionMode(QListWidget.SelectionMode.NoSelection)
        self.applist.setVerticalScrollMode(QListWidget.ScrollMode.ScrollPerPixel)
        body.addWidget(self.applist, 1)
        outer.addLayout(body, 1)

        self.status = IkonText()
        self.status.setContentsMargins(14, 6, 14, 8)
        outer.addWidget(self.status)

        self.catlist.setCurrentRow(0)

    # ---------- Liste ----------
    def refresh(self, *_):
        self.applist.clear()
        row = self.catlist.currentRow()
        cat = self.cats[row] if row >= 0 else "Alle"
        q = self.search.text().strip().lower()
        for app in self.apps:
            if cat != "Alle" and app["category"] != cat:
                continue
            if q and q not in (app["name"] + " " + app["summary"]).lower():
                continue
            w = self.make_row(app)
            it = QListWidgetItem()
            it.setSizeHint(w.sizeHint())
            self.applist.addItem(it)
            self.applist.setItemWidget(it, w)

    def make_row(self, app):
        w = QWidget()
        h = QHBoxLayout(w)
        h.setContentsMargins(14, 10, 14, 10)
        h.setSpacing(14)
        icon = QLabel()
        icon.setPixmap(pick_icon(app).pixmap(48, 48))
        icon.setFixedSize(52, 52)
        h.addWidget(icon)

        if NEU_11:   # gp20: Altersschild und verständliche Beschreibung (kommt mit 1.1)
            v = QVBoxLayout()
            v.setSpacing(3)
            # Zeile 1: Name und Altersschild (gp20). Bewusst ohne Ampelfarben – alle
            # Schilder sehen gleich aus, nur der Text unterscheidet sich.
            kopf = QHBoxLayout()
            kopf.setSpacing(8)
            name = QLabel(app["name"])
            f = name.font(); f.setBold(True); name.setFont(f)
            kopf.addWidget(name)
            schild = QLabel(alter_text(app))
            schild.setStyleSheet("QLabel { border: 1px solid palette(mid); border-radius: 9px;"
                                 " padding: 1px 9px; background: palette(alternate-base); }")
            schild.setToolTip("Ab diesem Alter können Kinder das Programm starten."
                              if 0 < app.get("min_age", 0) < 99 else
                              "Kinderkonten sehen und starten dieses Programm nicht."
                              if app.get("min_age", 0) >= 99 else
                              "Alle Kinder können das Programm starten.")
            kopf.addWidget(schild)
            kopf.addStretch(1)
            v.addLayout(kopf)
            # Zeile 2: was das Programm macht
            sub = QLabel(beschreibung(app))
            sub.setWordWrap(True)
            sub.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
            v.addWidget(sub)
            # Zeile 3 (klein, grau): woher es kommt
            quelle = QLabel({"apt": "Debian-Paket", "flatpak": "Flatpak",
                             "bundle": "mehrere Programme auf einmal"}[app["_src"]])
            fq = quelle.font(); fq.setPointSizeF(fq.pointSizeF() * 0.85); quelle.setFont(fq)
            quelle.setStyleSheet("color: palette(placeholder-text);")
            v.addWidget(quelle)
        else:        # bisherige Zeile (1.0)
            v = QVBoxLayout()
            v.setSpacing(2)
            name = QLabel(app["name"])
            f = name.font(); f.setBold(True); name.setFont(f)
            quelle = {"apt": "Debian-Paket", "flatpak": "Flatpak",
                      "bundle": "mehrere Programme auf einmal"}[app["_src"]]
            if app.get("min_age", 0) >= 99:
                quelle += "  ·  nur für Erwachsene"
            elif app.get("min_age"):
                quelle += "  ·  ab %d Jahren" % app["min_age"]
            sub = QLabel("%s  ·  %s" % (app["summary"], quelle))
            sub.setWordWrap(True)
            sub.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
            v.addWidget(name)
            v.addWidget(sub)
        h.addLayout(v, 1)

        if app["_src"] == "bundle" and is_installed(app):
            h.addWidget(QLabel("✓ Alles installiert"))
            h.itemAt(h.count() - 1).widget().setToolTip("Entfernen geht einzeln bei jedem Programm.")
        elif is_installed(app):
            h.addWidget(QLabel("✓ Installiert"))
            rm = QPushButton(QIcon.fromTheme("edit-delete"), "Entfernen")
            rm.clicked.connect(lambda _=False, a=app, b=rm: self.on_remove(a, b))
            h.addWidget(rm)
        elif LIVE and app["_src"] in ("flatpak", "bundle"):
            btn = QPushButton("Nach der Installation verfügbar")
            btn.setEnabled(False)
            btn.setToolTip("Dieses Programm kommt als Flatpak. Flatpaks lassen sich erst "
                           "installieren, wenn Serafino fest auf dem Computer installiert ist.")
            h.addWidget(btn)
        else:
            btn = QPushButton(QIcon.fromTheme("download"), "Installieren")
            btn.clicked.connect(lambda _=False, a=app, b=btn: self.on_install(a, b))
            h.addWidget(btn)
        return w

    # ---------- Fragen ----------
    def ask(self, text, secondary, question=True):
        box = QMessageBox(self)
        box.setWindowTitle("Serafino App Store")
        box.setText("<b>%s</b>" % text.replace("&", "&amp;").replace("<", "&lt;"))
        box.setInformativeText(secondary)
        if question:
            box.setIcon(QMessageBox.Icon.Question)
            ok = box.addButton("Entfernen", QMessageBox.ButtonRole.AcceptRole)
            box.addButton("Abbrechen", QMessageBox.ButtonRole.RejectRole)
        else:
            box.setIcon(QMessageBox.Icon.Information)
            ok = box.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
        box.exec()
        return box.clickedButton() is ok

    # ---------- Installieren / Entfernen ----------
    def on_install(self, app, btn):
        if self.busy:
            return
        if KIND:   # Kinderkonto: erst Fino, dann das Passwort-Fenster für die Eltern
            run(["/usr/local/bin/serafino-kind-hinweis.py", "--installieren"])
        self.busy = True
        btn.setEnabled(False)
        btn.setText("Bitte warten…")
        lange = helfer(app) or app["_src"] == "bundle"
        self.status.setText("%s wird installiert – ein Erwachsener muss das Passwort eingeben.%s"
                           % (app["name"], " Das kann einige Minuten dauern." if lange else ""))
        teile = ([install_teil(a) for a in mitglieder(app) if not is_installed(a)]
                 if app["_src"] == "bundle" else [install_teil(app)])
        skript = "rc=0; " + "".join("{ %s; } || rc=1; " % t for t in teile)
        skript += ("/usr/local/bin/serafino-apply-all-ages.py; "
                   "[ -x /usr/local/bin/serafino-spielzeit.py ] && /usr/local/bin/serafino-spielzeit.py --alle >/dev/null 2>&1; "
                   "[ -x %s ] && %s; exit $rc" % (DGPU, DGPU))
        cmd = ["pkexec", "sh", "-c", skript]
        threading.Thread(target=self.run_logged, args=(cmd, app, "install"), daemon=True).start()

    def on_remove(self, app, btn):
        if self.busy:
            return
        if KIND:
            run(["/usr/local/bin/serafino-kind-hinweis.py", "--entfernen"])
        if app["_src"] == "apt":
            pkgs = apt_pkgs(app)
            would = apt_removal_set(" ".join(pkgs))
            if would is None or pkgs[0] not in [p.split(":")[0] for p in would]:
                self.ask("%s kann nicht entfernt werden" % app["name"],
                         "Das Programm gehört zum Grundsystem von Serafino.", question=False)
                return
            others = [p for p in would if p.split(":")[0] not in pkgs]
            if others:
                self.ask("%s kann nicht einzeln entfernt werden" % app["name"],
                         "Dabei würden auch andere Programme oder Systemteile entfernt:\n%s"
                         % ", ".join(others[:12]) + (" …" if len(others) > 12 else ""),
                         question=False)
                return
        if not self.ask("%s entfernen?" % app["name"],
                        "Das Programm wird für alle Konten entfernt. Gespeicherte Dateien "
                        "(zum Beispiel Bilder oder Dokumente) bleiben erhalten. "
                        "Ein Erwachsener muss gleich das Passwort eingeben."):
            return
        self.busy = True
        btn.setEnabled(False)
        btn.setText("Bitte warten…")
        self.status.setText("%s wird entfernt – ein Erwachsener muss das Passwort eingeben." % app["name"])
        if app["_src"] == "apt" and helfer(app):
            cmd = ["pkexec", "sh", "-c",
                   "%s remove; rc=$?; /usr/local/bin/serafino-apply-all-ages.py; "
                   "[ -x %s ] && %s; exit $rc" % (helfer(app), DGPU, DGPU)]
        elif app["_src"] == "apt":
            cmd = ["pkexec", "sh", "-c",
                   "export DEBIAN_FRONTEND=noninteractive; "
                   "apt-get remove -y --no-auto-remove %s; rc=$?; "
                   "/usr/local/bin/serafino-apply-all-ages.py; exit $rc"
                   % " ".join(shlex.quote(p) for p in apt_pkgs(app))]
        else:
            extra = ("[ $rc -eq 0 ] && %s remove; " % helfer(app)) if helfer(app) else ""
            cmd = ["pkexec", "sh", "-c",
                   "flatpak uninstall -y --system %s; rc=$?; %s"
                   "[ $rc -eq 0 ] && flatpak uninstall -y --system --unused; "
                   "/usr/local/bin/serafino-apply-all-ages.py; exit $rc" % (shlex.quote(app["flatpak"]), extra)]
        threading.Thread(target=self.run_logged, args=(cmd, app, "remove"), daemon=True).start()

    def run_logged(self, cmd, app, action):
        r = run(cmd)
        try:
            with open(LOG, "a") as f:
                f.write("$ %s\n%s\n%s\n" % (" ".join(cmd), r.stdout[-3000:], r.stderr[-3000:]))
        except OSError:
            pass
        self.worker.finished.emit(app, r.returncode, action)   # zurück in den Haupt-Thread

    def done(self, app, rc, action):
        self.busy = False
        if rc == 0:
            self.status.setText(("%s wurde entfernt." if action == "remove"
                                 else "%s ist jetzt installiert.") % app["name"], "data-success")
        elif rc in (126, 127):
            self.status.setText("Abgebrochen – es wurde nichts geändert.")
        elif action == "remove":
            self.status.setText("Entfernen fehlgeschlagen. Details: " + LOG, "data-warning")
        else:
            self.status.setText("Installation fehlgeschlagen. Details: " + LOG, "data-warning")
        self.refresh()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("serafino-store")
    app.setDesktopFileName("serafino-store")
    win = Store()
    win.show()
    sys.exit(app.exec())
