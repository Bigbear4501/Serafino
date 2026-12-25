#!/bin/bash
# Profilseite der Organisation serafino-os (github.com/serafino-os) veröffentlichen.
# Quelle: Ordner github-profil/ im Projekt. Ziel: Repository serafino-os/.github
# Aufruf: bash ~/kids-distro/github-profil-veroeffentlichen.sh
set -e
PROJ="${1:-$HOME/kids-distro}"
ZIEL="$HOME/serafino-os-profil"
URL="https://github.com/serafino-os/.github.git"
[ -d "$PROJ/github-profil" ] || { echo "Ordner $PROJ/github-profil fehlt."; exit 1; }
command -v rsync >/dev/null || { echo "rsync fehlt: sudo apt install rsync"; exit 1; }
if [ ! -d "$ZIEL/.git" ]; then
    git clone "$URL" "$ZIEL" || { echo "Klonen ging nicht. Gibt es das Repository serafino-os/.github schon (öffentlich)?"; exit 1; }
fi
cd "$ZIEL"
git config user.name >/dev/null || git config user.name "$(git -C "$PROJ" config user.name)"
git config user.email >/dev/null || git config user.email "$(git -C "$PROJ" config user.email)"
git pull --ff-only 2>/dev/null || true
rsync -a --delete --exclude .git "$PROJ/github-profil/" "$ZIEL/"
git add -A
if git diff --cached --quiet; then
    echo "Profilseite unverändert – nichts hochzuladen."
    exit 0
fi
git commit -q -m "Profilseite aktualisiert (Projekt $(git -C "$PROJ" log -1 --format=%h))"
git push -u origin HEAD:main
echo
echo "Fertig. Zu sehen auf: https://github.com/serafino-os"
