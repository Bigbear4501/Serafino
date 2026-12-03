#!/usr/bin/env python3
"""serafino-update-verlauf.py - Update-Verlauf für Eltern (RC2).

Zeigt, wann Updates installiert wurden und ob dabei Fehler aufgetreten sind.
Nur lesend; die Daten kommen aus serafino_status.
"""
import os
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QColor
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel,
                             QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView)

import serafino_status as st

LOGO = "/usr/share/serafino/icons/fino.png"
WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def zeile_text(e):
    return "%s, %s" % (WOCHENTAGE[e["zeit"].weekday()], e["zeit"].strftime("%d.%m.%Y %H:%M"))


class Fenster(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Update-Verlauf")
        self.resize(820, 520)
        if os.path.exists(LOGO):
            self.setWindowIcon(QIcon(LOGO))
        w = QWidget(); self.setCentralWidget(w)
        v = QVBoxLayout(w)
        v.setContentsMargins(18, 14, 18, 14)

        ok, text = st.letztes_update()
        kopf = QLabel(text)
        kopf.setWordWrap(True)
        f = kopf.font(); f.setPointSizeF(f.pointSizeF() * 1.15); f.setBold(True); kopf.setFont(f)
        v.addWidget(kopf)
        v.addWidget(QLabel("Hier steht, wann Updates installiert wurden und ob dabei etwas schiefgegangen ist."))

        verlauf = st.update_verlauf()
        tabelle = QTableWidget(len(verlauf), 4)
        tabelle.setHorizontalHeaderLabels(["Wann", "Wie", "Ergebnis", "Was"])
        tabelle.verticalHeader().setVisible(False)
        tabelle.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        tabelle.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        tabelle.setWordWrap(True)
        for i, e in enumerate(verlauf):
            felder = [zeile_text(e), e["art"], "in Ordnung" if e["ok"] else "Fehler",
                      e["text"] if e["ok"] else (e["fehler"] or e["text"])]
            for j, t in enumerate(felder):
                item = QTableWidgetItem(t)
                if j == 2:
                    item.setForeground(QColor("#2e8a57" if e["ok"] else "#c2412d"))
                    item.setIcon(QIcon.fromTheme("dialog-ok-apply" if e["ok"] else "dialog-warning"))
                tabelle.setItem(i, j, item)
        h = tabelle.horizontalHeader()
        h.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        h.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        h.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        h.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        tabelle.resizeRowsToContents()
        if verlauf:
            v.addWidget(tabelle, 1)
        else:
            leer = QLabel("Es wurde noch kein Update aufgezeichnet.")
            leer.setAlignment(Qt.AlignmentFlag.AlignCenter)
            v.addWidget(leer, 1)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    try:
        import serafino_deutsch; serafino_deutsch.an(app)
    except ImportError:
        pass
    app.setApplicationName("serafino-update-verlauf")
    win = Fenster()
    win.show()
    sys.exit(app.exec())
