#!/bin/bash
# treiber-root.sh  (bz14 „Hardware & Treiber“) – läuft als root, nur über
#   pkexec /usr/local/bin/serafino-root-helper treiber nvidia=an|aus|- broadcom=an|aus|- kernel=bpo|debian|-
#   … treiber mok=neu   (nur neuen Secure-Boot-Code erstellen, z. B. blauen Bildschirm verpasst)
#   … treiber gaming=an (Gaming-Paket, gp1–gp6: Pflicht-Sicherung, dann Mesa und Kernel aus
#                        Backports – Einbahnstraße, danach ist „Zurück auf Debian 13“ gesperrt;
#                        mit Nvidia-Karte ab Turing (GTX 16xx/RTX 20xx) zusätzlich der neueste
#                        Treiber direkt aus der Nvidia-Paketquelle, offene Kernel-Module)
# Ausgabe-Zeilen für das Fenster:
#   SCHRITT: <Text>      gerade passiert
#   HINWEIS: <Text>      wichtig für Eltern
#   MOK-CODE: <Ziffern>  Secure Boot: beim nächsten Start eingeben
#   NEUSTART             Neustart nötig
# Exit: 0 gut, 3 Grafikkarte zu alt, 4 Fehler, 5 Live-Modus, 6 Sicherung fehlgeschlagen (nichts geändert)
set -u
export DEBIAN_FRONTEND=noninteractive
LOG=/var/log/serafino-treiber.log
exec > >(tee -a "$LOG") 2>&1
echo "=== $(date '+%F %T') treiber $* ==="

schritt() { echo "SCHRITT: $*"; }
hinweis() { echo "HINWEIS: $*"; }
fehler()  { echo "HINWEIS: $*"; exit 4; }
APT="apt-get -y -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold"

NV=-; BC=-; KE=-; MOK=-; GA=-
GAMING=/var/lib/serafino/gaming-an
for a in "$@"; do
    case "$a" in
        nvidia=an|nvidia=aus|nvidia=-)       NV=${a#*=} ;;
        broadcom=an|broadcom=aus|broadcom=-) BC=${a#*=} ;;
        kernel=bpo|kernel=debian|kernel=-)   KE=${a#*=} ;;
        mok=neu)                             MOK=neu ;;
        gaming=an|gaming=-)                  GA=${a#*=} ;;
        *) fehler "Unbekannte Angabe: $a" ;;
    esac
done
[ "$NV$BC$KE$GA" = "----" ] && [ "$MOK" = - ] && { hinweis "Nichts zu tun."; exit 0; }
grep -qw "boot=live" /proc/cmdline && { hinweis "Im Live-Modus geht das nicht – erst Serafino installieren."; exit 5; }

installiert() { dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q "install ok installed"; }
NEUSTART=0

# Gaming-Paket: Kernel bleibt aus Backports (Einbahnstraße, gp4)
if [ "$KE" = debian ] && [ -f "$GAMING" ]; then
    fehler "Gaming ist eingeschaltet – der Kernel aus Backports gehört dazu und bleibt (kein Zurück auf Debian 13)."
fi
if [ "$GA" = an ]; then
    [ -f "$GAMING" ] && { hinweis "Gaming ist schon eingeschaltet."; exit 0; }
    # Noch nicht auf echter Hardware getestet: nur mit eingeschaltetem Test-Bereich.
    [ -f /etc/apt/sources.list.d/serafino-test.sources ] || [ -f /usr/share/serafino/freigabe-1.1 ] || \
        fehler "Gaming gibt es im Moment nur zum Mittesten (sudo serafino-testversionen an)."
    # gp5: Sicherung ist Pflicht. Klappt sie nicht, wird nichts installiert.
    schritt "Sicherung des Systems anlegen (Pflicht, kann einige Minuten dauern) …"
    if ! { command -v timeshift >/dev/null && timeshift --create --comments "Vor Gaming" --scripted >/dev/null 2>&1; }; then
        schritt "Platz prüfen …"
        FREI=$(df -BG --output=avail / 2>/dev/null | tail -1 | tr -dc '0-9'); FREI=${FREI:-0}
        SYS=$(du -sxBG --exclude=/home --exclude=/timeshift / 2>/dev/null | cut -f1 | tr -dc '0-9'); SYS=${SYS:-15}
        BRAUCHT=$((SYS + 2))
        if [ "$FREI" -lt "$BRAUCHT" ]; then
            hinweis "Die Sicherung hat nicht geklappt – deshalb wurde nichts installiert. Frei sind ${FREI} GB, die Sicherung braucht etwa ${BRAUCHT} GB. Bitte etwa $((BRAUCHT - FREI)) GB freimachen (z. B. große Spiele oder Videos löschen) und es noch einmal versuchen."
        else
            hinweis "Die Sicherung hat nicht geklappt – deshalb wurde nichts installiert. Genauer steht es in $LOG."
        fi
        exit 6
    fi
    bpo_ist() { dpkg-query -W -f='${Version} ${Status}\n' 'linux-image-[0-9]*' 2>/dev/null | grep -q 'bpo.*install ok installed'; }
    bpo_ist || KE=bpo                # neuer Kernel gehört dazu (falls noch nicht da)
    SICHERUNG_SCHON=1
fi

if [ "$NV$BC$KE$GA" != "----" ]; then   # ---- Treiber/Kernel ändern ----

# 1. Sicherung (falls Timeshift eingerichtet ist; beim Gaming-Paket schon oben gemacht)
if [ -z "${SICHERUNG_SCHON:-}" ] && command -v timeshift >/dev/null && [ -s /etc/timeshift/timeshift.json ]; then
    schritt "Sicherung des Systems anlegen (kann ein paar Minuten dauern) …"
    timeshift --create --comments "Vor Hardware & Treiber" --scripted >/dev/null 2>&1 \
        || hinweis "Sicherung hat nicht geklappt – es geht trotzdem weiter."
fi

# 2. Paketquellen: contrib und non-free dazu (Nvidia, Broadcom)
if [ "$NV" = an ] || [ "$BC" = an ] || [ "$GA" = an ]; then
    schritt "Paketquellen für Treiber freischalten …"
    python3 /usr/local/lib/serafino/quellen-nonfree.py >/dev/null || fehler "Paketquellen konnten nicht geändert werden."
fi
# Backports-Quelle eintragen, falls sie fehlt (sonst gibt es keinen neueren Kernel)
if { [ "$KE" = bpo ] || [ "$GA" = an ]; } && ! grep -rqs --include='*.list' --include='*.sources' -e 'trixie-backports' /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null \
   && ! grep -qs 'trixie-backports' /etc/apt/sources.list; then
    schritt "Backports-Quelle eintragen …"
    printf 'deb http://deb.debian.org/debian trixie-backports main contrib non-free non-free-firmware\n' \
        > /etc/apt/sources.list.d/serafino-backports.list
fi
schritt "Paketlisten aktualisieren …"
apt-get update -qq || fehler "Keine Verbindung zu den Paketquellen. Ist der Computer mit dem Internet verbunden?"

# Backports-Kernel erkennt man an der VERSION („~bpo13“), nicht am Namen:
# linux-image-7.2.12+deb13-amd64 hat Version 7.2.12-1~bpo13+1.
bpo_pakete() {   # installierte Kernel-, Header- und kbuild-Pakete aus Backports (ohne Metapakete)
    dpkg-query -W -f='${Package} ${Version} ${Status}\n' 'linux-image-[0-9]*' 'linux-headers-[0-9]*' 'linux-kbuild-[0-9]*' 2>/dev/null \
        | awk '$2 ~ /bpo/ && /install ok installed/ {print $1}'
}
laeuft_bpo() { dpkg-query -W -f='${Version}' "linux-image-$(uname -r)" 2>/dev/null | grep -q bpo; }

# 3. Kernel
if [ "$KE" = bpo ]; then
    schritt "Neuen Kernel und Firmware aus Backports installieren …"
    FW=$(dpkg-query -W -f='${Package} ${Status}\n' 'firmware-*' 2>/dev/null | awk '/install ok installed/{print $1}')
    HD=""; installiert dkms && HD="linux-headers-amd64"
    # shellcheck disable=SC2086
    $APT install -t trixie-backports linux-image-amd64 $HD $FW || fehler "Der neue Kernel konnte nicht installiert werden."
    rm -f /var/lib/serafino/kernel-aufraeumen
    NEUSTART=1
elif [ "$KE" = debian ]; then
    schritt "Zurück zum Kernel von Debian 13 …"
    HD=""; installiert linux-headers-amd64 && HD="linux-headers-amd64/trixie"
    # shellcheck disable=SC2086
    $APT install --allow-downgrades linux-image-amd64/trixie $HD || fehler "Der Debian-13-Kernel konnte nicht installiert werden."
    STABIL=$(dpkg-query -W -f='${Package} ${Version} ${Status}\n' 'linux-image-[0-9]*' 2>/dev/null \
        | awk '$2 !~ /bpo/ && /install ok installed/ {sub(/^linux-image-/,"",$1); print $1}' | sort -V | tail -1)
    [ -n "$STABIL" ] || fehler "Kein Debian-13-Kernel gefunden."
    # Backports-Kernel gleich entfernen – auch wenn er gerade läuft. Ohne Rückfragen
    # (DEBIAN_FRONTEND=noninteractive) erlaubt Debian das (linux-check-removal).
    # Bis zum Neustart läuft alles weiter; danach startet nur noch Debian 13.
    schritt "Backports-Kernel entfernen …"
    P=$(bpo_pakete)
    if [ -n "$P" ]; then
        # shellcheck disable=SC2086
        $APT purge $P; RC=$?
        if [ $RC -ne 0 ]; then
            # Rückfall: einmal mit dem Debian-13-Kernel starten, danach räumt ein Dienst auf
            echo "$STABIL" > /var/lib/serafino/kernel-aufraeumen
            systemctl enable serafino-kernel-aufraeumen.service >/dev/null 2>&1
            hinweis "Der Backports-Kernel wird nach dem Neustart entfernt."
        fi
    fi
    # Reste eines älteren Wechsels (Startmenü merkte sich einen Eintrag) aufräumen
    rm -f /etc/default/grub.d/50-serafino-kernel.cfg
    update-grub >/dev/null 2>&1
    grub-set-default 0 >/dev/null 2>&1
    NEUSTART=1
fi

# Header für den Kernel, mit dem nach dem Neustart gestartet wird (sonst baut DKMS den Treiber für den falschen)
if [ "$KE" = bpo ] || { [ "$KE" = - ] && laeuft_bpo; }; then
    HD="-t trixie-backports linux-headers-amd64"
else
    HD="linux-headers-amd64"
fi
KOPF="linux-headers-$(uname -r)"
[ "$KE" != - ] && KOPF=""                 # neuer/alter Kernel bringt seine Header über das Metapaket

NVPAKETE() { dpkg-query -W -f='${Package} ${Status}\n' 2>/dev/null | awk '/install ok installed/{print $1}' \
    | grep -E '^(nvidia-|libnvidia-|xserver-xorg-video-nvidia|firmware-nvidia|libcuda|libnvcuvid|libnvoptix|lib(gl|egl|gles|glx)1?-nvidia|libegl-nvidia|libgles-nvidia|libglx-nvidia)' \
    | grep -v '^nvidia-detect$'; }

# Gaming + Nvidia: neuester Treiber direkt von Nvidia (Debian 13 hat nur den 550er-Zweig).
# Nvidias Debian-13-Quelle hat nur neue Zweige (590+) – die laufen ab Turing (GTX 16xx /
# RTX 20xx, PCI-Gerät ab 0x1e00) und nur mit offenen Modulen. Ältere Karten: Debian-Treiber
# (unter „Grafik“ wie bisher). Quelle: developer.download.nvidia.com/compute/cuda/repos/debian13
NVQ=/etc/apt/sources.list.d/serafino-nvidia.list
NVKEY=/usr/share/keyrings/cuda-archive-keyring.gpg
NVURL=https://developer.download.nvidia.com/compute/cuda/repos/debian13/x86_64
nvidia_neu_genug() {   # Nvidia-GPU ab Turing vorhanden?
    lspci -nn 2>/dev/null | grep -iE 'VGA|3D|Display' | grep -oiE '\[10de:[0-9a-f]{4}\]' \
        | cut -d: -f2 | tr -d ']' | while read -r d; do [ $((16#$d)) -ge $((16#1e00)) ] && echo ja; done | grep -q ja
}
nvidia_von_nvidia() {
    lspci -nn 2>/dev/null | grep -iE 'VGA|3D|Display' | grep -qi '\[10de:' || return 0
    if ! nvidia_neu_genug; then
        hinweis "Für diese ältere Nvidia-Karte gibt es den passenden Treiber von Debian – unter „Grafik“ einschalten."
        return 0
    fi
    schritt "Nvidia-Paketquelle einrichten …"
    python3 - "$NVURL/cuda-keyring_1.1-1_all.deb" /tmp/serafino-cuda-keyring.deb <<'PY' || { hinweis "Die Nvidia-Paketquelle war nicht erreichbar – der Nvidia-Treiber kann später unter „Grafik“ eingeschaltet werden."; return 0; }
import sys, urllib.request
with urllib.request.urlopen(sys.argv[1], timeout=60) as r, open(sys.argv[2], "wb") as f:
    f.write(r.read())
PY
    dpkg -i /tmp/serafino-cuda-keyring.deb >/dev/null || { hinweis "Der Schlüssel der Nvidia-Paketquelle ließ sich nicht installieren."; return 0; }
    rm -f /tmp/serafino-cuda-keyring.deb
    # cuda-keyring legt evtl. eine eigene Quelle an – nur eine behalten (unsere, mit Namen „serafino-nvidia“)
    rm -f /etc/apt/sources.list.d/cuda-debian13-x86_64.list
    printf 'deb [signed-by=%s] %s/ /\n' "$NVKEY" "$NVURL" > "$NVQ"
    # Nvidia-Pakete aus Nvidias Quelle bevorzugen, alles andere bleibt Debian
    printf 'Package: *\nPin: origin developer.download.nvidia.com\nPin-Priority: 600\n' > /etc/apt/preferences.d/serafino-nvidia
    apt-get update -qq || { hinweis "Die Nvidia-Paketquelle ließ sich nicht laden."; return 0; }
    schritt "Debian-Nvidia-Treiber entfernen (falls da), damit sich nichts mischt …"
    P=$(NVPAKETE)
    # shellcheck disable=SC2086
    [ -n "$P" ] && $APT purge $P >/dev/null
    schritt "Neuesten Nvidia-Treiber von Nvidia installieren – das dauert ein paar Minuten …"
    # shellcheck disable=SC2086
    $APT install -t trixie-backports linux-headers-amd64 >/dev/null 2>&1
    # nvidia-driver-cuda bringt nvidia-smi (bei Nvidia ein eigenes Paket), NVENC und Videodekodierung
    $APT install nvidia-driver nvidia-driver-cuda nvidia-kernel-open-dkms switcheroo-control \
        || { hinweis "Der Nvidia-Treiber von Nvidia ließ sich nicht installieren. Gaming ist trotzdem an; der freie Treiber läuft weiter."; return 0; }
    mkdir -p /etc/modprobe.d
    printf 'options nvidia-drm modeset=1 fbdev=1\n' > /etc/modprobe.d/serafino-nvidia.conf
    echo nvidia > /var/lib/serafino/gaming-nvidia
    NEUSTART=1
}

# 3b. Gaming: Mesa (Grafik-Bibliotheken) aus Backports
if [ "$GA" = an ]; then
    schritt "Neueres Mesa (Grafik für Spiele) aus Backports installieren …"
    # ${binary:Package} nimmt auch die 32-Bit-Teile (…:i386, z. B. für Steam) mit –
    # 32 und 64 Bit müssen bei Mesa immer dieselbe Version haben.
    MESA=$(dpkg-query -W -f='${binary:Package} ${source:Package} ${Status}\n' 2>/dev/null \
        | awk '$2 == "mesa" && /install ok installed/ {print $1}')
    MESA="$MESA mesa-vulkan-drivers"
    if apt-cache policy libgl1-mesa-dri 2>/dev/null | grep -q 'trixie-backports'; then
        # shellcheck disable=SC2086
        $APT install -t trixie-backports $MESA || fehler "Das neuere Mesa konnte nicht installiert werden. Die Sicherung „Vor Gaming“ ist da."
    else
        # shellcheck disable=SC2086
        $APT install $MESA >/dev/null 2>&1
        hinweis "In Backports gibt es gerade kein neueres Mesa – Serafino nimmt das von Debian 13 und holt das neuere später mit den Updates."
    fi
    mkdir -p "$(dirname "$GAMING")"
    date '+%F' > "$GAMING"
    NEUSTART=1
    nvidia_von_nvidia
fi

# 4. Nvidia
if [ "$NV" = an ]; then
    schritt "Passenden Nvidia-Treiber suchen …"
    $APT install nvidia-detect >/dev/null || fehler "nvidia-detect konnte nicht installiert werden."
    EMPF=$(nvidia-detect 2>/dev/null | grep -A1 -i "recommended to install" | tail -1 | tr -d ' ')
    case "$EMPF" in
        nvidia-driver|nvidia-tesla-535-driver)
            schritt "Nvidia-Treiber installieren ($EMPF) – das dauert ein paar Minuten …"
            # shellcheck disable=SC2086
            # switcheroo-control: bei Laptops mit zwei Grafikchips bietet KDE dann
            # „Mit dedizierter Grafikkarte starten“ an (Nvidia nur für Spiele)
            $APT install $HD $KOPF "$EMPF" firmware-misc-nonfree switcheroo-control || fehler "Der Nvidia-Treiber konnte nicht installiert werden."
            mkdir -p /etc/modprobe.d
            printf 'options nvidia-drm modeset=1 fbdev=1\n' > /etc/modprobe.d/serafino-nvidia.conf
            NEUSTART=1 ;;
        *)
            hinweis "Diese Nvidia-Grafikkarte ist zu alt für die Treiber von Debian 13. Sie läuft weiter mit dem freien Treiber (nouveau)."
            exit 3 ;;
    esac
elif [ "$NV" = aus ]; then
    schritt "Nvidia-Treiber entfernen …"
    P=$(NVPAKETE)
    # shellcheck disable=SC2086
    [ -n "$P" ] && { $APT purge $P || fehler "Der Nvidia-Treiber konnte nicht entfernt werden."; }
    rm -f /etc/modprobe.d/serafino-nvidia.conf
    NEUSTART=1
fi

# 5. Broadcom-WLAN (wl)
if [ "$BC" = an ]; then
    schritt "Broadcom-WLAN-Treiber installieren …"
    # shellcheck disable=SC2086
    $APT install $HD $KOPF broadcom-sta-dkms || fehler "Der Broadcom-Treiber konnte nicht installiert werden."
    if [ "$KE" = - ]; then                 # sofort laden, wenn möglich (sonst nach dem Neustart)
        modprobe -r b44 b43 b43legacy ssb brcmsmac bcma 2>/dev/null
        modprobe wl 2>/dev/null || NEUSTART=1
    else
        NEUSTART=1
    fi
elif [ "$BC" = aus ]; then
    schritt "Broadcom-WLAN-Treiber entfernen …"
    $APT purge broadcom-sta-dkms || fehler "Der Broadcom-Treiber konnte nicht entfernt werden."
    NEUSTART=1
fi

fi   # ---- Ende Treiber/Kernel ----

# 6. Secure Boot: eigene Treiber (DKMS) müssen signiert sein. Der Schlüssel
#    muss einmal beim Start bestätigt werden (blauer Bildschirm „MOK“).
if installiert dkms && mokutil --sb-state 2>/dev/null | grep -qi "SecureBoot enabled"; then
    KEY=/var/lib/dkms/mok.pub
    [ -f "$KEY" ] || dkms generate_mok >/dev/null 2>&1
    if [ -f "$KEY" ] && ! mokutil --test-key "$KEY" 2>/dev/null | grep -qi "already enrolled"; then
        [ "$MOK" = neu ] && mokutil --revoke-import >/dev/null 2>&1   # alten, nicht bestätigten Code verwerfen
        schritt "Secure Boot: Schlüssel für die Treiber vorbereiten …"
        CODE=$(tr -dc '0-9' < /dev/urandom | head -c 8)
        if printf '%s\n%s\n' "$CODE" "$CODE" | mokutil --import "$KEY" >/dev/null 2>&1; then
            echo "MOK-CODE: $CODE"
            NEUSTART=1
        else
            hinweis "Secure Boot: Der Schlüssel konnte nicht vorgemerkt werden. Der Treiber startet erst, wenn Secure Boot im BIOS aus ist."
        fi
    fi
fi

[ "$NEUSTART" = 1 ] && echo "NEUSTART"
echo "SCHRITT: Fertig."
exit 0
