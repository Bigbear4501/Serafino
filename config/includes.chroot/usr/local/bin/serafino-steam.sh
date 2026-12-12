#!/bin/sh
# serafino-steam.sh install|remove   (läuft als root, aufgerufen vom App Store) – gp2
# Steam als Debian-Paket (steam-installer + steam-devices aus contrib) statt Flatpak,
# weil das Flatpak sehr lange zum Starten braucht. Steam braucht 32-Bit-Teile:
# i386 wird erst hier eingeschaltet (nicht ab Werk), dazu die 32-Bit-Grafik passend
# zum Grafiktreiber. Das Debian-Paket ist nur der Starter – Steam aktualisiert sich
# danach selbst (nicht über apt).
set -u
export DEBIAN_FRONTEND=noninteractive
installiert() { dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q "install ok installed"; }
case "${1:-}" in
install)
    echo "32-Bit-Unterstützung einschalten …"
    dpkg --add-architecture i386
    # Lizenzfrage von Steam: die Eltern haben mit „Installieren“ zugestimmt
    for o in steam-installer steam; do
        echo "$o steam/question select I AGREE" | debconf-set-selections 2>/dev/null
        echo "$o steam/license note" | debconf-set-selections 2>/dev/null
    done
    apt-get update -qq || exit 1
    apt-get install -y steam-installer steam-devices || exit 1
    # 32-Bit-Grafik: Mesa immer (Intel/AMD, auch der sparsame Chip in Laptops mit Nvidia)
    apt-get install -y libgl1:i386 libgl1-mesa-dri:i386 mesa-vulkan-drivers:i386 \
        || echo "Hinweis: 32-Bit-Grafik (Mesa) konnte nicht installiert werden."
    # Nvidia-Treiber da? Dann seine 32-Bit-Bibliotheken in derselben Version
    if installiert nvidia-driver-libs; then
        V=$(dpkg-query -W -f='${Version}' nvidia-driver-libs)
        apt-get install -y "nvidia-driver-libs:i386=$V" \
            || echo "Hinweis: 32-Bit-Teile des Nvidia-Treibers fehlen – manche Spiele starten dann nicht."
    fi
    exit 0 ;;
remove)
    apt-get remove -y --no-auto-remove steam-installer steam-devices
    exit $? ;;
*)
    echo "Aufruf: $0 install|remove" >&2; exit 2 ;;
esac
