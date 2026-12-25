#!/bin/bash
# Serafino-Webseite (Ordner webseite/ im Projekt) nach https://serafino-os.github.io bringen.
# Aufruf: bash ~/kids-distro/webseite-veroeffentlichen.sh
# Das Paketarchiv (docs/repo, docs/repo-test) bleibt bei bigbear4501.github.io/Serafino –
# daran hängen alle installierten Rechner.
set -e
PROJ="${1:-$HOME/kids-distro}"
ZIEL="$HOME/serafino-os.github.io"
URL="https://github.com/serafino-os/serafino-os.github.io.git"
[ -d "$PROJ/webseite" ] || { echo "Ordner $PROJ/webseite fehlt."; exit 1; }
command -v rsync >/dev/null || { echo "rsync fehlt: sudo apt install rsync"; exit 1; }
if [ ! -d "$ZIEL/.git" ]; then
    git clone "$URL" "$ZIEL"
fi
cd "$ZIEL"
git pull --ff-only 2>/dev/null || true
rsync -a --delete --exclude .git "$PROJ/webseite/" "$ZIEL/"
touch "$ZIEL/.nojekyll"
git add -A
if git diff --cached --quiet; then
    echo "Webseite unverändert – nichts hochzuladen."
    exit 0
fi
git commit -q -m "Webseite aktualisiert (Projekt $(git -C "$PROJ" log -1 --format=%h))"
git push -u origin HEAD:main
echo
echo "Fertig. In 1–2 Minuten zu sehen: https://serafino-os.github.io"
