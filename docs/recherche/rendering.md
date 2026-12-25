# Rendern: was das Bild hebt, ohne die leichte Stufe teurer zu machen
Stand 23.12.2026, three.js bei uns 0.188. Geprüft am Code, **nicht gemessen** (kein Browser gestartet). [B] = belegt mit Quelle, [E] = eigene Einschätzung.
Parallel in Arbeit, hier nicht doppelt vorgeschlagen: Rolle «Bild» (Farbabstimmung, Dunst, Fensterscheiben, Rheinfarbe in `himmel.js`), Rolle «Karten» (grössere Geländestücke, `sicht.js`/`world.js`).

## 1. So muss es sein
1. **Wenige eigenständige Objekte.** WebGPURenderer brauchte im Test eines Entwicklers (r183, RTX-4090-Laptop) bei 4000 Netzen 9,7 ms Prozessorzeit je Bild, WebGLRenderer 4,5 ms; das erste Bild 167 statt 32 ms. [B] [Forum 91904](https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904). Ziel leicht: höchstens 450 Aufrufe [E].
2. **Festes nach Material zusammenfassen, Gleiches als Instanzen;** indirektes Zeichnen kennt in WebGPU nur einen Aufruf je Netz, kein Multi-Draw. [B] [Chrome-Leitfaden](https://developer.chrome.com/docs/modern-web-guidance/guides/performance/large-scene-rendering)
3. **Renderbundles sparen nur Prozessorzeit, keine Aufrufe:** 23,7 → 15,9 ms bei 8000 Netzen (Messung des Autors). [B] [PR 28347](https://www.github.com/mrdoob/three.js/pull/28347). Bei rund 450 Objekten kleiner Gewinn [E].
4. **Keine Grafikprogramme während der Fahrt übersetzen:** nach `__ready` 0 blockierende `createRenderPipeline` [E, folgt aus 1: teures erstes Bild].
5. **Dreiecke über 10 Bildpunkte Fläche, je Detailstufe die Hälfte, unter 65 535 Ecken je Netz.** Das Android-Beispiel mit vielen Figuren zeigt rund 210 000 Dreiecke bei etwa 30 Bildern/s. [B] [Android](https://developer.android.com/games/optimize/geometry). Unsere 1,3 Mio. sind für Mittelklasse-Handys hoch; Ziel 0,6–0,8 Mio. [E].
6. **Eingebaute Intel-Grafik: wenige, schmale Bildspeicher; komprimierte Texturen; anisotrope Filterung auf sRGB-Texturen meiden;** Dreiecke zu Bildpunkten unter 1:4. [B] [Intel Xe-LP](https://www.intel.com/content/www/us/en/developer/articles/guide/lp-api-developer-optimization-guide.html)
7. **Texturen, die unterwegs nachkommen, bleiben auf der Grafikkarte komprimiert (KTX2):** 4–8× weniger Speicher und schnelleres Hochladen. WebP bleibt richtig, wo der erste Bildaufbau zählt. ETC1S taugt schlecht für Normalkarten. [B] [McCurdy](https://www.donmccurdy.com/2024/02/11/web-texture-formats/)
8. **Licht für feste Tageszeiten vorberechnen.** Far Cry 5 blendet gebackene Stützzeiten ([Vortrag 2018](https://www.advances.realtimerendering.com/s2018/The%20Challenges%20of%20Rendering%20an%20Open%20World%20in%20Far%20Cry%205%20(With%20Notes).pdf)); Assassin's Creed Shadows liefert 33 gebackene Stützbilder, die Xbox Series S läuft damit statt mit Raytracing ([SIGGRAPH 2025](https://www.realtimerendering.com/advances/s2025/content/Advances%202025%20-%20Raytracing%20the%20world%20of%20Assassin's%20Creed%20Shadows.pdf)). [B] Wir haben nur zwei Stimmungen, das ist der Idealfall [E].
9. **Tonwertkurve bewusst wählen:** ACES hebt den Kontrast und verschiebt helles Orange nach Gelb; AgX ist flacher und taugt als Basis für eigene Abstimmung. [B] [Übersicht](https://discourse.threejs.org/t/tone-mapping-overview/75204)
10. **Zeichenhöhe nie unter der Hälfte der Ausgabe,** auch mit zeitlicher Hochskalierung; Auflösung nur senken, wenn es die Bildrate nachweislich hebt. [E]
11. **Himmel zuletzt unter den undurchsichtigen Teilen,** damit er nur dort gerechnet wird, wo man ihn sieht. [E]

## 2. Abgleich
| Regel | Heute bei uns | Stand |
|---|---|---|
| 1 Aufrufe | Grenze 450 in `tools/bau/tor.py`; Prozessorzeit je Bild wird nicht gemessen | teilweise |
| 2 Zusammenfassen | `world.js`: Häuser und Strassen je 250 m ein Netz, ein Material; Bäume und Laternen als Instanzen | erfüllt |
| 3 Bundles | nicht benutzt; `sicht.js` blendet Teile laufend aus und ein, das passt nicht zu festen Bundles | bewusst nicht |
| 4 Übersetzen | Start gut (`sp0.compileAsync`, `VOR` in `main.js`). Aber `VOR.length = 0` danach: Material aus `SPAET` (Altstadt, Wahrzeichen, Rheinfall, Hallau …) wird erst beim ersten Zeichnen übersetzt, in three.js dann blockierend | teilweise |
| 5 Dreiecke | `tor.py` erlaubt 1,3 Mio.; Kacheln teilen Eckenlisten mit 77 000–161 000 Ecken (32-Bit-Index) | teilweise |
| 6 Intel | leicht: 1 Farbbild, Anisotropie 2 (nachgeladene Luftbilder in `lade()` aber fest 4), zwei Bildspeicher (Farbe + Bewegung) | teilweise |
| 7 KTX2 | keine. Leicht: Grundtexturen rund 32 MB, Luftbild 5,6 MB je Kachel, bei rund 20 Kacheln über 110 MB (gerechnet, unkomprimiert mit Verkleinerungen) | fehlt |
| 8 Festes Licht | nur Himmel und Umgebungsbild. Schattenkarte leicht: 124 × 124 m (`sonneMit`), dahinter **kein Schatten**. Abendsonne steht 16,7° hoch: ein 15-m-Haus wirft 50 m. Keine Verdunkelung in Gassen (GTAO erst ab «Schön»), nur Schmutzverlauf am Sockel (`HOUSE`) | fehlt |
| 9 Tonwerte | ACES, 0,86 / 0,80 (`licht()`); Farbabstimmung gerade in Arbeit | teilweise |
| 10 Auflösung | `FEIN[0]` 0,62 × `skal` bis 0,58 = **36 %**: Laptop 1536 × 864 → 553 × 311, Handy 915 × 412 → 412 × 185. Gesenkt wird unter 46 Bildern/s, auch wenn der Prozessor bremst oder das Gerät auf 30 begrenzt | fehlt |
| 11 Himmel | `sky.renderOrder = -10`: zuerst, also volle Fläche mit zwei Texturen, `atan`, `asin`, `pow` | fehlt |
| Fassaden nah/fern | echte Tiefe an der Startstrecke (`buildFronts`), sonst Fenster im Shader; harte Grenze bei 900 m (`has` in `HOUSE`), ab dort glatte Wand | teilweise |
| Rhein | leicht spiegelt nur den Himmel (`refl` 0): Häuser und Munot fehlen im Wasser, ausgerechnet im Startbild | fehlt |

## 3. Massnahmen, nach Wirkung durch Aufwand
Kosten «leicht»: − billiger, 0 gleich, + wenig teurer.
| # | Was genau | Datei | Prüfen | Aufw. | Kosten | Prinzip |
|---|---|---|---|---|---|---|
| 1 | **Himmel zuletzt:** `sky.renderOrder` von −10 auf 50 (undurchsichtig, Tiefentest an). Alpenbild ist durchsichtig und kommt ohnehin danach | `main.js` | Bild vorher/nachher gleich, auch Randenturm und Säckelamtshüsli | S | − | 4 |
| 2 | **Auflösung mit Gegenprobe:** nach dem Senken 2 s messen; unter 8 % Gewinn zurückstellen und Senken sperren. Untergrenze leicht 0,5 × Ausgabe (`skal` ≥ 0,8), auf dem Handy höchstens 0,55. Reicht das nicht: Sichtweite kürzen statt weiter verwischen | `main.js` `loop`, `feiner` | Prozessor künstlich 4× bremsen: Bild bleibt scharf; echtes Handy im Stromsparmodus | S | 0; auf langsamen Grafikchips + | 4, 3 |
| 3 | **Sonnenschatten für beide Stimmungen vorberechnen:** aus Gelände + Dächern (`deck`, 2 m) je Kachel und Sonnenstand in einem Durchlauf die Höhe, bis zu der Schatten liegt; als Eckenattribut an Gelände, Strassen, Häuser. Über `material.receivedShadowNode`: Schattenkarte nah, ab 45–60 m weich in den gebackenen Wert. Beim Wechsel mit `uTag` blenden | neu `licht.js`, `sicht.js`, `world.js` (`HOUSE`, `groundMat`, `roadMat`) | Goldene Stunde Schifflände und Altstadt: kein Schattenrand bei 60–100 m; `tor.py`: Durchgänge und Aufrufe gleich; Aufbau < 20 ms je Kachel | M | 0/+ | 3, 5, 1 |
| 4 | **Himmelsanteil je Ecke** (Gassen und Wandfüsse dunkler, Dächer hell) aus demselben Raster; bei Häusern im freien 4. Byte von `normal`, also ohne Mehrspeicher; an `aoNode`, wirkt nur auf Umgebungslicht | wie 3 | Vordergasse: Fuss der Wände 25–40 % dunkler als Traufe; Pipelines ≤ 80 | S nach 3 | 0 | 3, 5 |
| 5 | **Stadt spiegelt sich im Rhein ohne zweiten Durchgang:** `sicht.js` rechnet den Horizont schon in 512 Richtungen. Zusätzlich für die am Wasser gespiegelte Kamera rechnen, als Textur 512 × 1 (Winkel + Farbton) ins Wasser geben; liegt der gespiegelte Strahl darunter, Stadtfarbe statt Himmel, mit den Wellen verzerrt | `sicht.js`, `world.js` `water` | Startbild: Silhouette von Munot und Häusern im Wasser, zittert beim Fahren nicht; Durchgänge ≤ 5 | M | + (1 Textur) | 3, 5 |
| 6 | **Nachgeladenes Material vorab übersetzen:** in `spaeter()` je neuem Material ein Netz über `compileAsync` im Rahmen des Hauptdurchgangs, erst danach zeigen | `world.js` `zeigSpaeter`, `main.js` | `tor.py` erweitern: blockierende `createRenderPipeline` nach `__ready` = 0 | M | 0 | 4 |
| 7 | **Fenster weich ausblenden:** statt harter Grenze 500–900 m in die mittlere Farbe aus Wand und Glas | `world.js` `HOUSE` | Fahrt auf den Munot-Hang zu: kein Aufploppen | S | 0 | 3, 5 |
| 8 | **Messlücken schliessen:** Texturspeicher (Ziel leicht 150 MB) und Prozessorzeit je Bild ausweisen; Handy-Grenze 0,8 Mio. Dreiecke als Warnung | `tools/bau/tor.py` | Werte erscheinen im Protokoll | S | – | 4 |
| 9 | **AgX gegen ACES im Bildvergleich,** mit nachgezogenem Kontrast; erst wenn die Farbabstimmung der Rolle «Bild» steht | `main.js`, `himmel.js` | gleiche 8 Ansichten; Abendhimmel bleibt orange statt gelb, Titelbild passt dazu | S | 0 | 1, 3 |
| 10 | **Luftbilder als KTX2 (ETC1S),** nur für nachgeladene Kacheln; Startpaket bleibt WebP. Der Entpacker (527 KB, ungepackt) lädt erst nach dem Start | `tools/teile.py`, `world.js` `lade` | Speicher vorher/nachher; Dateigrösse höchstens +30 % (heute 152 KB im Mittel) | M | − | 4 |
| 11 | **Mittlere Ferne:** Häuserblöcke je Kachel stark vereinfacht (Körper + Dachfarbe) bis 3–4 km statt leerem Gelände | `tools/prep_fern.py`, `world.js` | Blick vom Munot: Stadt reicht bis zum Horizont; Dreiecke in der Grenze | L | + | 5, 3 |

**Reihenfolge:** 1, 2, 7, 8 sofort; dann 3 + 4 als ein Auftrag (grösster sichtbarer Gewinn); danach 5 und 6.

**Verworfen**
- `BatchedMesh`: three.js zeichnet unter WebGPU jedes Teil einzeln in einer Schleife (`WebGPUBackend.js`, Zeile 2193 ff.); wir fassen schon zusammen.
- Renderbundles und Aussortieren auf der Grafikkarte: Gewinn bei unserer Objektzahl klein, Umbau gross, beisst sich mit `sicht.js`.
- meshopt: Kacheln sind bereits ganzzahlig und gepackt; ein weiterer Entpacker lohnt nicht.
- GTAO, Bloom, echte Spiegelung oder Schattenstufen auf «leicht»: jeweils zusätzliche Durchgänge; 3, 4 und 5 ersetzen sie.
- Stufenloser Tageslauf, Nacht, nasse Strassen: gegen die Vorgaben. Stufenwechsel während der Fahrt: gegen `docs/SYSTEM.md`.
- Wechsel zurück zu WebGLRenderer: im Forum empfohlen, würde aber alle TSL-Materialien kosten.

## 4. Unsicher oder nicht gefunden
- Keine belastbare Messung WebGPU gegen WebGL auf Windows mit Intel-Grafik gefunden; die Forumswerte stammen von einer RTX 4090. Auf dem Firmenlaptop mit und ohne `?gl` vergleichen.
- Keine offizielle Obergrenze für Aufrufe, Dreiecke oder Speicher im Browser gefunden; 450 / 0,8 Mio. / 150 MB sind eigene Ziele.
- Alle «Kosten leicht» sind Schätzungen. Hier gibt es keine Grafikkarte, also erst auf Laptop und Handy bestätigen.
- Zu 3: Schatten über Kachelgrenzen fehlt, bis die Nachbarkachel da ist; dann neu rechnen. Auf 4-m-Gelände sind ferne Schattenkanten weich.
- Quellen wurden über Zusammenfassungen gelesen, nicht im Volltext; die Berichte zu Far Cry 5 und Assassin's Creed waren unvollständig lesbar. Bericht von Bruno Simon zu Folio 2025 nicht gefunden.
