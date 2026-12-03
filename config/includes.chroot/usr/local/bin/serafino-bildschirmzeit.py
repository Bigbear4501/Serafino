#!/usr/bin/env python3
"""serafino-bildschirmzeit.py - Bildschirmzeit der Kinder (Eltern-Dashboard).

eigenes Qt-Fenster statt der Timekpr-Oberfläche. Timekpr-nExT
bleibt der Unterbau (es zählt die Zeit und sperrt), ist im Startmenü aber
ausgeblendet.

Pro Kind zwei Zeiten (RC2):
  • Bildschirmzeit – alles am Computer, auch Lernen, Malen, Schreiben
  • Spielzeit – nur Spiele, YouTube Kids und Firefox (ein Teil der Bildschirmzeit)
Dazu:
  • heute schon genutzt / heute noch übrig (beide Zeiten)
  • Montag–Freitag und Samstag–Sonntag (in Minuten), erlaubte Uhrzeit (von – bis)
  • „+15/+30/+60 Min. heute“ für Bildschirmzeit, Spielzeit oder beides

Läuft als angemeldeter Erwachsener; Timekpr-Befehle gehen über
pkexec serafino-root-helper (Passwort einmal, dann ein paar Minuten gemerkt).
Ersatz: Fehlt PyQt6, öffnet sich die Timekpr-Oberfläche.
"""
import os
import re
import subprocess
import sys

try:
    from PyQt6.QtCore import Qt
    from PyQt6.QtGui import QIcon
    from PyQt6.QtWidgets import (QApplication, QCheckBox, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                                 QGridLayout, QLabel, QPushButton, QListWidget, QListWidgetItem,
                                 QSpinBox, QGroupBox, QMessageBox, QSplitter, QComboBox)
except ImportError:
    os.execvp("/usr/local/bin/serafino-admin-tool.sh",
              ["serafino-admin-tool.sh", "bildschirmzeit-timekpr"])

LOGO = "/usr/share/serafino/icons/fino.png"
PROFDIR = "/var/lib/serafino/profiles"
HELPER = ["pkexec", "/usr/local/bin/serafino-root-helper"]


def run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True)
    except OSError as e:
        return subprocess.CompletedProcess(cmd, 127, "", str(e))


def kids():
    out = []
    try:
        names = sorted(os.listdir(PROFDIR))
    except OSError:
        return out
    for n in names:
        try:
            age = int(open(os.path.join(PROFDIR, n)).read().strip())
        except (OSError, ValueError):
            continue
        if run(["id", n]).returncode == 0:
            full = ""
            try:
                import pwd
                full = pwd.getpwnam(n).pw_gecos.split(",")[0]
            except KeyError:
                pass
            out.append((n, full or n, age))
    return out


def parse_info(text):
    info = {}
    for line in text.splitlines():
        m = re.match(r"\s*([A-Z_0-9]+)\s*[:=]\s*(.*)$", line)
        if m:
            info[m.group(1)] = m.group(2).strip()
    return info


def first_int(info, *keys):
    for k in keys:
        v = info.get(k)
        if v is not None:
            m = re.match(r"-?\d+", v)
            if m:
                return int(m.group(0))
    return None


def fmt(sec):
    if sec is None:
        return "–"
    sec = max(0, sec)
    h, m = divmod(sec // 60, 60)
    return "%d Std. %02d Min." % (h, m) if h else "%d Min." % m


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


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bildschirmzeit")
        self.resize(820, 560)
        if os.path.exists(LOGO):
            self.setWindowIcon(QIcon(LOGO))
        self.user = None

        w = QWidget(); self.setCentralWidget(w)
        v = QVBoxLayout(w)
        v.setContentsMargins(18, 16, 18, 14)
        kopf = QHBoxLayout()
        kopf_ikon = QLabel()
        kopf_ikon.setPixmap(QIcon.fromTheme("preferences-system-time", QIcon.fromTheme("chronometer")).pixmap(32, 32))
        kopf.addWidget(kopf_ikon)
        title = QLabel("Bildschirmzeit")
        f = title.font(); f.setPointSizeF(f.pointSizeF() * 1.35); f.setBold(True); title.setFont(f)
        kopf.addWidget(title)
        kopf.addStretch(1)
        v.addLayout(kopf)

        split = QSplitter()
        v.addWidget(split, 1)

        self.list = QListWidget()
        self.list.setMinimumWidth(200)
        split.addWidget(self.list)

        right = QWidget(); rv = QVBoxLayout(right); rv.setContentsMargins(12, 0, 0, 0)
        self.name = QLabel("")
        f = self.name.font(); f.setPointSizeF(f.pointSizeF() * 1.2); f.setBold(True); self.name.setFont(f)
        rv.addWidget(self.name)

        today = QGroupBox("Heute")
        tg = QGridLayout(today)
        for c, t in enumerate(("", "Schon genutzt", "Noch übrig"), start=0):
            if t:
                lb = QLabel("<b>%s</b>" % t); tg.addWidget(lb, 0, c)
        tg.addWidget(QLabel("Bildschirmzeit:"), 1, 0)
        self.spent = QLabel("–"); tg.addWidget(self.spent, 1, 1)
        self.left = QLabel("–")
        f = self.left.font(); f.setBold(True); self.left.setFont(f)
        tg.addWidget(self.left, 1, 2)
        tg.addWidget(QLabel("Spielzeit:"), 2, 0)
        self.s_spent = QLabel("–"); tg.addWidget(self.s_spent, 2, 1)
        self.s_left = QLabel("–"); self.s_left.setFont(f)
        tg.addWidget(self.s_left, 2, 2)
        extra = QHBoxLayout()
        self.fuer = QComboBox()
        self.fuer.addItem("Bildschirm- und Spielzeit", "beides")
        self.fuer.addItem("nur Bildschirmzeit", "bildschirm")
        self.fuer.addItem("nur Spielzeit", "spiel")
        extra.addWidget(self.fuer)
        for mins in (15, 30, 60):
            b = QPushButton(QIcon.fromTheme("list-add"), "+%d Min." % mins)
            b.clicked.connect(lambda _=False, m=mins: self.add_today(m))
            extra.addWidget(b)
        extra.addStretch(1)
        tg.addLayout(extra, 3, 0, 1, 3)
        rv.addWidget(today)

        rules = QGroupBox("Regeln")
        rg = QGridLayout(rules)
        rg.addWidget(QLabel("<b>Bildschirmzeit</b>"), 0, 1)
        rg.addWidget(QLabel("<b>davon Spielzeit</b>"), 0, 2)
        rg.addWidget(QLabel("Montag bis Freitag:"), 1, 0)
        rg.addWidget(QLabel("Samstag und Sonntag:"), 2, 0)
        def feld():
            sb = QSpinBox(); sb.setRange(0, 1440); sb.setSingleStep(15); sb.setSuffix(" Min.")
            return sb
        self.wd, self.we, self.swd, self.swe = feld(), feld(), feld(), feld()
        rg.addWidget(self.wd, 1, 1); rg.addWidget(self.we, 2, 1)
        rg.addWidget(self.swd, 1, 2); rg.addWidget(self.swe, 2, 2)
        erkl = QLabel("Bildschirmzeit: alles am Computer, auch Lernen, Malen und Schreiben. "
                      "Spielzeit: nur Spiele, YouTube Kids und Firefox – ist sie um, schließen sich diese, "
                      "Lernen und Malen gehen weiter.")
        erkl.setWordWrap(True); erkl.setStyleSheet("color:palette(placeholder-text)")
        rg.addWidget(erkl, 3, 0, 1, 3)
        rg.addWidget(QLabel("Erlaubt von:"), 4, 0)
        hrow = QHBoxLayout()
        self.h_from = QSpinBox(); self.h_from.setRange(0, 23); self.h_from.setSuffix(" Uhr")
        self.h_to = QSpinBox(); self.h_to.setRange(1, 24); self.h_to.setSuffix(" Uhr")
        hrow.addWidget(self.h_from); hrow.addWidget(QLabel("bis")); hrow.addWidget(self.h_to); hrow.addStretch(1)
        rg.addLayout(hrow, 4, 1, 1, 2)
        # be16: Pausen-Erinnerung
        self.pausen = QCheckBox("Fino erinnert an Pausen (alle 30–45 Minuten aufstehen)")
        rg.addWidget(self.pausen, 5, 0, 1, 3)
        self.save = QPushButton(QIcon.fromTheme("document-save"), "Regeln speichern")
        self.save.clicked.connect(self.save_rules)
        rg.addWidget(self.save, 6, 2, alignment=Qt.AlignmentFlag.AlignRight)
        rv.addWidget(rules)
        rv.addStretch(1)

        self.status = IkonText()
        rv.addWidget(self.status)
        split.addWidget(right)
        split.setStretchFactor(1, 1)

        bottom = QHBoxLayout()
        expert = QPushButton(QIcon.fromTheme("preferences-system-time"), "Timekpr öffnen")
        expert.setToolTip("Für Fortgeschrittene: alle Einstellungen von Timekpr-nExT")
        expert.clicked.connect(lambda: subprocess.Popen(
            ["/usr/local/bin/serafino-admin-tool.sh", "bildschirmzeit-timekpr"]))
        refresh = QPushButton(QIcon.fromTheme("view-refresh"), "Aktualisieren")
        refresh.clicked.connect(self.load)
        bottom.addWidget(refresh); bottom.addStretch(1); bottom.addWidget(expert)
        v.addLayout(bottom)

        self.list.currentRowChanged.connect(self.load)
        self.kids = kids()
        for n, full, age in self.kids:
            it = QListWidgetItem(QIcon.fromTheme("user-identity"), "%s  (%d Jahre)" % (full, age))
            it.setData(Qt.ItemDataRole.UserRole, n)
            self.list.addItem(it)
        if self.kids:
            self.list.setCurrentRow(0)
        else:
            self.name.setText("Es gibt noch keine Kinderkonten.")
            self.status.setText("Kinderkonten legst du im Kontrollzentrum unter „Benutzerkonten“ an.")
            for wdg in (today, rules):
                wdg.setEnabled(False)

    # ---------- Laden / Speichern ----------
    def load(self, *_):
        it = self.list.currentItem()
        if not it:
            return
        self.user = it.data(Qt.ItemDataRole.UserRole)
        self.name.setText(it.text())
        r = run(HELPER + ["tk-info", self.user])
        if r.returncode in (126, 127):
            self.status.setText("Abgebrochen – ohne Eltern-Passwort lässt sich die Bildschirmzeit nicht anzeigen.")
            return
        info = parse_info(r.stdout)
        self.spent.setText(fmt(first_int(info, "ACTUAL_TIME_SPENT_DAY", "TIME_SPENT_DAY")))
        self.left.setText(fmt(first_int(info, "ACTUAL_TIME_LEFT_DAY", "TIME_LEFT_DAY")))
        lim = [x for x in info.get("LIMITS_PER_WEEKDAYS", "").split(";") if x.strip().isdigit()]
        if len(lim) >= 7:
            self.wd.setValue(int(lim[0]) // 60)
            self.we.setValue(int(lim[5]) // 60)
        slim = [x for x in info.get("PLAYTIME_LIMITS_PER_WEEKDAYS", "").split(";") if x.strip().isdigit()]
        if len(slim) >= 7:
            self.swd.setValue(min(int(slim[0]) // 60, 1440))
            self.swe.setValue(min(int(slim[5]) // 60, 1440))
        if info.get("PLAYTIME_ENABLED") == "True":
            self.s_spent.setText(fmt(first_int(info, "PLAYTIME_SPENT_DAY")))
            self.s_left.setText(fmt(first_int(info, "ACTUAL_PLAYTIME_LEFT_DAY", "PLAYTIME_LEFT_DAY")))
        else:
            self.s_spent.setText("–"); self.s_left.setText("–")
        hours = [int(m.group(1)) for h in info.get("ALLOWED_HOURS_1", "").split(";")
                 for m in [re.match(r"\s*(\d+)", h)] if m]
        if hours:
            self.h_from.setValue(min(hours))
            self.h_to.setValue(max(hours) + 1)
        self.pausen.setChecked(not os.path.exists(os.path.join("/var/lib/serafino/keine-pausen", self.user)))
        self.status.setText("" if r.returncode == 0 else "Timekpr hat keine Daten geliefert.",
                            None if r.returncode == 0 else "data-warning")

    def save_rules(self):
        if not self.user:
            return
        a, b = self.h_from.value(), self.h_to.value()
        if b <= a:
            QMessageBox.warning(self, "Bildschirmzeit", "„bis“ muss später sein als „von“.")
            return
        if self.swd.value() > self.wd.value() or self.swe.value() > self.we.value():
            QMessageBox.warning(self, "Bildschirmzeit",
                                "Die Spielzeit ist ein Teil der Bildschirmzeit und kann nicht größer sein.")
            return
        hours = ";".join(str(h) for h in range(a, b))
        r1 = run(HELPER + ["tk-limits", self.user, str(self.wd.value() * 60), str(self.we.value() * 60)])
        r2 = run(HELPER + ["tk-hours", self.user, hours]) if r1.returncode == 0 else r1
        if r2.returncode == 0:
            r2 = run(HELPER + ["tk-playlimits", self.user, str(self.swd.value() * 60), str(self.swe.value() * 60)])
        if r2.returncode == 0:
            r2 = run(HELPER + ["spielzeit", self.user, "an"])
        if r2.returncode == 0:
            r2 = run(HELPER + ["pausen", self.user, "an" if self.pausen.isChecked() else "aus"])
        self.load()
        if r1.returncode == 0 and r2.returncode == 0:
            self.status.setText("Gespeichert.", "data-success")
        elif r1.returncode in (126, 127):
            self.status.setText("Abgebrochen – es wurde nichts geändert.")
        else:
            self.status.setText("Speichern hat nicht geklappt: " + (r2.stderr or r1.stderr).strip()[:200], "data-warning")

    def add_today(self, mins):
        if not self.user:
            return
        wahl = self.fuer.currentData()
        befehl = {"beides": "tk-beides", "bildschirm": "tk-extra", "spiel": "tk-playextra"}[wahl]
        r = run(HELPER + [befehl, self.user, str(mins * 60)])
        if r.returncode == 0:
            self.load()
            was = {"beides": "Bildschirm- und Spielzeit", "bildschirm": "Bildschirmzeit", "spiel": "Spielzeit"}[wahl]
            self.status.setText("%d Minuten mehr %s für heute." % (mins, was), "data-success")
        elif r.returncode in (126, 127):
            self.status.setText("Abgebrochen – es wurde nichts geändert.")
        else:
            self.status.setText("Hat nicht geklappt: " + r.stderr.strip()[:200], "data-warning")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    import serafino_deutsch; serafino_deutsch.an(app)
    app.setApplicationName("serafino-bildschirmzeit")
    win = Window()
    win.show()
    sys.exit(app.exec())
