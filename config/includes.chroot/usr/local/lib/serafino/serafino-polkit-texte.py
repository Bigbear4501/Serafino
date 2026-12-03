#!/usr/bin/python3
# Serafino: Passwort-Fenster fremder Programme (z. B. Firewall) mit unserem Text
# „Bitte Mama oder Papa: Hier wird das Eltern-Passwort gebraucht.“
# Läuft beim ISO-Bau, im postinst und nach jedem apt-Lauf (falls ein Update
# die Datei zurückgesetzt hat). Ändert nur Aktionen, die ein Passwort verlangen.
import os, re, sys

ROOT = os.environ.get("SERAFINO_ROOT", "")
TEXT = "Bitte Mama oder Papa: Hier wird das Eltern-Passwort gebraucht."
DATEIEN = ["/usr/share/polkit-1/actions/org.kde.ufw.policy"]

def bearbeite(pfad):
    try:
        s = open(pfad, encoding="utf-8").read()
    except OSError:
        return
    def aktion(m):
        block = m.group(0)
        if "auth_admin" not in block:
            return block                      # ohne Passwort – nicht anfassen
        if block.count(TEXT) == 2:
            return block                      # schon erledigt
        block = re.sub(r"[ \t]*<message(?:\s[^>]*)?>.*?</message>[ \t]*\n", "", block, flags=re.S)
        neu = ("      <message>%s</message>\n      <message xml:lang=\"de\">%s</message>\n" % (TEXT, TEXT))
        return re.sub(r"([ \t]*<defaults>)", neu.replace("\\", "\\\\") + r"\1", block, count=1)
    neu = re.sub(r"<action\b.*?</action>", aktion, s, flags=re.S)
    if neu != s:
        tmp = pfad + ".serafino-neu"
        open(tmp, "w", encoding="utf-8").write(neu)
        os.chmod(tmp, 0o644)
        os.replace(tmp, pfad)
        print("serafino-polkit: Eltern-Text gesetzt in", os.path.basename(pfad))

for d in DATEIEN:
    bearbeite(ROOT + d)
sys.exit(0)
