#!/bin/bash
# Bilder aus dem Spiel: bash tools/bau/bild.sh '<Einstellungen als JSON>' <Stufe 0..2> [breit hoch]  ->  bild/0.png, 1.png … und bild/log.txt
# Einstellungen: "intro" | {"auto":[x,z,yaw],"lade":8,"n":8} Auto an Ort (lade: Umgebung nachladen) | {"s":500} Meter auf der Rheinstrecke | {"cam":[[x,y,z,1],[zielx,y,z],fov],...} freie Kamera (4. Wert 1 = y absolut, sonst über Boden) | "zeit":"Tag"|"Abend" | "js":"…"
export PORT=${PORT:-8766}; bash tools/bau/server.sh; mkdir -p bild; rm -f bild/*.png; flock /tmp/browser.lock timeout 900 python3 -u tools/bau/bild.py "$1" ${3:-1000} ${4:-560} ${2:-0} > bild/log.txt 2>&1; cat bild/log.txt | cut -c1-400
