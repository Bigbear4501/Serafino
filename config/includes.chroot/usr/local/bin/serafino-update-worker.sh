#!/bin/bash
#
# serafino-update-worker.sh  (laeuft als root, via pkexec)
# Installiert alle Updates der aktuellen Debian-Version (apt + Flatpak).
# RC2: schreibt das Ergebnis in /var/lib/serafino/update-verlauf (Zeit|Status|Text),
# damit das Eltern-Kontrollzentrum es anzeigen kann, und unterscheidet
# "kein Internet" und "zu wenig Platz" von einem echten Fehler.

LOG=/var/log/serafino-update.log
VERLAUF=/var/lib/serafino/update-verlauf
export DEBIAN_FRONTEND=noninteractive
exec >> "$LOG" 2>&1
echo "=== Updates: $(date) ==="

mkdir -p /var/lib/serafino
verlauf() {  # $1 Status (ok|fehler|kein-internet|zu-wenig-platz), $2 Text
    printf '%s|%s|%s\n' "$(date '+%Y-%m-%d %H:%M')" "$1" "$2" >> "$VERLAUF"
    tail -n 200 "$VERLAUF" > "$VERLAUF.neu" && mv "$VERLAUF.neu" "$VERLAUF"
    chmod 644 "$VERLAUF"
}

APT=(-y -o Dpkg::Options::=--force-confold -o Dpkg::Options::=--force-confdef -o DPkg::Lock::Timeout=180)

# Platz prüfen: unter 1 GB frei scheitern Updates oft mittendrin
frei_kb=$(df --output=avail / | tail -n 1 | tr -d ' ')
if [ -n "$frei_kb" ] && [ "$frei_kb" -lt 1048576 ]; then
    echo "FEHLER: zu wenig Platz (${frei_kb} KB frei)"
    verlauf zu-wenig-platz "Zu wenig Speicherplatz für Updates. Bitte erst Platz schaffen (Systembereinigung)."
    exit 6
fi

# Internet da? (DNS-Abfrage reicht; nur Antwort prüfen, nichts wird heruntergeladen)
internet_da() { timeout 8 getent hosts deb.debian.org >/dev/null 2>&1; }

apt-get "${APT[@]}" update || {
    echo "FEHLER: apt-get update"
    if internet_da; then
        verlauf fehler "Die Paketlisten konnten nicht geladen werden (apt update)."
    else
        verlauf kein-internet "Keine Internetverbindung. Bitte WLAN oder Kabel prüfen und später noch einmal versuchen."
    fi
    exit 4
}
apt-get "${APT[@]}" upgrade || {
    echo "FEHLER: apt-get upgrade"
    if internet_da; then
        verlauf fehler "Die Updates konnten nicht vollständig installiert werden (apt upgrade)."
    else
        verlauf kein-internet "Die Internetverbindung ist während der Updates abgebrochen. Bitte Verbindung prüfen und noch einmal starten."
    fi
    exit 5
}
if command -v flatpak >/dev/null 2>&1; then
    flatpak update -y --system || echo "Hinweis: Flatpak-Update nicht vollstaendig"
fi
echo "=== fertig: $(date) ==="
verlauf ok "Alles auf dem neuesten Stand"
exit 0
