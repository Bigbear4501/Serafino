#!/bin/sh
# serafino-greeter-zurueck.sh – bz42
# timekpr beendet eine Kindersitzung bei leerer Zeit hart. Danach stürzt der
# SDDM-Helper ab, und SDDM zeigt keinen Anmeldebildschirm mehr (schwarzer
# Bildschirm mit Cursor). Dieses Skript startet SDDM neu, wenn 4 Sekunden lang
# weder ein Anmeldebildschirm noch eine Sitzung auf seat0 läuft.
# (Dez 2026: vorher 30 s – am Surface fast eine halbe Minute schwarz nach dem
# Abmelden. Beim normalen Wechsel Anmeldebildschirm <-> Sitzung gibt es keine
# Lücke, siehe Protokoll vom Surface: < 0,2 s.)
fehlt=0
while true; do
  sleep 1
  # Anmeldebildschirm da oder startet gerade (sddm-helper läuft) = alles gut
  if pgrep -f 'sddm-greeter|sddm-helper' >/dev/null 2>&1; then fehlt=0; continue; fi
  if loginctl list-sessions --no-legend 2>/dev/null | grep -q "seat0"; then fehlt=0; continue; fi
  if ! systemctl is-active --quiet sddm; then fehlt=0; continue; fi
  fehlt=$((fehlt + 1))
  if [ "$fehlt" -ge 4 ]; then
    logger -t serafino-greeter-zurueck "Anmeldebildschirm fehlt seit 4 s, sddm wird neu gestartet"
    systemctl restart sddm
    fehlt=0
    sleep 20
  fi
done
