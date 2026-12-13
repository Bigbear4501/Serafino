#!/bin/sh
# serafino-dgpu.sh – gp18: Laptops mit zwei Grafikchips (sparsamer Intel/AMD-Chip +
# Nvidia-Karte). Ist der Nvidia-Treiber installiert, starten Steam, Lutris und Heroic
# von selbst auf der Nvidia-Karte. Alles andere bleibt auf dem sparsamen Chip (Akku);
# einzelne Spiele: Rechtsklick → „Mit dedizierter Grafikkarte starten“.
# Ohne Nvidia-Treiber wird alles wieder zurückgenommen – sonst würden die Spiele
# einen Treiber suchen, den es nicht gibt.
# Läuft beim Start (über sddm.service.d) und nach jeder Installation im App Store.
set -u
OVR=/usr/local/share/applications
MARK="X-Serafino-dGPU=true"
FLATPAKS="net.lutris.Lutris com.heroicgameslauncher.hgl"
ENVS="__NV_PRIME_RENDER_OFFLOAD=1 __GLX_VENDOR_LIBRARY_NAME=nvidia __VK_LAYER_NV_optimus=NVIDIA_only"

an=0
if modinfo -n nvidia >/dev/null 2>&1; then
    # Grafik-Geräte (Klasse 0300/0302/0380): Nvidia (10de) UND Intel (8086) oder AMD (1002)?
    chips=$(lspci -n 2>/dev/null | awk '$2 ~ /^03(00|02|80):$/ {split($3, a, ":"); print a[1]}' | sort -u)
    echo "$chips" | grep -qx 10de && echo "$chips" | grep -Eqx '8086|1002' && an=1
fi

# Steam (Debian-Paket): Menüeintrag mit PrefersNonDefaultGPU in /usr/local (geht vor /usr/share)
if [ "$an" = 1 ] && [ -f /usr/share/applications/steam.desktop ]; then
    mkdir -p "$OVR"
    sed -e '/^PrefersNonDefaultGPU=/d' -e '/^X-KDE-RunOnDiscreteGpu=/d' \
        -e "s/^\[Desktop Entry\]\$/[Desktop Entry]\nPrefersNonDefaultGPU=true\nX-KDE-RunOnDiscreteGpu=true\n$MARK/" \
        /usr/share/applications/steam.desktop > "$OVR/steam.desktop.neu" && mv "$OVR/steam.desktop.neu" "$OVR/steam.desktop"
    chmod 644 "$OVR/steam.desktop"
elif [ -f "$OVR/steam.desktop" ] && grep -q "^$MARK" "$OVR/steam.desktop"; then
    rm -f "$OVR/steam.desktop"
fi

# Lutris und Heroic (Flatpak): Umgebungsvariablen für die Nvidia-Karte
command -v flatpak >/dev/null || exit 0
for id in $FLATPAKS; do
    flatpak info --system "$id" >/dev/null 2>&1 || continue
    if [ "$an" = 1 ]; then
        for e in $ENVS; do flatpak override --system --env="$e" "$id"; done
    else
        for e in $ENVS; do flatpak override --system --unset-env="${e%%=*}" "$id" 2>/dev/null; done
    fi
done
exit 0
