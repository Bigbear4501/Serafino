#!/bin/bash
#
# release-erstellen.sh – Serafino-Release vorbereiten (v1g)
#
# Macht aus der frisch gebauten ISO ein fertiges Release:
#   1. ISO umbenennen (serafino-1.0-amd64.hybrid.iso) und in release/1.0/ legen
#   2. Prüfsumme SHA256SUMS erzeugen
#   3. Prüfsumme mit dem Serafino-Schlüssel unterschreiben (SHA256SUMS.asc)
#      und den öffentlichen Schlüssel dazulegen (serafino-archiv.asc)
#   4. Dateiname, Größe und Prüfsumme in release-notes/<version>.md eintragen
#      (CHANGELOG.md und Release Notes werden von Hand geschrieben)
#   5. Die nächsten Schritte anzeigen (Hochladen, README, Tag)
#
# Aufruf im Projektordner (~/kids-distro):
#   bash release-erstellen.sh "1.0"
#   bash release-erstellen.sh "1.0" pfad/zur.iso
#
# Der private Schlüssel bleibt auf diesem Rechner – unterschrieben wird hier.

set -u
NAME="${1:-}"
[ -n "$NAME" ] || { echo "Aufruf: bash release-erstellen.sh \"1.1\" [ISO]"; exit 2; }
ISO="${2:-live-image-amd64.hybrid.iso}"
KURZ=$(echo "$NAME" | tr 'A-Z' 'a-z' | tr -d ' ')          # "1.0 RC2" → 1.0rc2
ORDNER=$(echo "$NAME" | tr ' ' '-')                         # "1.0 RC2" → 1.0-RC2
ZIEL="release/$KURZ"
DATEI="serafino-$KURZ.iso"

ok()   { echo "  ✓ $1"; }
warn() { echo "  ⚠ $1"; }
stopp(){ echo "  ✗ $1"; exit 1; }

echo "== Serafino-Release: $NAME =="

[ -d config ] || stopp "Bitte im Projektordner starten (cd ~/kids-distro)."
[ -f "$ISO" ] || stopp "ISO nicht gefunden: $ISO (erst bauen, oder Pfad angeben)"

# 0. Vorab-Prüfung (warnt nur)
if [ -x ./release-check.sh ] || [ -f ./release-check.sh ]; then
    bash ./release-check.sh >/dev/null 2>&1 && ok "release-check.sh ohne Fehler" \
        || warn "release-check.sh meldet etwas – bitte danach: bash release-check.sh"
fi

# 1. ISO in den Release-Ordner (ohne 2,7 GB zu kopieren, wenn möglich)
mkdir -p "$ZIEL"
rm -f "$ZIEL/$DATEI"
ln "$ISO" "$ZIEL/$DATEI" 2>/dev/null || cp "$ISO" "$ZIEL/$DATEI" || stopp "ISO konnte nicht nach $ZIEL kopiert werden"
ok "ISO: $ZIEL/$DATEI ($(du -h "$ZIEL/$DATEI" | cut -f1))"

# 2. Prüfsumme
(cd "$ZIEL" && sha256sum "$DATEI" > SHA256SUMS) || stopp "Prüfsumme fehlgeschlagen"
SUMME=$(cut -d' ' -f1 "$ZIEL/SHA256SUMS")
ok "SHA256: $SUMME"

# 3. Unterschrift
SCHLUESSEL=""
for k in "Serafino Paketarchiv" "Pingulinux Paketarchiv"; do
    gpg --batch --list-secret-keys "$k" >/dev/null 2>&1 && { SCHLUESSEL="$k"; break; }
done
if [ -n "$SCHLUESSEL" ]; then
    rm -f "$ZIEL/SHA256SUMS.asc"
    gpg --armor --detach-sign -u "$SCHLUESSEL" -o "$ZIEL/SHA256SUMS.asc" "$ZIEL/SHA256SUMS" \
        && ok "SHA256SUMS unterschrieben (SHA256SUMS.asc)" || warn "Unterschreiben hat nicht geklappt"
    gpg --armor --export "$SCHLUESSEL" > "$ZIEL/serafino-archiv.asc"
    gpg --verify "$ZIEL/SHA256SUMS.asc" "$ZIEL/SHA256SUMS" >/dev/null 2>&1 && ok "Unterschrift geprüft"
else
    warn "Kein Serafino-Schlüssel gefunden – Release ist NICHT unterschrieben"
fi

# 4. Release Notes: Dateiname, Größe und Prüfsumme eintragen
NOTES="release-notes/$KURZ.md"
GROESSE="ca. $(du -B1 "$ZIEL/$DATEI" | awk '{printf "%.1f GB", $1/1e9}' | tr . ,)"
if [ -f "$NOTES" ]; then
    sed -i -e "s|DATEINAME|$DATEI|g" -e "s|GROESSE|$GROESSE|g" -e "s|PRUEFSUMME|$SUMME|g" "$NOTES"
    grep -q "$SUMME" "$NOTES" && ok "$NOTES: Dateiname, Größe und Prüfsumme eingetragen" \
        || warn "$NOTES: Prüfsumme nicht eingetragen (Platzhalter PRUEFSUMME fehlt?)"
else
    warn "$NOTES fehlt – Release Notes bitte schreiben"
fi
grep -q '^release/' .gitignore 2>/dev/null || { echo 'release/' >> .gitignore; ok "release/ in .gitignore (die ISO kommt nicht zu GitHub)"; }

# 5. Nächste Schritte
cat <<EOF

== Fertig vorbereitet. Nächste Schritte ==

1) Hochladen zu SourceForge (Ordner $ORDNER):
   rsync -avP $ZIEL/ bigbear450@frs.sourceforge.net:/home/frs/project/serafino/$ORDNER/

2) README: Download-Link und Prüfsumme eintragen
   https://sourceforge.net/projects/serafino/files/$ORDNER/$DATEI/download
   SHA256: $SUMME

3) Hochladen zu GitHub und markieren (nur die Release-Dateien, nichts vom ISO-Bau):
   git add $NOTES README.md CHANGELOG.md .gitignore && git commit -m "Serafino $NAME" && git push
   git tag v$KURZ && git push origin v$KURZ

4) GitHub-Release v$KURZ anlegen: Text aus $NOTES, dazu SHA256SUMS, SHA256SUMS.asc und serafino-archiv.asc aus $ZIEL/
EOF
