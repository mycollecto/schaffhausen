# Referenzprojekte: Abgleich mit Rhy City

Stand 23.12.2026. Code und Inhalte der Projekte werden nicht übernommen, nur die Arbeitsweise. Quellen: browsergaming.com, neongamewall.com, vibegamer.io (Berichte über Bike Around NYC), Projektseiten der übrigen Spiele. Nicht einsehbar: der Thread des Entwicklers auf X (für Automaten gesperrt), der Quellcode von Bike Around NYC, das laufende Spiel (Testbrowser ohne Grafikkarte).

## Bike Around NYC (Manhattan)
| Was dort gemacht wird | Passt zu unseren Prinzipien? | Bei uns |
|---|---|---|
| Fester Start an einer Strasse, davor Blick von oben | ja (Wow, schneller Start) | fertig: Rheinbrücke mit Munot |
| Wartezeit von 48 s auf unter 20 s gesenkt | ja | Ziel unter 10 s, Start 6 MB; auf echten Geräten noch zu messen |
| Vier Bildstufen (Low bis Film) | ja | fertig: Leicht, Schön, Film |
| three.js mit WebGPU | ja | fertig, dazu Rückfall auf WebGL |
| Offene Daten: OpenStreetMap, Overture, Stadt; Bäume, Hydranten, Stationen am echten Ort | ja | fertig: swisstopo, OSM, 1661 Dinge, Bäume aus LiDAR |
| Ladennamen erfunden | nein («nur was es wirklich gibt») | bewusst nicht: neutrale Fronten statt erfundener Namen |
| Karte: Kamera hebt von der Strasse ab, Ort anklicken, dort landen | ja, starker Wow-Effekt | **offen, nächster Kandidat** |
| Passanten in grosser Zahl | teilweise | Altstadt ja, ausserhalb wenige (Vorgabe) |
| 467 kleine Szenen zum Entdecken, kein Punktestand | teilweise (keine Missionen) | **offen:** nur echte Orte, ohne Zähler im Bild |
| Tageszeit als Regler, auch Nacht | nein | bewusst nur Tag und Goldene Stunde |
| Lenker im Bild, Velo | teilweise | Auto von hinten; Velo vorhanden |
| Sehr kleine Aufträge je Agent | ja | eingeführt (`docs/SYSTEM.md`, Rollen und Kleinaufträge) |
| Testroboter sucht Stellen zum Steckenbleiben | ja | in Arbeit: `tools/bau/abfahren.py` |
| Eigenes Team nur für Geschwindigkeit | ja | in Arbeit: Kleinauftrag «Startzeit» |

## Tokio (jeantimex/tokyo und Shibuya-Projekt)
| Was dort gemacht wird | Bei uns |
|---|---|
| Kacheln von 256 m, Aufbau im Hintergrundprozess | wir: 1 km, Aufbau in Scheiben; feinere Kacheln prüft «Karten» |
| Nah echte Fassade, fern Luftbild | teilweise: Fernsicht grob; Zwischenstufe fehlt |
| Dunkles Titelbild mit Balken | wir zeigen sofort das fertige Startbild |

## Weitere
| Projekt | Übernommen oder vorgesehen |
|---|---|
| Slow Roads | Detail nur entlang der Strasse; Start im Mittel wenige Sekunden: unser Massstab |
| World Explorer | feste Obergrenze für Kacheln, Handy kleiner: in Arbeit bei «Karten» |
| Bruno Simon, Folio 2025 | feste Reihenfolge je Bild; komprimierte Texturen (KTX2) vorgesehen |
| 3DTilesRendererJS | harte Speichergrenzen, fernste Kachel zuerst weg |
| three.js-Forum | wenige Shader-Varianten, Aufwärmbild vor der Freigabe: fertig |

## Blender-Arbeitsweisen für KI-Agenten
| Projekt | Urteil |
|---|---|
| 3DWorldBuilding.skill (18.12.2026, MIT) | Für Blender-Filme und Standbilder; schliesst three.js ausdrücklich aus. Nicht installieren. Übernommen: Muster zuerst, Belegstufen, feste Vergleichskameras |
| world-building-skills (2.12.2026, MIT) | Näher an uns: Bauwerke aus Karten und Fotos für Echtzeit, aber für Unreal Engine 5.9 (Nanite, Lumen), beides gibt es im Browser nicht. Übernommen: Steckbrief, Rang nach Sichtbarkeit, vier Tore -> `docs/BAUWERKE.md` |

## Reihenfolge der offenen Punkte
1. Start und Ruckeln auf echten Geräten bestätigen (Firmenlaptop, Handy)
2. Testroboter-Mängel abarbeiten
3. Kartenflug: Kamera hebt ab, Ziel antippen, dort landen
4. Zwischenstufe für Häuser in mittlerer Entfernung, KTX2
5. Kanton Schaffhausen nach `docs/KARTEN.md`

## Eingaben vom 25.12.2026, Abend
| Projekt | Geprüft | Für uns |
|---|---|---|
| Absheron 1:1 (Baku, absheron.pages.dev, Bericht tedroid.com/meqale/baki-simulyasiyasi-brauzerde) | Artikel gelesen, Spiel nicht gestartet (keine Grafikkarte) | **Übernommen:** kleine Aufträge mit eigenen Dateien; wenige Agenten gleichzeitig, weil alle auf denselben Prüfplatz warten (dort rund 1900 von 5459 Dollar durch Warten verloren); nach jedem Bau selbst hinschauen, Tests finden schwebende Häuser nicht; Neueres Foto gilt bei Widerspruch. **Prüfen:** Roboterfahrer über alle Knoten und Brücken mit Zählung der Hänger (`tools/bau/abfahren.py` ausbauen), Roboter-Fussgänger durch alle Eingänge und Treppen, Bewegungsdaten 100STYLE (CC BY 4.0) für Passanten. **Vergleich:** dort 253 MB und 1000 bis 1900 Zeichenaufrufe je Bild, bei uns 6 MB Start und unter 320 |
| Treeline Downhill (lch-games.itch.io, französische Berge aus IGN-LiDAR) | Beschreibung gelesen | Läuft auch auf dem Handy, ein klares Erlebnis je Strecke, sichtbare Neuigkeiten je Aktualisierung. **Prüfen:** Velo in Ich-Perspektive mit Lenker und Händen, passend für den Randen. Rennen und Ranglisten nicht (Auftraggeber: keine Missionen) |
| 3DWorldBuilding.skill, erneut geprüft | Unverändert seit 18.12.2026, ganzer Text gelesen | Bleibt: nur für Blender. Neu übernommen: bei widersprüchlichen Quellen beide Lesarten notieren, vor und nach grossen Änderungen dieselben Messwerte festhalten |
