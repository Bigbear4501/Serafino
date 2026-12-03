#!/usr/bin/env python3
"""serafino-control-tiles.py - Eltern-Kontrollzentrum als Kachel-Ansicht.

neu mit Qt6 (sieht aus wie KDE). Wird von
serafino-parental-control.sh gestartet, nachdem das Eltern-Passwort
geprüft wurde. Jede Kachel startet ein Serafino-Werkzeug.
"""
import os
import subprocess
import sys

try:
    import serafino_status as sstatus
except ImportError:      # Paket halb aktualisiert: Kontrollzentrum startet trotzdem
    sstatus = None
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QPixmap, QPainter, QFont
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QGridLayout, QLabel, QToolButton, QScrollArea, QSizePolicy, QPushButton)

LOGO = "/usr/share/serafino/icons/fino.png"
BIN = "/usr/local/bin/"
ADMIN = BIN + "serafino-admin-tool.sh"
STATUS = "/var/lib/serafino/sicherung-status"

# Hinweis für einbauen.sh: Konten-Übersicht = serafino-admin-tool.sh konten
# (Symbol aus dem KDE-Thema, Titel, Untertitel, Befehl)
TILES = [
    ("preferences-system-time", "Bildschirmzeit", "Zeiten der Kinder", [BIN + "serafino-bildschirmzeit.py"]),
    ("system-users", "Benutzerkonten", "Kinder anlegen, Passwörter", [BIN + "serafino-manage-users.sh"]),
    ("view-list-details", "Konten-Übersicht", "Alter und Zeiten", [ADMIN, "konten"]),
    ("office-chart-bar", "Nutzung", "Wie lange und womit", [BIN + "serafino-statistik.py"]),
    ("applications-games", "Startbildschirm der Kleinen", "Kacheln für 2 bis 6 Jahre", [BIN + "serafino-kinderstart.py", "--bearbeiten"]),
    ("applications-multimedia", "YouTube Kids", "Selbst starten oder mit Passwort", [BIN + "serafino-youtube-kids-schalter.sh"]),
    ("security-high", "Kinderschutz-Filter", "Webseiten filtern", [BIN + "serafino-toggle-dns-filter.sh"]),
    ("firewall-config", "Firewall", "Netzwerk schützen", [ADMIN, "firewall"]),
    ("plasmadiscover", "App Store", "Programme holen", [BIN + "serafino-store.py"]),
    ("document-save", "Sicherung", "Sichern und wiederherstellen", [ADMIN, "sicherung"]),
    ("system-software-update", "Update-Assistent", "Aktualisieren", [BIN + "serafino-upgrade-assistant.sh"]),
    ("view-history", "Update-Verlauf", "Wann und ob es geklappt hat", [BIN + "serafino-update-verlauf.py"]),
    ("edit-clear-all", "Systembereinigung", "Platz schaffen", [BIN + "serafino-cleanup.sh"]),
    ("printer", "Drucker und Scanner", "Einrichten", ["kcmshell6", "kcm_printer_manager"]),
    ("hwinfo", "Hardware & Treiber", "Nvidia, WLAN, neuer Kernel", [BIN + "serafino-treiber.py"]),
    ("tools-report-bug", "Fehlerdiagnose", "Was ist los?", [BIN + "serafino-diagnose.sh"]),
    ("help-contents", "Hilfe", "Anleitungen und Kontakt", [BIN + "serafino-help.sh"]),
]


def start(cmd):
    try:
        subprocess.Popen(cmd, start_new_session=True)
    except OSError:
        pass


# Ersatz-Symbole, falls ein Name im KDE-Symbolthema fehlt
ERSATZ = {"firewall-config": "security-high", "plasmadiscover": "system-software-install",
          "hwinfo": "cpu", "applications-games": "preferences-desktop-user",
          "office-chart-bar": "view-statistics", "view-history": "document-open-recent", "applications-multimedia": "media-playback-start"}


def kde_icon(name):
    ic = QIcon.fromTheme(name)
    if ic.isNull() and name in ERSATZ:
        ic = QIcon.fromTheme(ERSATZ[name])
    return ic if not ic.isNull() else QIcon.fromTheme("applications-system")


class KlickLogo(QLabel):
    """Easter Egg: 5× schnell auf das Logo tippen → Fino fliegt über den Bildschirm."""
    def __init__(self):
        super().__init__()
        self.klicks = []
        self.setToolTip("Hallo!")

    def mousePressEvent(self, e):
        import time
        jetzt = time.monotonic()
        self.klicks = [t for t in self.klicks if jetzt - t < 3.0] + [jetzt]
        if len(self.klicks) >= 5:
            self.klicks = []
            try:
                subprocess.Popen([BIN + "serafino-fino-flug.py"], start_new_session=True)
            except OSError:
                pass
        super().mousePressEvent(e)


class Tile(QToolButton):
    def __init__(self, icon, title, sub, cmd):
        super().__init__()
        self.setIcon(kde_icon(icon))
        self.setIconSize(QSize(56, 56))
        self.setText("%s\n%s" % (title.replace("&", "&&"), sub))   # „&“ sonst als Tastenkürzel gelesen
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        self.setMinimumSize(170, 150)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setAutoRaise(False)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip(sub)
        f = self.font(); f.setPointSizeF(f.pointSizeF() * 1.05); self.setFont(f)
        self.clicked.connect(lambda: start(cmd))


class Window(QMainWindow):
    @staticmethod
    def status_zeilen():
        """(Symbol, Text, Farbe, Befehl) für Update-Stand und Warnungen; nie ein Fehler, höchstens leer."""
        zeilen = []
        if sstatus is None:
            return zeilen
        try:
            ok, text = sstatus.letztes_update()
            if ok is None:
                zeilen.append(("system-software-update", text, "", None))
            elif ok:
                zeilen.append(("dialog-ok-apply", text, "", [BIN + "serafino-update-verlauf.py"]))
            else:
                zeilen.append(("dialog-warning", text, "#c2412d", [BIN + "serafino-update-verlauf.py"]))
            neu, grund = sstatus.neustart_noetig()
            if neu:
                zeilen.append(("system-reboot", "Bitte den Rechner neu starten: %s Erst danach ist alles auf dem neuesten Stand. "
                               "Das geht im Startmenü unter „Neu starten“." % grund, "#b36b00", None))
            stufe, warn = sstatus.speicher_warnung()
            if stufe:
                zeilen.append(("drive-harddisk", warn, "#c2412d" if stufe == 2 else "#b36b00", None))
        except Exception:
            pass
        return zeilen

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Eltern-Kontrollzentrum")
        self.resize(900, 700)
        if os.path.exists(LOGO):
            self.setWindowIcon(QIcon(LOGO))

        w = QWidget(); self.setCentralWidget(w)
        v = QVBoxLayout(w)
        v.setContentsMargins(22, 18, 22, 16)

        head = QHBoxLayout()
        if os.path.exists(LOGO):
            logo = KlickLogo()
            logo.setPixmap(QIcon(LOGO).pixmap(56, 56))
            head.addWidget(logo)
        t = QLabel("Hallo! Was möchtest du verwalten?")
        f = t.font(); f.setPointSizeF(f.pointSizeF() * 1.5); f.setBold(True); t.setFont(f)
        head.addWidget(t, 1)
        v.addLayout(head)

        # Sicherung auf einen Blick + „Gestern wiederherstellen“
        info = QHBoxLayout()
        try:
            st = open(STATUS).read().strip()
        except OSError:
            st = "noch nicht gelaufen"
        b_ikon = QLabel()
        b_ikon.setPixmap(kde_icon("document-save").pixmap(22, 22))
        info.addWidget(b_ikon)
        self.backup = QLabel("Tägliche Sicherung: " + st)
        self.backup.setWordWrap(True)
        info.addWidget(self.backup, 1)
        undo = QPushButton(QIcon.fromTheme("edit-undo"), "Gestern wiederherstellen …")
        undo.setToolTip("Läuft nach einem Update etwas nicht mehr? Einen älteren Stand zurückholen.")
        undo.clicked.connect(lambda: start([BIN + "serafino-wiederherstellen.py"]))
        info.addWidget(undo)
        v.addLayout(info)

        # RC2: Update-Stand, Neustart-Hinweis, Speicherplatz
        for ikon, text, farbe, klick in self.status_zeilen():
            zeile = QHBoxLayout()
            ik = QLabel(); ik.setPixmap(kde_icon(ikon).pixmap(22, 22))
            zeile.addWidget(ik)
            lab = QLabel(text); lab.setWordWrap(True)
            if farbe:
                lab.setStyleSheet("color: %s;" % farbe)
            zeile.addWidget(lab, 1)
            if klick:
                knopf = QPushButton("Verlauf ansehen")
                knopf.clicked.connect(lambda _=False, c=klick: start(c))
                zeile.addWidget(knopf)
            v.addLayout(zeile)

        grid_w = QWidget()
        grid = QGridLayout(grid_w)
        grid.setSpacing(14)
        cols = 4
        for i, (icon, title, sub, cmd) in enumerate(TILES):
            grid.addWidget(Tile(icon, title, sub, cmd), i // cols, i % cols)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setWidget(grid_w)
        v.addWidget(scroll, 1)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    import serafino_deutsch; serafino_deutsch.an(app)
    app.setApplicationName("serafino-kontrollzentrum")
    app.setDesktopFileName("serafino-parental-control")
    win = Window()
    win.show()
    sys.exit(app.exec())
