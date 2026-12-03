#!/usr/bin/env python3
"""serafino-spielzeit.py - zwei Zeiten: Bildschirmzeit und Spielzeit (RC2).

Timekpr-nExT zählt die BILDSCHIRMZEIT – jede Minute am Computer, auch
Lernen, Malen und Schreiben. Dazu kommt die SPIELZEIT („PlayTime“ von
Timekpr, normaler Modus ohne „Override“): Sie läuft nur, solange ein Spiel,
YouTube Kids oder Firefox offen ist, und ist kleiner als die Bildschirmzeit.
Ist die Spielzeit um, schließt Timekpr Spiele, Videos und Firefox; Lernen und
Malen gehen weiter, bis die Bildschirmzeit um ist.

  serafino-spielzeit.py --alle          alle Kinderkonten anwenden (root)
  serafino-spielzeit.py KIND [an]       ein Kind anwenden (root)
  serafino-spielzeit.py --liste         zeigen, was als Spiel zählt

Was zählt, wird aus dem Startmenü gelesen (Kategorie „Game“ ohne „Education“)
und nach jeder Installation neu angewendet (APT-Hook, App Store).

Umstellung von früher (einmal pro Kind, Merker in /var/lib/serafino/zwei-zeiten/): Bisher
lief die eingestellte Zeit nur bei Spielen ab („Lernprogramme zählen nicht“).
Der bisherige Wert wird darum zur Spielzeit, die Bildschirmzeit kommt aus der
Alters-Tabelle und ist nie kleiner als die Spielzeit. Hatten Eltern „alles
zählt“ eingestellt, bleibt ihr Wert die Bildschirmzeit und die Spielzeit
bekommt denselben Wert.
"""
import configparser
import glob
import os
import re
import subprocess
import sys

PROFDIR = "/var/lib/serafino/profiles"
AUS_DIR = "/var/lib/serafino/alles-zaehlt"      # alt (bis RC1): „alles zählt“ – nur noch für die Umstellung
MERKER = "/var/lib/serafino/zwei-zeiten"           # Ordner: KIND = umgestellt, .fertig = alle
TK_CONF = "/etc/timekpr/timekpr.conf"
APPDIRS = ["/usr/share/applications", "/usr/local/share/applications"]
FLATPAK_APPS = "/var/lib/flatpak/exports/share/applications"
# immer gezählt (Videos und Internet)
# Timekpr vergleicht so (b30, aus dem Quelltext von 0.5.4): der Name muss das
# ganze Programm sein oder am Ende eines Pfads stehen – „/NAME“ am Ende oder
# „/NAME “ mit Leerzeichen danach, mit „Erweiterter Aktivitätsüberwachung“
# auch irgendwo in der Befehlszeile. YouTube Kids ist ein Python-Skript
# („python3 /usr/local/bin/serafino-youtube-kids-viewer.py“) – also muss
# „.py“ mit in die Maske. Firefox heißt bei Debian „firefox-esr“.
IMMER = [("serafino-youtube-kids-viewer.py", "YouTube Kids"),
         ("serafino-youtube-kids-viewer-gtk.py", "YouTube Kids (alt)"),
         ("firefox-esr", "Firefox"), ("firefox", "Firefox")]


def sauber(t, erlaubt=r"[^A-Za-z0-9._-]"):
    return re.sub(erlaubt, "", t)


def spiele():
    """Liste (Maske, Beschreibung) aller Spiele im Startmenü."""
    out = list(IMMER)
    gesehen = {m for m, _ in out}
    for d in APPDIRS + [FLATPAK_APPS]:
        for p in sorted(glob.glob(os.path.join(d, "*.desktop"))):
            c = configparser.RawConfigParser(strict=False, interpolation=None)
            try:
                c.read(p, encoding="utf-8")
                e = c["Desktop Entry"]
            except (configparser.Error, KeyError, UnicodeDecodeError):
                continue
            kat = (e.get("Categories") or "").split(";")
            if "Game" not in kat or "Education" in kat:
                continue
            name = re.sub(r"[\[\];]", "", e.get("Name[de]") or e.get("Name") or "")
            masken = []
            if d == FLATPAK_APPS:
                app_id = os.path.basename(p)[:-8]
                masken.append(sauber(app_id))           # steht in der Befehlszeile von bwrap
                try:
                    meta = subprocess.run(["flatpak", "info", "-m", app_id], capture_output=True,
                                          text=True, timeout=20).stdout
                    m = re.search(r"^command=(\S+)", meta, re.M)
                    if m:
                        masken.append(sauber(os.path.basename(m.group(1))))
                except (OSError, subprocess.SubprocessError):
                    pass
            else:
                teile = (e.get("Exec") or "").split()
                while teile and (teile[0] == "env" or "=" in teile[0]):
                    teile = teile[1:]
                if teile:
                    masken.append(sauber(os.path.basename(teile[0])))
            for m in masken:
                if len(m) >= 3 and m not in gesehen:
                    gesehen.add(m)
                    out.append((m, name or m))
    return out


# Alter -> (Bildschirm Mo-Fr, Sa-So, Spiele Mo-Fr, Sa-So) in Minuten – wie serafino-apply-age-profile.sh
def tabelle(alter):
    if alter <= 6:
        return 60, 90, 45, 60
    if alter <= 9:
        return 90, 120, 60, 90
    if alter <= 12:
        return 120, 180, 90, 120
    if alter <= 14:
        return 180, 240, 120, 180
    return 240, 300, 180, 240


def alter_von(kind):
    try:
        return int(open(os.path.join(PROFDIR, kind)).read().split()[0])
    except (OSError, ValueError, IndexError):
        return 8


def info(kind):
    werte = {}
    for z in tk("--userinfo", kind).stdout.splitlines():
        m = re.match(r"\s*([A-Z_0-9]+)\s*[:=]\s*(.*)$", z)
        if m:
            werte[m.group(1)] = m.group(2).strip()
    return werte


def zahlen(text):
    return [int(x) for x in (text or "").split(";") if x.strip().isdigit()]


def kinder():
    try:
        return sorted(os.listdir(PROFDIR))
    except OSError:
        return []


def tk(*args):
    return subprocess.run(["timekpra"] + list(args), capture_output=True, text=True)


def global_an():
    """PlayTime und die Suche in der Befehlszeile in Timekpr einschalten."""
    try:
        t = open(TK_CONF).read()
    except OSError:
        return False
    neu = t
    for k in ("TIMEKPR_PLAYTIME_ENABLED", "TIMEKPR_PLAYTIME_ENHANCED_ACTIVITY_MONITOR_ENABLED"):
        if re.search(r"^%s\s*=" % k, neu, re.M):
            neu = re.sub(r"^%s\s*=.*$" % k, "%s = True" % k, neu, flags=re.M)
        else:
            if "[PLAYTIME]" not in neu:
                neu += "\n[PLAYTIME]\n"
            neu = neu.replace("[PLAYTIME]", "[PLAYTIME]\n%s = True" % k, 1)
    if neu != t:
        with open(TK_CONF, "w") as f:
            f.write(neu)
        subprocess.run(["systemctl", "try-restart", "timekpr.service"], capture_output=True)
    return True


def setze(kind, *args):
    r = tk(*args)
    if r.returncode != 0:
        raise RuntimeError("%s: %s" % (args[0], (r.stderr or r.stdout).strip()[:200]))


def umstellen(kind, werte):
    """Einmalig: alte Zeit (nur Spiele zählten) -> Spielzeit, Bildschirmzeit aus der Tabelle."""
    bwd, bwe, swd, swe = tabelle(alter_von(kind))
    alt = zahlen(werte.get("LIMITS_PER_WEEKDAYS"))
    if len(alt) >= 7:
        awd, awe = alt[0] // 60, alt[5] // 60
        if os.path.exists(os.path.join(AUS_DIR, kind)):      # Eltern hatten „alles zählt“
            bwd, bwe, swd, swe = awd, awe, awd, awe
        else:
            swd, swe = awd, awe
            bwd, bwe = max(bwd, swd), max(bwe, swe)
    setze(kind, "--setalloweddays", kind, "1;2;3;4;5;6;7")
    setze(kind, "--settimelimits", kind, ";".join([str(bwd * 60)] * 5 + [str(bwe * 60)] * 2))
    setze(kind, "--setplaytimealloweddays", kind, "1;2;3;4;5;6;7")
    setze(kind, "--setplaytimelimits", kind, ";".join([str(swd * 60)] * 5 + [str(swe * 60)] * 2))
    return "umgestellt: Bildschirm %d/%d, Spiele %d/%d Min." % (bwd, bwe, swd, swe)


def anwenden(kind, liste, umstellung=False):
    if not os.path.isfile(os.path.join(PROFDIR, kind)):
        return "kein Kinderkonto"
    werte = info(kind)
    try:
        text = ""
        if umstellung:
            text = umstellen(kind, werte) + " · "
        else:
            spiel = zahlen(werte.get("PLAYTIME_LIMITS_PER_WEEKDAYS"))
            if len(spiel) < 7:                                 # noch nie gesetzt -> aus der Tabelle
                bwd, bwe, swd, swe = tabelle(alter_von(kind))
                setze(kind, "--setplaytimealloweddays", kind, "1;2;3;4;5;6;7")
                setze(kind, "--setplaytimelimits", kind, ";".join([str(swd * 60)] * 5 + [str(swe * 60)] * 2))
        akt = ";".join("%s[%s]" % (m, b) for m, b in liste)
        for args in (("--setplaytimeactivities", kind, akt),
                     ("--setplaytimeunaccountedintervalsflag", kind, "true"),
                     ("--setplaytimelimitoverride", kind, "false"),
                     ("--setplaytimeenabled", kind, "true")):
            setze(kind, *args)
    except RuntimeError as e:
        return "Fehler bei %s" % e
    return text + "Spielzeit für %d Einträge" % len(liste)


def merken(name):
    os.makedirs(MERKER, exist_ok=True)
    open(os.path.join(MERKER, name), "w").close()


def main():
    a = sys.argv[1:]
    if a[:1] == ["--liste"]:
        for m, b in spiele():
            print("%-40s %s" % (m, b))
        return 0
    if os.geteuid() != 0:
        sys.exit("Nur als root.")
    if not global_an():
        print("Timekpr ist nicht installiert – nichts zu tun.")
        return 0
    if a and a[0] != "--alle":
        kind = a[0]                       # „KIND an|aus“ von früher: beides heißt jetzt „anwenden“
        if not re.fullmatch(r"[a-z_][a-z0-9_-]*", kind) or not os.path.isfile(os.path.join(PROFDIR, kind)):
            sys.exit("Kein Kinderkonto: %s" % kind)
        print("%s: %s" % (kind, anwenden(kind, spiele())))
        merken(kind)                      # neues Konto: hat schon beide Zeiten, nie umstellen
        return 0
    if a[:1] == ["--alle"]:
        liste = spiele()
        fertig = os.path.exists(os.path.join(MERKER, ".fertig"))
        alle_ok = True
        for k in kinder():
            umstellung = not fertig and not os.path.exists(os.path.join(MERKER, k))
            ergebnis = anwenden(k, liste, umstellung)
            print("%s: %s" % (k, ergebnis))
            if ergebnis.startswith("Fehler"):
                alle_ok = False
            elif umstellung:
                merken(k)
        if not fertig and alle_ok:
            merken(".fertig")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
