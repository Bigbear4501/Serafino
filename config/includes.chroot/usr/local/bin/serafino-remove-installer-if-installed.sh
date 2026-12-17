#!/bin/bash
#
# serafino-remove-installer-if-installed.sh
#
# Entfernt die Calamares-Installer-Verknüpfungen (Desktop-Icon,
# Menüeintrag), sobald erkannt wird, dass es sich um ein FEST
# INSTALLIERTES System handelt (nicht mehr Live-Modus) - dort
# braucht man den Installer ja nicht mehr.


# Live-Modus erkennen: boot=live steht dann in /proc/cmdline
if grep -q "boot=live" /proc/cmdline 2>/dev/null; then
    # Live-System - Installer soll bleiben, nichts tun
    exit 0
fi

# Ab hier: installiertes System - Installer-Verknüpfungen entfernen
# Nur wenn noch etwas da ist und nur für Eltern (Gruppe sudo), ohne Rückfrage
# (sudo -n). Kinderkonten haben kein sudo – früher stand bei jeder Anmeldung
# eines Kindes „ist nicht in der sudoers-Datei“ im Protokoll.
for f in /usr/share/applications/serafino-installer.desktop \
         /usr/share/serafino/install-serafino.desktop \
         /usr/share/applications/calamares.desktop \
         /usr/share/applications/org.calamares.calamares.desktop; do
    [ -e "$f" ] || continue
    id -nG | tr ' ' '\n' | grep -qx sudo || continue
    sudo -n /bin/rm -f "$f" 2>/dev/null
done
rm -f "$HOME/Desktop/install-serafino.desktop" 2>/dev/null

mkdir -p "$HOME/.config"

