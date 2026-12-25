# Karte, Zielwahl, Routenführung, Ankunft

Stand 23.12.2026, gelesen im Hauptstand e3c67d9, ohne Browserlauf. **[B]** = durch die Quelle belegt, **[E]** = eigene Einschätzung.
Parallel ändert `platz/ziele` gerade `karte.js` und `ziele.js` (Lagen, Anfahrtspunkte, antippbare Namen, `ANFAHRT`). Zuerst zusammenführen, dann die Massnahmen hier.

## 1. So muss es sein
| Nr | Regel, überprüfbar | Beleg |
|---|---|---|
| R1 | Karte blendet sich ein, wenn man sie braucht, sonst nicht | [B] GTA 6 bietet drei Modi: Minikarte dynamisch, dazu mit Kompass, oder immer an; im dynamischen Modus holt man sie per Taste ([VGC](https://www.videogameschronicle.com/guide/gta-6-navigation-experience-explained-which-navigation-experience-should-i-pick/)). Vorschlag [E]: ohne Ziel klein und blass, mit Ziel voll |
| R2 | Abbiegehinweis = Pfeil + Meter; höchstens 1 Manöver, 2 nur bei kurzer Folge | [B] GTA 6 zeigt an Kreuzungen über der Minikarte Richtung und Distanz, die Route ist rosa ([allthings.how](https://allthings.how/gta-6-how-turn-by-turn-gps-directions-work/)); [B] Android-Auto-Vorlage: mindestens 1, bei rascher Folge 2 ([Google](https://developer.android.com/design/ui/cars/guides/templates/navigation-template?hl=en)) |
| R3 | Route ist in der Welt zu sehen, der Blick bleibt auf der Strasse | [B] Mafia III: Schild je Häuserblock ([Kotaku](https://kotaku.com/1787677357)); Mafia Definitive Edition: Schilder, Far Cry 5: blaue Spur ([Super Jump](https://medium.com/super-jump/mafia-definitive-editions-clever-navigation-system-772d9785f2ab)); Microsoft nennt die leuchtende, abschaltbare Bodenspur aus Fable III als Vorbild ([XAG 109](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/109)) |
| R4 | Erste Auswahl zeigt höchstens 6 Ziele, der Rest liegt eine Ebene tiefer | [B] Cameron Williams (früher Rockstar), GDC 2025: Symbolflut lähmt; er verweist auf die Studie mit 6 statt 24 Marmeladen ([finalboss.io](https://finalboss.io/players-dont-explore-anymore-ex-rockstar-devs-gdc), Bericht aus zweiter Hand). Übertragung auf 6 Ziele [E] |
| R5 | Vom Fahren zur laufenden Führung höchstens 2 Tipper, mit Adresse 3 | [E] Slow Roads startet mit einem Klick ([web.dev](https://web.dev/slow-roads/)); eine belegte Zahl für die Zielwahl fand ich nicht |
| R6 | Führung lässt sich beenden, aber nie durch einen einzelnen Fehltipper | [B] Knopf zum Beenden ist empfohlen (Google, wie R2); Schutz vor Fehltipper [E] |
| R7 | Kartenknöpfe mindestens 44 × 44 px, nie im Daumenbereich der Lenkung | [B] 24 px Minimum, 44 px für Wichtiges ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)); Lenkbereich [E] |
| R8 | Orte lernt man über Wahrzeichen: Der Name erscheint am Ort, nicht nur auf der Karte | [B] Versuch mit 34 Personen: ohne Hilfe danach 1605 m Weg nach Wegbeschreibung über Wahrzeichen, 4775 m nach Minikarte; beim Lernen war die Minikarte rund 2,8-mal kürzer ([Khan und Rahman](https://cs.brown.edu/~nkhan6/docs/khan_rahman_ijhci17.pdf)) |
| R9 | Übergang Strasse ↔ Karte ist eine Kamerabewegung, 1,0 bis 1,5 s, jederzeit abbrechbar; bei reduzierter Bewegung nur Überblendung | [B] Mapbox beachtet die Systemeinstellung standardmässig ([Mapbox](https://docs.mapbox.com/mapbox-gl-js/api/map/)); Dauer [E]; Vorbild Bike Around NYC laut `docs/REFERENZEN.md` |
| R10 | Ankunft zeigt das Ziel: Kamera dreht zum Bauwerk; fehlen mehr als 45 m, wird es gesagt | [E]; ähnlich [B] Forza Horizon 6: Strassen und Bildausschnitt der Nachi-Fälle wurden für den Blick aus dem Auto geplant ([Xbox Wire](https://news.xbox.com/en-us/?p=221433)) |
| R11 | Karte ist bei jeder Zoomstufe scharf und öffnet in unter 200 ms | [E] |
| R12 | Karte und Führung gehen auch mit dem Gamepad | [B] In Forza Horizon 6 setzt man den Wegpunkt auf der Karte und startet dann per Steuerkreuz AutoDrive ([Forza Support](https://support.forza.net/hc/en-us/articles/51644264237075-Forza-Horizon-6-Accessibility-Support)) |

## 2. Abgleich
| Regel | Heute bei uns | Stand |
|---|---|---|
| R1 | `karte.js` `#mk`: immer sichtbar, 112 bis 168 px, dreht mit der Fahrtrichtung, zeigt fest rund 190 m voraus (bei 80 km/h gut 8 s) | teilweise |
| R2 | `main.js` `navTick`: «↰ in 120 m links: Name» in `#ab` oben links, immer ab 260 m (bei 30 km/h 31 s vorher), also drei Angaben für dasselbe | teilweise |
| R3 | Die Route wird nur auf Mini- und Grosskarte gezeichnet (`karte.js` `spur`). In der Welt: nichts | **fehlt** |
| R4 | `ziele.js` `TOP`: 36 Ziele + Tour in 7 Gruppen, als graues System-Auswahlfeld ohne Bild; insgesamt 71 Orte | **fehlt** |
| R5 | Antippen auf der Karte 2 Tipper, über die Liste 3. Jeder Tipp startet sofort und schliesst die Karte, ohne Vorschau. Ein Tipp auf «Munot» heisst heute «Ziel auf der Karte» (in `platz/ziele` in Arbeit) | teilweise |
| R6 | `$('goal').onclick`: ein Tipp löscht die laufende Route, ohne Rückweg. Danach steht dort «Rheinfall» samt Distanz, obwohl niemand das gewählt hat (`stopp`) | **fehlt** |
| R7 | Knöpfe 46 px: gut. Aber `#mk` liegt unten links in den linken 60 %, wo der Lenkdaumen aufsetzt (`main.js` `pointerdown`): Wer dort ansetzt, lenkt nicht, sondern öffnet beim Loslassen die Karte | teilweise |
| R8 | `PL` und `#place` nennen Orte beim Vorbeifahren, klein unten. Beschriftung der Karte in der Reihenfolge von `PL`: Quartiere verdrängen Sehenswürdigkeiten wie den Munot | teilweise |
| R9 | `zeige()` schaltet hart um. Baustein vorhanden: `title()` gleitet beim Start in 1,5 s | **fehlt** |
| R10 | `navTick`: 14 m vor dem Wegende Text «Angekommen». Die Kamerafahrt `finale` gibt es nur am Ende der Startstrecke; wer «Rheinfall» als Ziel wählt, endet rund 150 m davor und sieht sie nicht. Mit unserem Netz gerechnet: Bei 10 der 36 `TOP`-Ziele endet der Weg mehr als 45 m vor dem Punkt; gesagt wird es nur bei Namen auf «turm». Ohne Hinweis z. B. Engeweiher 160 m, Säckelamtshüsli 97 m, Schloss Laufen 81 m, Munot 58 m | teilweise |
| R11 | Ein einziges Bild für 33 × 15 km: 0,17 px/m am Handy (14 MP, 53 MiB), 0,22 am Laptop (24 MP, 90 MiB). Am Handy schon beim Öffnen 1,8-fach gestreckt, ganz hineingezoomt rund 59-fach. Es wird erst beim ersten Öffnen gezeichnet, in einem Stück | **fehlt** |
| R12 | `padTick`: Fahren und Kamera ja, Karte nein | **fehlt** |
| Zusatz | Hinter der offenen, deckenden Karte wird die 3D-Welt weiter gezeichnet, und das Auto rollt weiter (`loop`, `step1`: keine Abfrage von `KA.offen`) | Mangel |

Gut und beizubehalten: Wegsuche inklusive Altstadt-Fahrverbot (in Node 4 bis 76 ms je Ziel), Neuberechnung nach 1,6 s neben der Route, eigene Adresssuche, Direktlink `?ziel=`.

## 3. Massnahmen, nach Wirkung durch Aufwand
| Nr | Was genau | Datei | Prüfen | Aufwand | Prinzip |
|---|---|---|---|---|---|
| M1 | **Fehltipper weg.** Tipp auf `#goal` öffnet immer die Karte, dort ein Knopf «Führung beenden». Ohne Ziel steht nur «Wohin?», kein vorgetäuschtes «Rheinfall». Minikarte auf Touch nach oben links unter `#goal`, aus dem Lenkbereich | `main.js` Z. 196 und 225, `karte.js` CSS | Nach 20 Tippern in der linken unteren Ecke ist nie eine Karte offen, keine Route weg | S | 4 |
| M2 | **Ankunft mit Blick.** Führung endet unter 25 m; die Kamera dreht 2,5 s zum echten Zielpunkt, jede Eingabe bricht ab. Rest über 45 m bei allen Zielen melden («noch 80 m zu Fuss»), nicht nur bei Türmen. «Rheinfall» löst `finale` aus. Name nur einmal | `main.js` `fuehre`, `navTick` | Alle `TOP`-Ziele in Node: Rest gemeldet, wenn über 45 m; Bild von 5 Ankünften: Ziel im mittleren Bilddrittel | S–M | 3, 5 |
| M3 | **Route auf der Strasse.** Ein Band aus rund 40 Stücken (1,2 m breit, rosa mit hellem Rand) aus `NV.l.glatt(s)` + `groundAt`, 3 cm über der Fahrbahn, `polygonOffset` wie beim Autoschatten. Sichtbar 5 s nach dem Start der Führung und von 120 m vor bis 20 m nach jeder Abbiegung, sonst aus. Ein Netz, ein Material, 1 Zeichenaufruf; nur Punkte nachführen, die neu dazukommen. Beim Aufwärmbild anmelden | neue `spur.js`, Aufruf in `navTick` | `tor.py` grün; Bilder an 5 Abbiegungen, auf Brücke und Kuppe ohne Flackern; Testperson findet Munot → Bahnhof ohne Blick auf die Karte | M | 1, 3, 4 |
| M4 | **Text kürzen.** `#ab` nur Pfeil + Meter, 7 s vor der Kreuzung statt fest 260 m (mindestens 60 m); Strassenname weg | `main.js` `navTick` | Höchstens 8 Zeichen; bei 30 km/h ab 60 m, bei 80 km/h ab rund 155 m | S | 4 |
| M5 | **Karte anhalten und entlasten.** Bei offener, deckender Karte `zeichne()` auslassen und `drive` pausieren | `main.js` `loop`, `step1` | Zeichenaufrufe bei offener Karte 0; Auto steht nach 10 s an derselben Stelle | S | 4 |
| M6 | **Sechs Bilder statt Auswahlliste.** Beim Öffnen sechs Kacheln mit eigenem Spielbild und kurzem Namen: Munot, Rheinfall, Altstadt (Fronwagplatz), Säckelamtshüsli, Schloss Laufen, Stein am Rhein. Darunter «Alle Ziele», auf die 25 gekürzt, die laut Projektnotizen (Memory) gewünscht sind; heute 36. Bilder erst beim ersten Öffnen laden (6 × rund 10 KB) | `karte.js`, `ziele.js`, neuer Ordner `ziel/` | 2 Tipper bis zur Führung; Startpaket gleich gross; auf 360 px Breite alles ohne Scrollen | M | 3, 4, 5 |
| M7 | **Scharfe Karte.** Ab Zoom 0,3 nur den sichtbaren Ausschnitt mit `zeichne()` in Bildschirmauflösung neu zeichnen (120 ms nach der letzten Bewegung, bis dahin altes Bild strecken). Grundbild auf 0,1 px/m senken (rund 5 MP) und nach dem Start in Ruhe vorbereiten. Reihenfolge der Namen: `TOP` vor Quartieren | `karte.js` `gross`, `zeichne` | Öffnen unter 200 ms am Handy; Speicher unter 25 MiB; Munot immer beschriftet | M | 2, 4 |
| M8 | **Kartenflug.** Kamera steigt in 1,2 s vom Auto auf rund 700 m, dreht nach Norden und blendet in die gezeichnete Karte über. Dafür muss die Karte mit demselben Massstab öffnen: Bildhöhe ÷ (1,155 × Höhe), also rund 1 px/m; danach zoomt sie von selbst zur Route. Nach der Wahl fliegt sie zurück hinter das Auto. Höher geht nicht: Kacheln liegen nur bis 2,7 km bereit, der Dunst deckt ab etwa 1 km. Erst nach M5 und M7 | `main.js` neben `title()`, `karte.js` `zeige` | Versatz Munot zwischen 3D und Karte unter 10 px; auf «Leicht» unter 450 Zeichenaufrufen, sonst nur Überblendung; `prefers-reduced-motion` ohne Flug | L | 1, 3 |
| M9 | Gamepad: Taste «Zurück» öffnet die Karte, Steuerkreuz wählt die Kachel, A startet, B schliesst | `main.js` `padTick` | Ziel ohne Maus wählbar | S | 4 |

**Verworfen, weil gegen die Vorgaben:**
- Erfundene Wegweiser im Stil von Mafia: nur was es wirklich gibt. Das Band aus M3 ist erkennbar Anzeige, kein Bauwerk.
- Kartenflug mit **Landen am Ziel** (Bike Around NYC): käme einer Auswahl des Startorts gleich. `docs/REFERENZEN.md` führt «dort landen» als passend; das muss die Leitung entscheiden. Empfehlung: Flug ja, danach zurück zum Auto.
- Aufgedeckte Karte mit Nebel wie in Forza Horizon 6 und Sammelzähler: braucht Speichern, wirkt wie eine Mission.
- Sprachansagen, Ankunftszeit, Verkehrslage, dauernde Linie über die ganze Strecke: zu viel Anzeige.

## 4. Unsicher oder nicht gefunden
- Bike Around NYC: Suche ergab keine Seite dazu; Angaben stammen nur aus `docs/REFERENZEN.md`. Vom Kartenflug sind weder Dauer noch Höhe belegt.
- GTA 6: Spielhilfen von Redaktionen, keine Rockstar-Quelle. Ob dort eine Route auf der Strasse liegt, ist offen; belegt sind nur Menüpunkte wie «GPS Route» und «In-World Markers» ([NerdsChalk](https://nerdschalk.com/gta-6-navigation-experience-settings/)).
- Forza: Die Support-Seite sagt nichts zur Routenlinie. Googles Kameraseite war für automatische Abrufe gesperrt, deshalb keine Google-Maps-Regel zur Kamera.
- Die Distanzen in M3 und M4 und alle Zeitwerte mit [E] sind Startwerte für einen Fahrversuch, keine Normen.
- Nicht gemessen: Öffnungsdauer der Karte auf echten Handys, Bildrate beim Blick von oben, wie oft der Daumen die Minikarte trifft.
- Recherche: rund 25 Abrufe statt 20, davon 2 gesperrt.
