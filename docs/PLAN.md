# Bauplan (Stand 24.12.2026)

Grundlage: `docs/REFERENZEN.md` und die fünf Berichte in `docs/recherche/`. Reihenfolge nach Wirkung für den Spieler geteilt durch Aufwand. Jede Änderung geht durch `tools/bau/tor.py` und `tools/bau/gefuehl.py`; auch bei reinen Oberflächenänderungen beide, und jede Zeile lesen (24.12.: Kartenfehler ging so live). Messbericht vom echten Gerät: `?bericht` (`bericht.js`).

## Erledigt am 23.12.
Start in einem Paket · schärferes Bild am Handy · neue Farbstimmung und spiegelnde Fenster · Kachelsystem mit Speichergrenze (`docs/KARTEN.md`) · ruhigerer Verkehr · Kursschiff nur oberhalb der Brücke · Motor-, Stoss- und Rheinfallton · Lenkung nach Tempo · keine Wand mehr durchfahrbar · keine hängenden Tasten · Karte hält das Spiel an · «Führung beenden» · ruhiges Bild · Logo · verständliche Meldung ohne 3D

## Erledigt am 24.12.
Fenster, Läden und Rahmen der Wohnhäuser nach echter Bauzeit (GWR) · Auto federt Stufen ab · Ankunft: Kamera schwenkt zum Ziel, am Rheinfall Schlussfahrt · Routenband auf der Strasse (`spur.js`) · dichte Tannen, nah und in mittlerer Entfernung (`baum.js`) · sechs Ziele mit Bild auf der Karte (`tools/titel/ziele.py`) · abgeschnittene Fenster behoben: ein Raster je Wand (`tools/prep_fensterraster.py`), eine Bauzeit je Gebäude (`tools/prep_epoche_einheit.py`) · weichere Schattenkanten, hellere Baumkronen im Gegenlicht · Brücke im Budget (1,3 Mio. Dreiecke): ferne Rahmen ohne Schatten und Spiegelung (`userData.fein`), nur sichtbare Autos · Tipp auf die Minikarte wählte ungewollt ein Ziel · Pfeiler, Laternen und Bänke neben statt auf der Strasse (`tools/prep_pfeiler.py`, `tools/bau/standort.py`) · ein Drittel weniger Zeichenaufrufe auf «Leicht» · Meldung, wenn das Gerät die 3D-Grafik beendet

Abends: Kreisel am Obertor als durchgehende Platte über den Gleisen (`obertor.js`, `tools/prep_obertor.py`) · 13 Tunnelportale mit Durchfahrt: Fäsenstaub, Cholfirst, Galgenbuck und zwei kurze an der N4 (`tunnel.js`, Prüfung `tools/bau/tunnel.py`)

## Messungen auf echten Geräten (`?bericht`)
24.12., 14:07: Android, ARM Valhall, «Leicht», WebGPU: Start 9,6 s, im Mittel 23 Bilder/s, langsamste 5 % unter 9, Auflösung ohne Wirkung → der Prozessor bremst (damals 430 Zeichenaufrufe je Bild). Ziel: 40 Bilder/s. Nächster Hebel, falls es nicht reicht: `BundleGroup` für die feste Stadt.

## Ziel seit 24.12. abends: fotorealistisch, AAA (Auftraggeber; Vorbilder: noosa.tongesy.com, Monaco von diegocp01)
Weg: zuerst **ein** Musterstück fertig bringen (Vordergasse/Fronwagplatz und Rheinbrücke), dann ausrollen. Reihenfolge nach sichtbarer Wirkung:
A. Licht: Himmelslicht je Ort (`himmelslicht.js`, erledigt), Rücklicht als fester Anteil (`uRueck`) und Belichtung nach Offenheit des Himmels (`BEL`) erledigt 25.12.; offen: Rücklicht in der Farbe der Fassade gegenüber, Kamerakurve
B. **Erledigt 25.12.** (`fronten.js`, 1683 Fronten auf 12,8 km Hauswand, gebaut nur rund um den Spieler; Läden dort, wo OpenStreetMap einen Laden kennt; Altstadthäuser werfen jetzt Schatten). Erker stehen seit 25.12. nur noch an belegten Häusern (`tools/erker.json`, 84 Adressen; `tools/prep_erker.py`). Die Liste ist unvollständig: Schaffhausen hat 171 Erker, es fehlen vor allem Vorstadt, Unterstadt, Repfergasse, Webergasse (Stadtarchiv, Sammlung Einzelbilder, Seite `online_archivp/daten/sharch3_d5.php`, `level4_ID` Vorstadt 1986). klio.sh.ch bremst Abfragen, nicht weiter abfragen. Schriftzüge nach Art des Ladens (ohne Namen und Marken) und Tische mit Schirmen und Gästen vor 13 Lokalen (`tools/prep_tische.py`, nur `outdoor_seating=yes`) erledigt 25.12. Offen: Tische an Lokalen, deren Platz auf der Kartenfahrbahn liegt (Gassen der Fussgängerzone), Giebelfelder, Rückseiten in Höfen. Ursprünglicher Punkt: Fenster mit Tiefe, Laibung und gerechnetem Innenraum (Prinzip steht in `tunnel.js`), Schaufenster im Erdgeschoss, Dachtraufen mit Dicke, sauber getrennte Hauswände (deckungsgleiche Wände flackern bei 232/-52)
C. Boden: Pflaster mit Relief und gleicher Farbe auf Platz und Gasse **erledigt 25.12.**; offen: Rinnen (an den Fassaden, nicht am Strassenrand der Karte: der läuft quer über Plätze), Bordsteine, Flecken; gesprenkelte Blätterschatten
D. Bäume: weicher Übergang der Stufen, mehr Astwerk nah
E. Dinge am Strassenrand nach Foto (Tische und Schirme erledigt; offen Velos, Tafeln)
Arbeitsweise: feste Kamera, vorher/nachher, frischer Kritiker ohne Vorwissen mit höchstens 5 Mängeln in Zahlen; Blender 5.3 läuft hier ohne Fenster (`import bpy`) zum Backen und Formen.
Auf «Leicht» bleibt Tempo vor Schmuck.

Schaufenster haben seit 25.12. Auslagen (`ware` in `kit.js`, ab «Mittel»). Behoben 25.12.: Der Himmel wurde als festes Bauteil eingefroren und wurde rund 6 km vom Start schwarz; bewegte Teile brauchen `userData.nie = 1`, damit `merke` sie auslässt.

## Kanton Schaffhausen
**Vollständig seit 25.12.:** alle 401 Kacheln des Kantons, dazu Nachbargebiet, zusammen 444 (144 MB). Neu: Klettgau West, Schleitheim, Bargen, Reiat, Thayngen, Ramsen, Rüdlingen/Buchberg. Arbeitsordner /home/claude/kanton (kette.sh). Neu dazu: `tools/prep_wasser.py`, `tools/prep_gleis_neu.py`.
Rüdlingen und Buchberg sind seit 25.12. über Rheinau, Marthalen und Flaach erreichbar (73 Kacheln Zürcher Weinland, Ordner /home/claude/weinland; gedeckte Holzbrücken Rheinau und Alten). Neue Brücken brauchen `tools/prep_brueckenenden.py` (Ausläufe, Geländer) und müssen im Rahmen von `buildBridges([...])` liegen; `tools/bau/netzteile.py` zeigt abgehängte Strassennetze.
Offen: kleine Netzinseln prüfen (`netzteile.py 40` zeigt sechs), Höhenstufen an den Hinweisen von `prep_pruefe.py` (bis 1.7 m bei 2691_1288, ohne Strasse), Strassen und Häuser auf deutschem Boden fehlen dort (swissTLM3D endet kurz nach der Grenze), Tempolimiten und Bauzeiten (GWR) nur im alten Gebiet, Läden und Tische in den Dörfern (OSM-Auszug deckt sie nicht ab), Wahrzeichen je Dorf ausser den Kirchen. 32 Kirchen seit 25.12. nach Fotos gebaut (`tools/kirchen_vorlage.py`, `tools/kirchen_belege.py`, Steckbriefe `docs/recherche/kirchen.md`). 17 weitere ohne Beleg stehen glatt verputzt ohne Fenster, zuerst Klosterkirche Rheinau und Heiligkreuz Neuhausen (Steckbrief vorhanden), Thayngen fehlt ganz (5930/-5798). Ortskerne mit gebauten Fronten seit 25.12.: Neunkirch, Schleitheim, Thayngen, Hallau, Stein, Diessenhofen, Wilchingen, Rheinau (5322 Fronten; `ORT=… tools/prep_fronten_altstadt.py`, `KERNE` in `fronten.js`).

## Reihenfolge des Auftraggebers (25.12.2026)
1. Kirchen nach Fotos (vier in Arbeit, dann alle übrigen aus dem Verzeichnis in `docs/BAUWERKE.md`)
2. Burgen und Festungen mit Aussicht: Munot, Schloss Laufen, Hohenklingen; danach die übrigen Schlösser und Ruinen
3. Türme und sonstige Aussichtspunkte
4. Besondere Wahrzeichen innen begehbar oder besteigbar
5. **Schifffahrt** (Auftrag 25.12.): zuerst Schaffhausen bis Stein am Rhein mit allen Stationen, Untersee später, wenn es gut ankommt; dazu die Boote am **Rheinfall**: Rundfahrt im Becken und Fahrt zum mittleren Felsen mit Treppe zur Aussicht (vor dem Bau Anbieter, Linien und Anleger belegen). Rheinaufwärts nach dem Kurs der URh: Schaffhausen, Büsingen, Diessenhofen/Gailingen, Stein am Rhein (Linie, Anleger, Wegpunkte, Schiffe: `docs/recherche/schiff.md`; vorher die neun falschen Pfeiler der Strassenbrücke Hemishofen auf vier berichtigen); später Untersee bis Mannenbach (Arenenberg). Man steigt an der Schifflände ein, sieht die Ufer mit Hinweisen links und rechts, steigt an den Haltestellen aus, kann Strecken abkürzen (in echt rund zwei Stunden bis Stein). Karte: bis Stein vorhanden; bis Mannenbach fehlen rund 40 Kacheln und das deutsche Ufer (Büsingen, Gailingen, Öhningen, Höri), dafür braucht es offene Daten von Baden-Württemberg. Kein Logo der URh ohne Erlaubnis. Haltestellen nach Saisonfahrplan 2027 (Kurs 525): Schaffhausen 9.10, Büsingen 9.38 (auf Verlangen), Diessenhofen/Gailingen 10.10, Stein am Rhein 11.15, Öhningen 11.32, Mammern 11.39, Wangen 11.45, Hemmenhofen 11.57, Steckborn 12.03, Gaienhofen 12.09, Berlingen 12.18, Mannenbach 12.27, Reichenau 12.38, Ermatingen 12.50, Gottlieben 13.17, Konstanz 13.45, Kreuzlingen 13.55.

## Als Nächstes
1. Mängelliste des Testroboters abarbeiten (`docs/MAENGEL.txt`: 64 km Strasse, 15 von 15 Teilstrecken der Testfahrten erreicht, 57 Mängel). Zuerst, was auf Hauptstrassen liegt: Bahnhofstrasse Feuerthalen, Flurlingen (Rampen bei -650/440). Obertor und die Enden der N4 sind behoben. Am Portal Fäsenstaub Nord hängt der Belag des querenden Wegs (Strasse 204, Kachel 2689_1284) in den Einschnitt. Liste neu erstellen (`abfahren.py`). Rampen an den Brückenenden brachten nichts (60 statt 57). Nächster Versuch: Gelände entlang der Strassen quer einebnen, und kreuzende Strassen auf verschiedenen Höhen im Strassennetz trennen
4. Schatten für beide Lichtstimmungen vorberechnen (`licht.js`): grösster sichtbarer Gewinn
6. Spiegelung der Stadt im Rhein auf «Leicht»: nur, wenn sie ohne zweites Zeichnen der Stadt geht (ab «Mittel» vorhanden)
7. Scharfe Karte beim Hineinzoomen, danach Kartenflug (hoch und zurück zum Auto, kein Landen am Ziel)
9. Radio: Sender mit freier Musik (CC0) oder selbst erzeugt mit ACE-Step 1.5 (Modell und Code MIT; Hugging Face ist hier gesperrt, braucht Freigabe oder einen PC des Auftraggebers), Sender laufen beim Wechsel weiter
10. Prüfung in GitHub Actions (Bildvergleich an 6 festen Punkten läuft: `tools/bau/vergleich.py`)
11. Module nach `src/` (Skript `tools/bau/umzug_src.py`)
12. Steckbriefe nach `docs/BAUWERKE.md` für die sieben Wahrzeichen im Rang A; Muster zuerst: Munot
13. Fensterraster der Altstadt (Arten 4, 5, 13) prüfen: Geometrie sitzt auf dem Raster, darum bisher ausgelassen
14. Wiedererkennung: Stein am Rhein, Diessenhofen, Hallau und Randentürme fertig prüfen (Zwischenstände sind drin)

## Prüfung der 20 Projekte (24.12.)
Eingebaut: weniger Auffrischen je Bild (three.js, `fest.js`, 8,4 -> 6,7 ms), Dauerlauf (Game Studios), Bildvergleich (Playwright), Musik-Vorlauf (Tone.js), Haltungen Reden/Zuhören/Sitzen (Idee Mesh2Motion, Daten Rocketbox), unregelmässige Kronen (EZ-Tree).
Später: Kopf der Passanten dreht zum Auto (three-vrm), weiches Überblenden der Detailstufen (Godot), Zeichenbündel `BundleGroup` (three.js), Reifenkennlinie (Jolt), Passanten frei über Plätze (Recast, Yuka), gemeinsam fahren (Colyseus, braucht Server), itch.io (butler, braucht Konto des Auftraggebers), Wahrzeichen in Blender (Blender MCP, braucht Blender auf seinem Rechner).
Ohne Nutzen für uns: Phaser (2D), Godogen (baut Godot-Projekte neu), FastNoiseLite (Gelände ist echt), three.quarks (unsere Partikel sind schon je ein Aufruf), Rapier (3 MB mehr vor dem Start).

## Prüfung der Inputs vom 24.12., 23 Uhr
Eingebaut: Zeichenbündel (Babylon.js «Snapshot Rendering», `buendel.js`, Fahrt 6,1 -> 4,2 ms), Himmelslicht je Ort (Monaco, `himmelslicht.js`). Vorgemerkt: Schaufenster mit Innenraum, Bäume blenden über, Regler merkt, wenn nicht die Grafik bremst (F1 von floroz), Kontaktschatten (Bevy, PlayCanvas), Licht backen und komprimierte Texturen ASTC (iPhone-Spiel), Bauregeln game-model-detail (Fenstertiefe, Traufen, Pflaster).
Ohne Nutzen: React Three Fiber und drei (Hülle um three.js, wir haben die Funktionen), PixiJS (2D), postprocessing (nur WebGL, wir nutzen WebGPU), cannon-es (seit 2024 still, unser Auto hat eine Haftgrenze), Wechsel zu Babylon.js/PlayCanvas/Bevy/Godot (Neubau).

## Rückmeldung aus der Rundfahrt vom 23.12. (Bachstrasse, ABB, Schweizersbild, Mühlental, Breite, IWC; Edge am grossen Bildschirm)
Vieles sehr gut erkannt, auch bei Tempo 130. Auf dem Foto fällt auf:
- Baumschatten auf Hauswänden: weicher seit 24.12., am Ort des Fotos noch gegenprüfen

## Braucht Entscheid des Auftraggebers
- Hosting vor Werbeeinnahmen klären (GitHub Pages ist nicht für Online-Geschäfte gedacht)

## Gestrichen
- Nitro und dritte Kamera (Entscheid 23.12.)

## Stand 25.12.2026, Nachmittag
- **Fehlende Gebäude:** 2150 Schweizer Häuser ergänzt (frühere Kartenblätter waren zugeschnitten), Prüfung `tools/bau/luecken.py`, Einbau `tools/merge_fehlende.py`. Offen: rund 50 Fälle in den vier Stadtkacheln (2688 bis 2691 / 1282 bis 1285), dort zuerst gegen eigene Modelle prüfen.
- **Deutsche Seite:** 2459 Häuser (`tools/prep_lgl.py`) und 135 km Strassen (`tools/merge_dlm.py`) vom LGL. Offen: Anschluss an der Holzbrücke Diessenhofen abfahren, Tempolimiten, Gehwege.
- **Rheinfall** aus Laserpunkten und Luftbild neu (`tools/prep_rheinfall.py`, `fall.js`), Vorlage zehn Fotos des Auftraggebers (`/home/claude/platz/ref/rheinfall`). Offen: ganze Treppe vom Steg zum Gipfel (Verlauf unbelegt), Büsche am Fels.
- **Lichtstrahlen** (`strahlen.js`, ab Mittel) und **Radspuren** (`world.js` SPUR).
- **Schaffhauserland Tourismus** hat zugesagt, Bilder zusammenzustellen; Veranstaltungen kommen dort von Guidle. Antwort mit Bilderliste vom Auftraggeber am 25.12. abgeschickt (Nachbau-Vorlagen, 5 bis 8 Bilder für die Webseite, Link auf den Kalender oder Guidle-Schnittstelle). Einbindung erst nach Zusage.
- **Bauagenten** in `/home/claude/platz`: stein (Altstadt), burgen (Munot, Laufen, Hohenklingen), schiffe (MS Rhy City bis Stein).
- **Danach:** Klettgau-Fahrt (Neunkirch Obertor, Hallau Gemeindehaus, Bahnhof Wilchingen, Bergtrotte), Thayngen (Adler, Hirzen, Knorr, Kesslerloch), Schleitheim, siehe `docs/recherche/gemeinden.md`; Rheinau und Heiligkreuz; Türme und Aussichtspunkte.

## Aus den Inputs vom 25.12. abends (Reihenfolge)
1. Goldene Stunde in Vordergasse und Fronwagplatz: Sonne in Gassenrichtung, glänzendes Pflaster, Leute bis in die Ferne.
2. Alterung: Schmutz an Sockeln, Rinnen, Schachtdeckel in den Altstädten.
3. Trottinett- und Velofahrende im Verkehr.
4. Roboterfahrer über alle Kreuzungen und Brücken mit Zählung der Hänger.
