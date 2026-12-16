#!/bin/bash
# Serafino: löscht Timeshift-Sicherungen „Vor Gaming“, die älter als 14 Tage sind.
# Nur Sicherungen mit genau diesem Kommentar werden angefasst – alle anderen bleiben.
set -u
TAGE=14
LOG=/var/log/serafino-gaming-snapshots.log
[ "$(id -u)" -eq 0 ] || { echo "Nur als root." >&2; exit 1; }
command -v timeshift >/dev/null 2>&1 || { echo "$(date '+%F %T') timeshift fehlt – nichts zu tun" >>"$LOG"; exit 0; }

grenze=$(date -d "-${TAGE} days" +%s)
geloescht=0
# Zeilen wie: "3  >  2026-12-09_18-36-02  ...  Vor Gaming"
timeshift --list --scripted 2>/dev/null | awk '
    /^[0-9]+ +>/ && /Vor Gaming[[:space:]]*$/ { print $3 }' | while read -r name; do
    [ -n "$name" ] || continue
    datum=$(echo "$name" | sed -E 's/^([0-9]{4}-[0-9]{2}-[0-9]{2})_([0-9]{2})-([0-9]{2})-([0-9]{2})$/\1 \2:\3:\4/')
    ts=$(date -d "$datum" +%s 2>/dev/null) || continue
    if [ "$ts" -lt "$grenze" ]; then
        if timeshift --delete --snapshot "$name" --scripted >>"$LOG" 2>&1; then
            echo "$(date '+%F %T') gelöscht: $name (älter als $TAGE Tage)" >>"$LOG"
        else
            echo "$(date '+%F %T') Löschen fehlgeschlagen: $name" >>"$LOG"
        fi
    fi
done
echo "$(date '+%F %T') Lauf beendet" >>"$LOG"
exit 0
