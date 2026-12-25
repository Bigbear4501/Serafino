#!/bin/bash
# Deutsche Labels für die Issues von Bigbear4501/Serafino.
# Benennt die GitHub-Standard-Labels um (zugeordnete Issues bleiben erhalten) und legt neue an.
# Braucht das Programm gh (sudo apt install gh) und einmal: gh auth login
# Aufruf: bash ~/kids-distro/github-labels.sh
R="Bigbear4501/Serafino"
command -v gh >/dev/null || { echo "gh fehlt: sudo apt install gh  –  danach: gh auth login"; exit 1; }
gh auth status >/dev/null 2>&1 || { echo "Erst anmelden: gh auth login"; exit 1; }
umbenennen() {  # alt neu farbe beschreibung
    if gh label list -R "$R" --limit 200 --json name -q '.[].name' | grep -qxF "$1"; then
        gh label edit "$1" -R "$R" --name "$2" --color "$3" --description "$4" && echo "  ✓ $1 → $2"
    else
        anlegen "$2" "$3" "$4"
    fi
}
anlegen() {  # name farbe beschreibung
    gh label create "$1" -R "$R" --color "$2" --description "$3" --force >/dev/null && echo "  ✓ $1"
}
umbenennen "bug"              "Fehler"            "d73a4a" "Etwas funktioniert nicht so, wie es soll"
umbenennen "enhancement"      "Wunsch"            "a2eeef" "Neue Funktion oder Idee"
umbenennen "question"         "Frage"             "d876e3" "Frage zur Bedienung (besser in den Diskussionen)"
umbenennen "documentation"    "Handbuch und Texte" "0075ca" "Handbuch, README, Webseite, Übersetzungen"
umbenennen "duplicate"        "Doppelt"           "cfd3d7" "Gibt es schon in einem anderen Issue"
umbenennen "invalid"          "Kein Fehler"       "e4e669" "Läuft so, wie es gedacht ist"
umbenennen "wontfix"          "Wird nicht gemacht" "ffffff" "Passt nicht zu Serafino"
umbenennen "help wanted"      "Hilfe willkommen"  "008672" "Hier freuen wir uns über Hilfe"
umbenennen "good first issue" "Gut für Neue"      "7057ff" "Kleine Aufgabe, gut zum Einsteigen"
anlegen "Kleine (2–6)" "fbca04" "Startbildschirm der Kleinen"
anlegen "Bildschirmzeit" "f9a825" "Bildschirmzeit, Spielzeit, Mehr Zeit"
anlegen "App Store" "1d76db" "Programme und Spiele im App Store"
anlegen "Hardware" "5319e7" "Geräte, Treiber, WLAN, Ton"
anlegen "1.1" "0e8a16" "Kommt mit Version 1.1"
echo "Fertig: https://github.com/$R/labels"
