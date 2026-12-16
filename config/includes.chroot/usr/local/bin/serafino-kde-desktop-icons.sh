#!/bin/bash
#
# serafino-kde-desktop-icons.sh  (Autostart bei jeder Anmeldung)
#
# 0. Kinder-Desktop (Kinderkonto mit einfacher Oberfläche, Modus wie im
#    Kinderstart: auto = bis 6 Jahre, an = immer, aus = nie): auf dem
#    Schreibtisch liegt nur „Zurück zum Startbildschirm“. Alle anderen
#    .desktop-Symbole werden entfernt, auch „Eigener Ordner“ und „Papierkorb“.
# 1. KDE: legt „Eigener Ordner“ und „Papierkorb“ auf den Schreibtisch.
#    XFCE zeigt diese beiden Symbole schon von selbst. Weil sich XFCE und KDE
#    denselben Schreibtisch-Ordner teilen, werden die beiden Dateien in XFCE
#    wieder entfernt, sonst wären sie dort doppelt.
# 2. Eltern-Konten (Gruppe sudo): Symbol „Eltern-Kontrollzentrum“ auf dem
#    Schreibtisch, in KDE und XFCE. Kinderkonten bekommen es nicht
#    (und falls es dort doch liegt, wird es entfernt).

DIR=$(xdg-user-dir DESKTOP 2>/dev/null)
[ -n "$DIR" ] && [ "$DIR" != "$HOME" ] || DIR="$HOME/Desktop"
HOMEF="$DIR/serafino-eigener-ordner.desktop"
TRASHF="$DIR/serafino-papierkorb.desktop"
SB_SRC=/usr/share/applications/serafino-startbildschirm.desktop
SB_DST="$DIR/serafino-startbildschirm.desktop"

kinder_desktop_aktiv() {
    # Eltern (Gruppe sudo) bekommen nie den Kinder-Desktop
    id -nG | tr ' ' '\n' | grep -qx sudo && return 1
    local konto alter modus
    konto=$(id -un)
    alter=$(cat "/var/lib/serafino/profiles/$konto" 2>/dev/null)
    modus=$(python3 -c 'import json, sys
try:
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    print(d.get("modus", "auto") if isinstance(d, dict) else "auto")
except Exception:
    print("auto")' "/var/lib/serafino/kinderstart/$konto.json" 2>/dev/null)
    [ "$modus" = "an" ] && return 0
    [ "$modus" = "aus" ] && return 1
    # auto: bis AUTO_BIS (6) Jahre, wie im Kinderstart
    [ -n "$alter" ] && [ "$alter" -le 6 ] 2>/dev/null
}

if kinder_desktop_aktiv; then
    mkdir -p "$DIR"
    # Alle anderen Desktop-Symbole entfernen (Dateien und Verknüpfungen)
    for f in "$DIR"/*.desktop; do
        { [ -e "$f" ] || [ -L "$f" ]; } || continue
        [ "$f" = "$SB_DST" ] && continue
        rm -f "$f"
    done
    ln -sfn "$SB_SRC" "$SB_DST"
    exit 0
fi

# Kein Kinder-Desktop: Startbildschirm-Symbol nicht anzeigen
rm -f "$SB_DST"

case ":${XDG_CURRENT_DESKTOP:-}:" in
    *:KDE:*)
        mkdir -p "$DIR"
        cat > "$HOMEF" <<EOT
[Desktop Entry]
Type=Link
Name=Eigener Ordner
Icon=user-home
URL=file://$HOME
EOT
        cat > "$TRASHF" <<'EOT'
[Desktop Entry]
Type=Link
Name=Papierkorb
Icon=user-trash-full
EmptyIcon=user-trash
URL=trash:/
EOT
        ;;
    *:XFCE:*)
        rm -f "$HOMEF" "$TRASHF"
        ;;
esac

# Programm-Symbole, die als Kopie einer Systemdatei auf dem Schreibtisch
# liegen (z. B. YouTube Kids beim Kind), durch eine Verknüpfung ersetzen.
# Grund: Der Kinder-Ordner ist noexec, eine Kopie lässt sich dort nicht als
# „ausführbar“ markieren, KDE verweigert dann den Start. Eine Verknüpfung zu
# /usr/share/applications gilt in KDE von selbst als vertrauenswürdig.
for f in "$DIR"/*.desktop; do
    [ -f "$f" ] && [ ! -L "$f" ] || continue
    src="/usr/share/applications/$(basename "$f")"
    [ -f "$src" ] && grep -q '^Type=Application' "$src" || continue
    ln -sfn "$src" "$f"
done

# „Eltern-Passwort zurücksetzen“ gibt es nur im Live-Modus (vom Stick)
if ! grep -qw 'boot=live' /proc/cmdline 2>/dev/null; then
    rm -f "$DIR/serafino-passwort-zuruecksetzen.desktop" "$HOME/Desktop/serafino-passwort-zuruecksetzen.desktop"
fi

# Eltern-Kontrollzentrum auf dem Schreibtisch der Eltern
CC_SRC=/usr/share/applications/serafino-parental-control.desktop
CC_DST="$DIR/serafino-kontrollzentrum.desktop"
if [ -f "$CC_SRC" ] && id -nG | tr ' ' '\n' | grep -qx sudo; then
    mkdir -p "$DIR"
    [ "$(readlink "$CC_DST")" = "$CC_SRC" ] || ln -sfn "$CC_SRC" "$CC_DST"
else
    rm -f "$CC_DST"
fi
exit 0
