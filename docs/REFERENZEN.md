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

## Prompt-Paket «3D Games» (@cryptowluha, geprüft 25.12.2026)
Acht Seiten von Dritten, laut Fusszeile eigene Prompts nach Tipps von Anthropic. Im amtlichen Leitfaden zu Opus 5.6 belegt: kurzer Zusatz für bessere Optik (15–40 % mehr Ausgabe, deutlich länger). Nicht im Leitfaden gefunden: Spiele, frischer Prüfagent, Rundenzahl; der frische Prüfagent steht aber in anderen Anthropic-Texten zu Code-Prüfung.
Schon bei uns: 01 spielbarer Kern, 02 Foto als Vorlage, 03 Bild ansehen und nachbessern, 07 Nachtarbeit. Neu übernommen: 06 fremder Blick, 04 als echter Durchgang. Nicht relevant: 08 Kurzvideos.

## Baku, zweite gründliche Prüfung (25.12.2026, 21:50, beide Artikel ganz im Original gelesen, fünf Bilder angesehen, Spiel geöffnet)
Spiel startet hier nicht (Prüfbrowser ohne 3D), Fahrgefühl und Tempo also ungeprüft.
Bilder: Nizami-Strasse im Gegenlicht, Kreisverkehr, Flugzeug bei den Türmen, Fahrer am Steuer, Terrasse (Beschreibung).
- **Trottinett:** im Bild belegt: Stehmodell in Orange, Erwachsener steht drauf, kein Helm, fährt in der Fussgängerzone zwischen Leuten. Unser Stehmodell passt.
- **Was das Strassenbild trägt:** tiefe Sonne genau in Strassenrichtung, lange Schatten auf glänzendem Pflaster, dichte Leute bis in die Ferne, Fassaden mit echter Tiefe (Quader, Gesimse, Balkone, Vordächer), Belag mit Muster, Möbel und Laternen im Vordergrund, heller Dunst am Ende der Gasse.
- **Was schwach ist:** Fenster als graue Flächen, Gesichter und Haare künstlich, verschwommene Ferne, Hausansichten abseits der Wahrzeichen geraten (steht so im Artikel).
- **Übernehmen für uns (Reihenfolge):** 1. Vordergasse und Fronwagplatz in der Goldenen Stunde mit Sonne in Gassenrichtung prüfen, Pflaster mit Glanz, mehr Leute in der Ferne (einfache Stufe). 2. Trottinett- und Velofahrende im Verkehr. 3. Roboterfahrer über alle Kreuzungen (dort 116 von 457 gescheitert, danach 22 von 468). 4. Ortskundiger Blick des Auftraggebers als letzte Prüfung.
- **Nicht übernehmen:** 253 MB, rund 6 GB Speicher, erzählte Geschichte, geschätzte Höhen und Fassaden (wir haben amtliche Daten).

## World Kart GP (Robert Bye, geprüft 25.12.2026)
Startseite des Artefakts gelesen (Quelltext der Seite, Beschreibung, Quellenliste). Spielcode, Bilder und Lizenztext nicht einsehbar, claude.ai ist im Prüfbrowser gesperrt, darum nicht gespielt.
- WebGPU, verlangt Computer mit guter Grafikkarte, Tastatur oder Gamepad. Kein Handy.
- 15 Strecken: Monaco und neun Städte sowie fünf Kartbahnen; je Stadt ein eigenes Paket, alle Streckendaten werden sofort vorgeladen, dazu Tempoanzeige und Tempobericht zum Kopieren.
- Daten: OpenStreetMap, Overture, IGN RGE ALTI, LiDAR HD, BD ORTHO, Copernicus, PLATEAU, Laserdaten Schottland. Gleicher Weg wie bei uns (amtliche Laserdaten).
- **Übernehmen:** Rückspiegel und Gegenlicht mit Sonnenstern prüfen; Fotomodus; Quellen kurz sichtbar mit Knopf für alles. **Nicht:** Rennen, Zeiten, Ranglisten.

## GTA-artiges Spiel in Unreal 5 (Post dodo213, r/aigamedev, geprüft 25.12.2026)
Nur der Post und ein Standbild. Zwei Suchen ohne Fund des Originals, Entwickler unbekannt.
- Standbild «Palermo»: Kopfsteinpflaster mit Schmutzrinnen, abgeblätterter Putz, Schachtdeckel, Kleinwagen. Wirkung kommt von Alterung und Kleinteilen am Boden.
- Karte erfunden und zusammengerückt (London, Amsterdam, Italien in 20 Sekunden), mit Schiessen und Missionen: Gegenteil unserer Regeln. Unreal läuft nicht im Browser.
- **Übernehmen:** Schmutz und Verwitterung an Sockeln, Rinnen, Schachtdeckel in den Altstädten.
