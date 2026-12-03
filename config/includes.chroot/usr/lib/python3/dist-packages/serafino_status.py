"""serafino_status.py - Systemstatus für das Eltern-Kontrollzentrum (RC2).

Liefert vier Dinge, alles nur lesend und ohne Root:
  - letztes_update() / update_verlauf(): wann lief ein Update, mit welchem Ergebnis
  - neustart_noetig(): braucht der Rechner einen Neustart (neuer Kernel o. Ä.)
  - speicher_warnung(): wird die Festplatte knapp
  - internet_da(): gibt es eine Internetverbindung

Quellen: /var/log/apt/history.log(.N.gz), /var/log/unattended-upgrades/unattended-upgrades.log
und /var/lib/serafino/update-verlauf (schreibt serafino-update-worker.sh).
Zum Testen kann die Wurzel mit der Umgebungsvariable SERAFINO_ROOT verschoben werden.
"""
import glob
import gzip
import os
import re
import shutil
import socket
from datetime import datetime

ROOT = os.environ.get("SERAFINO_ROOT", "")

APT_HISTORY = ROOT + "/var/log/apt/history.log"
UNATTENDED_LOG = ROOT + "/var/log/unattended-upgrades/unattended-upgrades.log"
SERAFINO_VERLAUF = ROOT + "/var/lib/serafino/update-verlauf"
REBOOT_REQUIRED = ROOT + "/run/reboot-required"
BOOT = ROOT + "/boot"

# Ab wann gilt der Platz als knapp? (frei auf „/“)
WARN_GB = 5.0
WARN_PROZENT = 10.0
KRITISCH_GB = 1.5
BOOT_WARN_MB = 200


def _zeit(text):
    for fmt in ("%Y-%m-%d  %H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(text.strip(), fmt)
        except ValueError:
            pass
    return None


def _lies(pfad):
    try:
        if pfad.endswith(".gz"):
            with gzip.open(pfad, "rt", encoding="utf-8", errors="replace") as f:
                return f.read()
        with open(pfad, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def _anzahl(feld):
    """„a:amd64 (1, 2), b:amd64 (3, 4)“ → 2"""
    return len(re.findall(r"\([^)]*\)", feld))


def _apt_ereignisse():
    """Aus dem apt-Verlauf: Installationen, Updates, Entfernungen mit Ergebnis."""
    ereignisse = []
    dateien = [APT_HISTORY] + sorted(glob.glob(APT_HISTORY + ".*.gz"))
    for pfad in dateien:
        for block in _lies(pfad).split("\n\n"):
            feld = {}
            for zeile in block.splitlines():
                if ": " in zeile:
                    k, _, v = zeile.partition(": ")
                    feld[k] = v
            if "Start-Date" not in feld:
                continue
            # Eltern interessieren Updates, keine Aufräum- oder Installationsläufe von apt
            if "Upgrade" not in feld and "Error" not in feld:
                continue
            start = _zeit(feld["Start-Date"])
            if start is None:
                continue
            befehl = feld.get("Commandline", "")
            automatisch = "unattended" in befehl
            n_up = _anzahl(feld.get("Upgrade", ""))
            n_neu = _anzahl(feld.get("Install", ""))
            n_weg = _anzahl(feld.get("Remove", "")) + _anzahl(feld.get("Purge", ""))
            teile = []
            if n_up:
                teile.append("%d aktualisiert" % n_up)
            if n_neu:
                teile.append("%d neu installiert" % n_neu)
            if n_weg:
                teile.append("%d entfernt" % n_weg)
            fehler = "Error" in feld or "End-Date" not in feld
            ereignisse.append({
                "zeit": start,
                "art": "automatisch" if automatisch else "von Hand",
                "ok": not fehler,
                "text": ", ".join(teile) if teile else "keine Änderung",
                "fehler": feld.get("Error", "Der Vorgang wurde nicht abgeschlossen.") if fehler else "",
            })
    return ereignisse


def _unattended_fehler():
    """Fehlerzeilen der automatischen Updates (zum Beispiel ohne Internet)."""
    ereignisse = []
    for zeile in _lies(UNATTENDED_LOG).splitlines():
        if " ERROR " not in zeile:
            continue
        t = _zeit(zeile[:19])
        if t is None:
            continue
        text = zeile[24:].strip() if len(zeile) > 24 else zeile
        text = re.sub(r"^ERROR\s+", "", text)
        ereignisse.append({"zeit": t, "art": "automatisch", "ok": False,
                           "text": "Fehler beim automatischen Update", "fehler": text})
    return ereignisse


def _serafino_ereignisse():
    """Zeilen aus update-verlauf: ZEIT|ok|fehler|kein-internet|zu-wenig-platz|TEXT"""
    ereignisse = []
    for zeile in _lies(SERAFINO_VERLAUF).splitlines():
        teile = zeile.split("|", 2)
        if len(teile) < 3:
            continue
        t = _zeit(teile[0])
        if t is None:
            continue
        status, text = teile[1].strip(), teile[2].strip()
        if status == "ok":
            ereignisse.append({"zeit": t, "art": "von Hand", "ok": True,
                               "text": text or "Alles aktuell", "fehler": ""})
        else:
            ereignisse.append({"zeit": t, "art": "von Hand", "ok": False,
                               "text": text, "fehler": text, "grund": status})
    return ereignisse


def _nah(a, b, sekunden=900):
    return abs((a["zeit"] - b["zeit"]).total_seconds()) <= sekunden


def update_verlauf(maximal=50):
    """Alle bekannten Updates, neueste zuerst.

    Läuft ein Update über den Update-Assistenten, kennen apt und Serafino dasselbe Ereignis.
    Dann gilt: Erfolg → das genauere apt-Ereignis, Fehler → die verständlichere Serafino-Meldung.
    """
    apt = _apt_ereignisse()
    eigene = _serafino_ereignisse()
    behalten = []
    for e in eigene:
        gleich = [a for a in apt if a["ok"] == e["ok"] and a["art"] == "von Hand" and _nah(a, e)]
        if e["ok"] and gleich:
            continue                       # apt hat Zahlen, Serafino nur „alles aktuell“
        if not e["ok"]:
            apt = [a for a in apt if a not in gleich]   # Serafino-Text ersetzt die apt-Fehlerzeile
        behalten.append(e)
    alle = apt + behalten + _unattended_fehler()
    alle.sort(key=lambda e: e["zeit"], reverse=True)
    return alle[:maximal]


def letztes_update():
    """Kurzfassung für das Kontrollzentrum: (ok, Text) oder (None, Text), wenn noch nie."""
    verlauf = update_verlauf(1)
    if not verlauf:
        return None, "Noch kein Update gelaufen."
    e = verlauf[0]
    wann = e["zeit"].strftime("%d.%m.%Y %H:%M")
    if e["ok"]:
        return True, "Letztes Update: %s, erfolgreich (%s)." % (wann, e["text"])
    return False, "Letztes Update: %s, fehlgeschlagen. %s" % (wann, e["fehler"] or e["text"])


def _kernel_version(name):
    m = re.match(r"(\d+)\.(\d+)\.(\d+)", name)
    return tuple(int(x) for x in m.groups()) if m else None


def _kernel_abi(name):
    m = re.match(r"\d+\.\d+\.\d+[+-]([^-]+)", name)
    return m.group(1) if m else ""


def neustart_noetig(laufend=None):
    """(True, Grund) oder (False, "")."""
    if os.path.exists(REBOOT_REQUIRED):
        pakete = ""
        try:
            pakete = open(REBOOT_REQUIRED + ".pkgs").read().split()
        except OSError:
            pass
        return True, "Ein Update braucht einen Neustart" + (" (%s)." % ", ".join(pakete[:3]) if pakete else ".")
    laufend = laufend or os.uname().release
    lv = _kernel_version(laufend)
    if lv is None:
        return False, ""
    flavor = laufend.rsplit("-", 1)[-1]
    neuester = None
    for pfad in glob.glob(BOOT + "/vmlinuz-*"):
        name = os.path.basename(pfad)[len("vmlinuz-"):]
        if not name.endswith("-" + flavor):
            continue
        v = _kernel_version(name)
        if v and (neuester is None or v > neuester[0]):
            neuester = (v, name)
    if neuester and neuester[0] > lv:
        return True, "Ein neuer Systemkern ist installiert (%s)." % neuester[1]
    return False, ""


def speicher_warnung():
    """(stufe, Text): stufe 0 = in Ordnung, 1 = knapp, 2 = kritisch."""
    try:
        du = shutil.disk_usage(ROOT + "/" if ROOT else "/")
    except OSError:
        return 0, ""
    frei_gb = du.free / 1024 ** 3
    prozent = 100.0 * du.free / du.total if du.total else 100.0
    if frei_gb < KRITISCH_GB:
        return 2, "Der Speicherplatz ist fast voll (frei: %.1f GB). Updates und Sicherungen können jetzt fehlschlagen. Bitte unter „Systembereinigung“ Platz schaffen." % frei_gb
    if frei_gb < WARN_GB or prozent < WARN_PROZENT:
        return 1, "Der Speicherplatz wird knapp (frei: %.1f GB). Mit „Systembereinigung“ lässt sich Platz schaffen." % frei_gb
    try:
        if os.stat(BOOT).st_dev != os.stat(ROOT + "/" if ROOT else "/").st_dev:
            b = shutil.disk_usage(BOOT)
            if b.free / 1024 ** 2 < BOOT_WARN_MB:
                return 2, "Auf der Startpartition ist kaum noch Platz (frei: %d MB). Neue Systemupdates können dadurch scheitern." % (b.free // 1024 ** 2)
    except OSError:
        pass
    return 0, ""


def internet_da(host="deb.debian.org", port=443, timeout=3.0):
    try:
        with socket.create_connection((host, port), timeout):
            return True
    except OSError:
        return False
