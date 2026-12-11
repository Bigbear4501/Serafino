#!/bin/sh
# serafino-greeter-zurueck.sh – bz42
# timekpr beendet eine Kindersitzung bei leerer Zeit hart. Danach stürzt der
# SDDM-Helper ab, und SDDM zeigt keinen Anmeldebildschirm mehr (schwarzer
# Bildschirm mit Cursor). Dieses Skript startet SDDM neu, wenn 30 Sekunden lang
# weder ein Anmeldebildschirm noch eine Sitzung auf seat0 läuft.
fehlt=0
while true; do
  sleep 5
  if pgrep -f sddm-greeter >/dev/null 2>&1; then fehlt=0; continue; fi
  if loginctl list-sessions --no-legend 2>/dev/null | grep -q "seat0"; then fehlt=0; continue; fi
  if ! systemctl is-active --quiet sddm; then fehlt=0; continue; fi
  fehlt=$((fehlt + 5))
  if [ "$fehlt" -ge 30 ]; then
    logger -t serafino-greeter-zurueck "Anmeldebildschirm fehlt seit 30 s, sddm wird neu gestartet"
    systemctl restart sddm
    fehlt=0
    sleep 20
  fi
done
