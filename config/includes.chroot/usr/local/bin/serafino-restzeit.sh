#!/bin/bash
#
# serafino-restzeit.sh  (be4) – läuft als root jede Minute (Timer)
#
# Schreibt für jedes Kinderkonto die Restzeit von heute nach
# /run/serafino/restzeit/BENUTZER:
#   „übrig_sek genutzt_sek zählt spiel_übrig_sek spiel_genutzt_sek“
# Die ersten zwei sind die Bildschirmzeit (alles am Computer). „zählt“ ist
# seit den zwei Zeiten (RC2) immer 1 – der Wert bleibt für ältere Leser.
# Die letzten zwei sind die Spielzeit (Spiele, YouTube Kids, Firefox),
# -1 -1 wenn es für das Kind keine Spielzeit gibt.
# Wird auch sofort nach „Mehr Zeit“ aufgerufen (Root-Helfer tk-extra).
# Der Startbildschirm der Kleinen zeigt daraus die untergehende Sonne
# (Timekpr gibt die Zeiten sonst nur mit Eltern-Rechten heraus).

command -v timekpra >/dev/null 2>&1 || exit 0
OUT=/run/serafino/restzeit
mkdir -p "$OUT"; chmod 755 /run/serafino "$OUT"
for f in /var/lib/serafino/profiles/*; do
    [ -f "$f" ] || continue
    u=$(basename "$f")
    id "$u" >/dev/null 2>&1 || continue
    info=$(timekpra --userinfo "$u" 2>/dev/null) || continue
    left=$(sed -nE 's/^\s*ACTUAL_TIME_LEFT_DAY\s*[:=]\s*(-?[0-9]+).*/\1/p' <<<"$info" | head -1)
    [ -n "$left" ] || left=$(sed -nE 's/^\s*TIME_LEFT_DAY\s*[:=]\s*(-?[0-9]+).*/\1/p' <<<"$info" | head -1)
    spent=$(sed -nE 's/^\s*ACTUAL_TIME_SPENT_DAY\s*[:=]\s*(-?[0-9]+).*/\1/p' <<<"$info" | head -1)
    [ -n "$spent" ] || spent=$(sed -nE 's/^\s*TIME_SPENT_DAY\s*[:=]\s*(-?[0-9]+).*/\1/p' <<<"$info" | head -1)
    [ -n "$left" ] && [ -n "$spent" ] || continue
    wert() { sed -nE "s/^\s*$1\s*[:=]\s*(\S+).*/\1/p" <<<"$info" | head -1; }
    s_left=-1; s_spent=-1
    if [ "$(wert PLAYTIME_ENABLED)" = True ] && [ "$(wert PLAYTIME_LIMIT_OVERRIDE_ENABLED)" != True ]; then
        s_left=$(wert ACTUAL_PLAYTIME_LEFT_DAY); [ -n "$s_left" ] || s_left=$(wert PLAYTIME_LEFT_DAY)
        s_spent=$(wert PLAYTIME_SPENT_DAY)
        [[ "$s_spent" =~ ^-?[0-9]+$ ]] || s_spent=0
        if [[ "$s_left" =~ ^-?[0-9]+$ ]]; then
            [ "$s_left" -lt 0 ] && s_left=0          # aufgebraucht
        else
            s_left=-1; s_spent=-1                    # Timekpr liefert nichts -> wie ohne Spielzeit
        fi
    fi
    zaehlt=1
    printf '%s %s %s %s %s\n' "$left" "$spent" "$zaehlt" "$s_left" "$s_spent" > "$OUT/$u.tmp" && chmod 644 "$OUT/$u.tmp" && mv "$OUT/$u.tmp" "$OUT/$u"
done
exit 0
