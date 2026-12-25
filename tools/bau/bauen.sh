#!/bin/bash
# Baut spiel.js und start.pak und trägt die Versionen in index.html ein. Aufruf im Projektordner (jede Arbeitskopie hat ihren PORT, siehe platz.sh).
set -e; export PROJ=$PWD PORT=${PORT:-8766}; bash tools/bau/server.sh; B=/tmp/bau_$PORT; mkdir -p $B; ln -sfn /home/claude/bau/node_modules $B/node_modules; cp /home/claude/bau/package.json tools/bau/bau.mjs $B/; (cd $B && node bau.mjs | head -1); [ "$1" = js ] || flock /tmp/browser.lock python3 tools/bau/paket.py
a=$(md5sum spiel.js|cut -c1-8); b=$(md5sum start.pak|cut -c1-8); sed -i -E "s/spiel\.js(\?v=[0-9a-f]*)?\"/spiel.js?v=$a\"/g; s/PAKV='[0-9a-f]*'/PAKV='$b'/" index.html; echo "spiel $a  paket $b  js gzip $(gzip -9c spiel.js|wc -c)"
