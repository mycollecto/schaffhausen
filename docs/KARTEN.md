# Karten und Gelände: Aufbau und Erweiterung auf den Kanton

## So liegt die Karte heute
Kacheln von 1 km × 1 km (LV95, Name = Südwestecke in km, z. B. `2690_1283`). Weltkoordinaten: x = E − 2689500, z = 1283500 − N, y = Höhe − 380.

| Datei je Kachel | Inhalt | Mittel je km² | Budget je Kachel |
|---|---|---|---|
| `g_*.bgz` | Höhen im 4-m-Raster (swissALTI3D), Bäume und Büsche (LFI) | 115 KB | 200 KB |
| `b_*.bgz` | Häuser (swissBUILDINGS3D 3.0), Wandkanten zum Anstossen | 86 KB | 1300 KB (Altstadt), sonst meist unter 100 KB |
| `o_*.webp` | Luftbild 1024 × 1024 (SWISSIMAGE) | 157 KB | 260 KB |
| **zusammen** | 236 Kacheln = 84 MB | **358 KB** | **400 KB im Mittel** |

Dazu gemeinsame Dateien: `roads.json` (aufgeteilt in `_a`/`_b`), `bahn.json` (`_a`/`_b`), `world.json` (Wasser, Brücken), `water.bgz`, `hoehen_a/_b.bgz`, `fern.bin` (`_a`/`_b`, grobe Fernsicht aller Kacheln, 3,4 KB je Kachel).


## Laden und Wegräumen (`world.js`)
- `nachladen` holt die nächste Kachel, sobald ihr Rand näher als rund 780 m ist, und baut sie in Häppchen von 3,5 ms je Bild.
- `GRENZE` ist die harte Obergrenze nachgeladener Kacheln: Handy 9, leicht 12, mittel 16, hoch 20 (dazu die zwei Startkacheln). Die fernste geht zuerst; was näher als 900 m ist, bleibt.
- An die Stelle einer entladenen Kachel tritt sofort ihre Fernsicht. Ausgetauscht wird erst, wenn alle neuen Teile sichtbar sind, darum nie ein Loch im Boden.
- `buendle` legt kleine Nachbarstücke bis rund 6000 Dreiecke zusammen.
- Messen: `window.__kacheln` (Stand, Bauzeiten in ms, Netze je Kachel, Zahl der entladenen).
- **Anderer Server:** nur die Konstante `KACHELN` oben in `world.js` ändern, z. B. `'https://kacheln.example.ch/v1/'`. Dort liegen `g_`, `b_`, `o_`. Bedingungen: CORS-Kopfzeile `Access-Control-Allow-Origin`, unveränderliche Adressen (bei neuen Daten neuer Ordner `v2/`). Die Startkacheln kommen weiter aus `start.pak`. `sw.js` speichert heute nur Dateien der eigenen Adresse zwischen und müsste die neue Adresse dazunehmen.

## Eine neue Gemeinde, Schritt für Schritt
Arbeitsordner `<w>` ausserhalb des Projekts, darin `work/` und `out/data/`. Quellen: swisstopo (Open Government Data, Quellenangabe Pflicht), BAFU/WSL (Bäume), OpenStreetMap (ODbL).

1. **Gebiet:** Gemeindegrenze aus swissBOUNDARIES3D als WKT in LV95 nach `work/area.wkt`; `work/kacheln.json` mit `neu` (neue Kacheln) und `rand` (Bestand am Rand).
2. **Adressen der Rohdaten:** `tools/items.py work/area.wkt` → `work/items.json` (Verzeichnis von data.geo.admin.ch).
3. **Gelände und Luftbild:** `tools/prep_raster.py work/area.wkt` → `h_*.bin`, `o_*.jpg`.
4. **Häuser:** `tools/prep_buildings.py work/area.wkt` → `b_*.bin`, `index.json`.
5. **Strassen, Wasser, Brücken:** swissTLM3D-Ausschnitt nach `work/tlm_orig.gpkg`, dann `tools/prep_ramps.py`, `prep_tlm.py`, `prep_tunnel.py`, `prep_roads.py` → `roads.json`, `world.json`.
6. **Bäume und Einpassen:** `tools/prep_veg.py`, dann `tools/prep_fit.py` (zieht das Gelände auf Strassenhöhe) → `g_*.bgz`, `b_*.bgz`.
7. **Einfügen:** im Projekt `python3 tools/merge_gebiet.py <w>`, `tools/merge_bruecken.py <w>`, `tools/prep_brueckenenden.py <w>`; mit Fluss oder See `tools/prep_wasser.py <w>` (am bestehenden Rhein `prep_rhein.py`); Gleise `tools/prep_gleis_neu.py <w>`; neue Häuser `tools/prep_fensterraster.py schreiben <Kacheln>`; Tempolimiten `tools/prep_verkehr.py`.
8. **Fernsicht, dann Aufteilen:** `tools/prep_fern.py`, danach `tools/teile.py` (Reihenfolge wichtig).
9. **Prüfen:** `python3 tools/prep_pruefe.py` muss «KACHELN GUT» melden (Budget, Kanten, Strassen, Fernsicht). Dann `bash tools/bau/bauen.sh`, `python3 tools/bau/tor.py`, Testfahrt über alle Ränder des neuen Gebiets.
10. **Zwischenspeicher:** Wurden bestehende Kacheln geändert, `DATA` in `sw.js` hochzählen.

Orte und Wahrzeichen sind ein eigener Auftrag: ein Bauwerk als Generator und eine Zeile in `SPAET`.

## Der ganze Kanton
**Stand 25.12.2026: eingebaut, 444 Kacheln, 144 MB.** Die Schätzung darunter war die Planung.

298 km² × 358 KB = **107 MB**. Weil Kacheln an der Grenze ganz geladen werden und der Kanton aus drei Teilen besteht, sind es eher 400 Kacheln, also rund **143 MB** (Schätzung). Heute vorhanden: 236 Kacheln, ein Teil davon in Zürich und Thurgau.

| Ausgelieferte Seite | heute | mit Kanton (400 Kacheln) |
|---|---|---|
| Kacheln `g_`, `b_`, `o_` | 84 MB | 143 MB |
| alles Übrige | 55 MB | rund 58 MB |
| **zusammen** | **360 MB** | **rund 420 MB** |

**Grenze von GitHub Pages:** Die veröffentlichte Seite darf höchstens 1 GB gross sein; für das Quell-Repository werden höchstens 1 GB empfohlen, dazu kommen 100 GB Datenverkehr im Monat als weiche Grenze und ein Abbruch, wenn das Veröffentlichen länger als 10 Minuten dauert. Quelle: [GitHub Docs, GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).

Folgen:
- Der Kanton passt in dieses Format. Die Seite ist nicht der Engpass.
- Enger ist das **Repository**: `.git` ist schon 842 MB gross, weil jede alte Fassung jeder Kachel bleibt. Kacheln darum selten und nur fertig einchecken; vor dem Kanton auf einen eigenen Kachelserver oder ein zweites Repository umziehen (`KACHELN`).
- Bei 100 GB im Monat und rund 10 MB je Besuch reicht es für etwa 10 000 Besuche.

## Was vor dem Kanton noch fehlt
- `roads_b.json` und `world.json` sind je eine Datei für alles. Ab etwa doppelter Fläche je Region aufteilen, sonst wächst der Start (`world.json` gehört zum Startpaket).
- `teile.py` und `hoehen_*` nennen die Startkacheln fest; das bleibt so, neue Gebiete landen von selbst in `_b`.
