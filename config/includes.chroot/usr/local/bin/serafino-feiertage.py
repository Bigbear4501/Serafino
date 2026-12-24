#!/usr/bin/env python3
"""Überraschung: Feiertage mit Fino (nicht in Handbuch/Release Notes).

24.–26. Dezember: Fino mit Weihnachtsmütze, es schneit, „Frohe Weihnachten!“
31. Dezember:     Feuerwerk, „Guten Rutsch!“
1. Januar:        Feuerwerk, „Frohes neues Jahr!“

Läuft beim Anmelden (Autostart, --auto), nur in Kinderkonten (nicht Gruppe
sudo), einmal pro Tag: Merker ~/.local/state/serafino/feiertag-JJJJ-MM-TT.
Hat das Kind am selben Tag Geburtstag, kommt erst der Geburtstagsgruß.

Testen (Eltern): serafino-feiertage.py --test weihnachten|silvester|neujahr
"""
import datetime
import grp
import math
import os
import pwd
import random
import subprocess
import sys
import time

from PyQt6.QtCore import Qt, QTimer, QPointF
from PyQt6.QtGui import QPainter, QPixmap, QColor, QFont, QLinearGradient
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

FINO = "/usr/share/serafino/fino/fino.png"
FINO_WEIHNACHTEN = "/usr/share/serafino/fino/fino-weihnachten.png"
FARBEN = ["#ff5d8f", "#ffd23f", "#4cc9f0", "#7bd389", "#ff9f1c", "#b388ff", "#ffffff"]


def ich():
    return pwd.getpwuid(os.getuid()).pw_name


def vorname(user):
    try:
        g = pwd.getpwnam(user).pw_gecos.split(",")[0].strip()
        return (g or user).split()[0]
    except KeyError:
        return user


def ist_eltern(user):
    try:
        return user in grp.getgrnam("sudo").gr_mem
    except KeyError:
        return False


def welcher(heute):
    if heute.month == 12 and heute.day in (24, 25, 26):
        return "weihnachten"
    if heute.month == 12 and heute.day == 31:
        return "silvester"
    if heute.month == 1 and heute.day == 1:
        return "neujahr"
    return None


TEXTE = {
    "weihnachten": ("Frohe Weihnachten, %s!", "Fino wünscht dir schöne Feiertage!",
                    "Frohe Weihnachten, %s! Fino wünscht dir schöne Feiertage!"),
    "silvester": ("Guten Rutsch, %s!", "Heute ist der letzte Tag im Jahr!",
                  "Guten Rutsch, %s! Heute ist der letzte Tag im Jahr!"),
    "neujahr": ("Frohes neues Jahr, %s!", "Fino freut sich auf ein tolles Jahr mit dir!",
                "Frohes neues Jahr, %s! Fino freut sich auf ein tolles Jahr mit dir!"),
}


def sprich(text):
    for cmd in (["espeak-ng", "-v", "de", "-s", "140", text], ["spd-say", "-l", "de", text]):
        try:
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
        except OSError:
            continue


class Feiertag(QWidget):
    def __init__(self, art, name):
        super().__init__()
        self.art = art
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setWindowTitle(TEXTE[art][0] % name)
        self.flocken = []
        self.funken = []
        self.naechster = 0
        lay = QVBoxLayout(self)
        lay.setContentsMargins(40, 40, 40, 40)
        lay.addStretch(1)
        bild = QLabel()
        pm = QPixmap(FINO_WEIHNACHTEN if art == "weihnachten" else FINO)
        if pm.isNull():
            pm = QPixmap(FINO)
        if not pm.isNull():
            bild.setPixmap(pm.scaledToHeight(min(420, int(QApplication.primaryScreen().size().height() * 0.45)),
                                             Qt.TransformationMode.SmoothTransformation))
        bild.setAlignment(Qt.AlignmentFlag.AlignCenter)
        bild.setStyleSheet("background:transparent")
        lay.addWidget(bild)
        gross = QLabel(TEXTE[art][0] % name)
        f = QFont(self.font()); f.setPointSizeF(f.pointSizeF() * 3.2); f.setBold(True)
        gross.setFont(f)
        gross.setWordWrap(True)
        gross.setAlignment(Qt.AlignmentFlag.AlignCenter)
        gross.setStyleSheet("color:#ffffff; background:transparent")
        lay.addWidget(gross)
        klein = QLabel(TEXTE[art][1])
        f2 = QFont(self.font()); f2.setPointSizeF(f2.pointSizeF() * 1.6)
        klein.setFont(f2)
        klein.setAlignment(Qt.AlignmentFlag.AlignCenter)
        klein.setStyleSheet("color:#dbe8f7; background:transparent")
        lay.addWidget(klein)
        lay.addSpacing(24)
        knopf = QPushButton("Danke, Fino!")
        knopf.setFont(f2)
        knopf.setMinimumHeight(70)
        knopf.setMaximumWidth(420)
        knopf.setStyleSheet("QPushButton{background:#2e8a57;color:white;border:none;border-radius:20px;padding:10px 30px}"
                            "QPushButton:pressed{background:#24724a}")
        knopf.clicked.connect(self.close)
        lay.addWidget(knopf, 0, Qt.AlignmentFlag.AlignCenter)
        lay.addStretch(1)
        t = QTimer(self)
        t.timeout.connect(self.tick)
        t.start(30)
        QTimer.singleShot(60000, self.close)      # nach einer Minute von selbst zu

    # ---- Schnee
    def flocke(self, oben=True):
        w, h = max(1, self.width()), max(1, self.height())
        return [random.uniform(0, w), random.uniform(-h * 0.2, 0) if oben else random.uniform(0, h),
                random.uniform(0.8, 2.6), random.uniform(0, 6.28), random.uniform(2.5, 7)]

    # ---- Feuerwerk
    def rakete(self):
        w, h = max(1, self.width()), max(1, self.height())
        x, y = random.uniform(w * 0.1, w * 0.9), random.uniform(h * 0.08, h * 0.45)
        farbe = random.choice(FARBEN)
        for i in range(46):
            a = 2 * math.pi * i / 46 + random.uniform(-0.05, 0.05)
            v = random.uniform(2.5, 6.0)
            self.funken.append([x, y, math.cos(a) * v, math.sin(a) * v, 1.0, farbe])

    def tick(self):
        if self.art == "weihnachten":
            if not self.flocken and self.width() > 10:
                self.flocken = [self.flocke(oben=False) for _ in range(160)]
            for k in self.flocken:
                k[1] += k[2]; k[3] += 0.03; k[0] += math.sin(k[3]) * 0.6
                if k[1] > self.height() + 10:
                    k[:] = self.flocke()
        else:
            self.naechster -= 30
            if self.naechster <= 0 and self.width() > 10:
                self.rakete()
                self.naechster = random.randint(350, 800)
            for s in self.funken:
                s[0] += s[2]; s[1] += s[3]; s[3] += 0.07; s[2] *= 0.985; s[4] -= 0.012
            self.funken = [s for s in self.funken if s[4] > 0]
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        g = QLinearGradient(0, 0, 0, self.height())
        g.setColorAt(0, QColor("#0f1f3a")); g.setColorAt(1, QColor("#2b4a76"))
        p.fillRect(self.rect(), g)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)
        if self.art == "weihnachten":
            for x, y, _, _, r in self.flocken:
                c = QColor("#ffffff"); c.setAlphaF(0.55 + r / 20)
                p.setBrush(c); p.drawEllipse(QPointF(x, y), r, r)
        else:
            for x, y, _, _, leben, farbe in self.funken:
                c = QColor(farbe); c.setAlphaF(max(0.0, min(1.0, leben)))
                p.setBrush(c); p.drawEllipse(QPointF(x, y), 3.2, 3.2)

    def keyPressEvent(self, e):
        if e.key() in (Qt.Key.Key_Escape, Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space):
            self.close()


def geburtstag_laeuft(user):
    try:
        r = subprocess.run(["pgrep", "-u", user, "-f", "serafino-geburtstag.py"],
                           capture_output=True, timeout=5)
        return r.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def main():
    args = sys.argv[1:]
    user = ich()
    heute = datetime.date.today()
    if "--test" in args:
        rest = [a for a in args if a in TEXTE]
        art = rest[0] if rest else "weihnachten"
    else:
        art = welcher(heute)
        if art is None or ist_eltern(user):
            return 0
        d = os.path.join(os.path.expanduser("~"), ".local", "state", "serafino")
        m = os.path.join(d, "feiertag-%s" % heute.isoformat())
        if os.path.exists(m):
            return 0
        try:
            os.makedirs(d, exist_ok=True)
            open(m, "w").write(art + "\n")
        except OSError:
            pass
        for _ in range(120):                 # Geburtstagsgruß hat Vorrang
            if not geburtstag_laeuft(user):
                break
            time.sleep(1)
    app = QApplication(sys.argv)
    try:
        import serafino_deutsch; serafino_deutsch.an(app)
    except ImportError:
        pass
    app.setDesktopFileName("serafino-feiertage")
    name = vorname(user)
    w = Feiertag(art, name)
    w.showFullScreen()
    QTimer.singleShot(800, lambda: sprich(TEXTE[art][2] % name))
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
