#!/usr/bin/env python3
"""Sorgt dafür, dass die Debian-Quellen alle vier Bereiche haben:
main, contrib, non-free, non-free-firmware (seit RC2 Standard bei Serafino –
z. B. für Sauerbraten, Nvidia- und Broadcom-Treiber).
Versteht sources.list (eine Zeile pro Quelle) und das neue Format
(*.sources, „Components:“). Ändert nur Debian-Quellen. Läuft bei jedem
serafino-tools-Update und in „Hardware & Treiber“; ändert nur, was fehlt.
Sicherung der alten Datei in /var/backups/serafino-quellen/ (nicht in
sources.list.d – sonst meldet apt „ungültige Dateinamen-Endung“).
Gibt aus, welche Dateien geändert wurden."""
import glob, os, re, shutil, time

SICHERUNG = "/var/backups/serafino-quellen"

def sichern(f):
    os.makedirs(SICHERUNG, exist_ok=True)
    shutil.copy2(f, os.path.join(SICHERUNG, os.path.basename(f) + ".vor-nonfree." + time.strftime("%Y%m%d%H%M")))

NEU = ["main", "contrib", "non-free", "non-free-firmware"]
geaendert = []

def ergaenzen(teile):
    if all(c in teile for c in NEU):
        return teile, False
    return NEU + [t for t in teile if t not in NEU], True

for f in ["/etc/apt/sources.list"] + glob.glob("/etc/apt/sources.list.d/*.list"):
    try:
        zeilen = open(f, encoding="utf-8").read().splitlines()
    except OSError:
        continue
    neu, anders = [], False
    for z in zeilen:
        m = re.match(r"^(\s*deb(?:-src)?\s+(?:\[[^\]]*\]\s+)?\S*debian\S*\s+\S+)\s+(.+)$", z)
        if m and not z.lstrip().startswith("#"):
            komp, a = ergaenzen(m.group(2).split())
            if a:
                z = m.group(1) + " " + " ".join(komp)
                anders = True
        neu.append(z)
    if anders:
        sichern(f)
        open(f, "w", encoding="utf-8").write("\n".join(neu) + "\n")
        geaendert.append(f)

for f in glob.glob("/etc/apt/sources.list.d/*.sources"):
    try:
        text = open(f, encoding="utf-8").read()
    except OSError:
        continue
    bloecke, anders = text.split("\n\n"), False
    for i, b in enumerate(bloecke):
        if not re.search(r"^URIs:.*debian", b, re.M):
            continue
        m = re.search(r"^Components:\s*(.*)$", b, re.M)
        if m:
            komp, a = ergaenzen(m.group(1).split())
            if a:
                bloecke[i] = b[:m.start()] + "Components: " + " ".join(komp) + b[m.end():]
                anders = True
    if anders:
        sichern(f)
        open(f, "w", encoding="utf-8").write("\n\n".join(bloecke))
        geaendert.append(f)

print(" ".join(geaendert))
