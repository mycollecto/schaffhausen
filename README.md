# Schaffhausen Free Roam

Browserbasiertes, gewaltfreies Open-World-Fahr- und Laufspiel in einer 3D-Nachbildung von Schaffhausen, Neuhausen am Rheinfall (inkl. Rheinfall und Schloss Laufen), Feuerthalen und Flurlingen. Gebaut mit three.js aus offenen Geodaten.

**Spielen:** https://mycollecto.github.io/schaffhausen/ (immer die aktuelle Version)

**Alte Versionen:** Es gibt nur die aktuelle Version im Hauptverzeichnis (Entscheid 24.12.2026). `v1/`, `v2/`, `v3/` sind gelöscht, alte Adressen leiten über `404.html` weiter. In der Git-Geschichte bleiben die letzten 3 Stände, siehe `tools/bau/aufraeumen.sh`. `bilder/` ist die Bildersuche.


## Regeln für jede Änderung
1. Vorbild GTA 6, aber gewaltfrei und in Schaffhausen. 2. Technik auf dem neusten Stand. 3. Wow-Effekt. 4. Spielbarkeit: schneller Start, flüssig, wenig Anzeige. 5. Hoher Wiedererkennungswert: Wer Schaffhausen kennt, muss den Ort auf den ersten Blick erkennen.

## Aufbau und Veröffentlichung

Der Aufbau des Projekts (Schichten, Budgets, Rollen) steht in `docs/SYSTEM.md`. Der Browser lädt nur `spiel.js` und `start.pak`; beide entstehen aus den Quelldateien. Nach jeder Änderung und vor jedem Commit:

1. `bash tools/bau/bauen.sh`
2. `python3 tools/bau/tor.py`: muss «TOR OFFEN» melden

Nur, was es wirklich gibt, und nur lizenzfreie oder richtig ausgewiesene Quellen. Keine Live-Daten, kein Regen, keine Nacht.

## Steuerung
- WASD / Pfeiltasten: fahren, laufen · Leertaste: Handbremse/Drift
- E: ein-/aussteigen · C: Sicht (hinter dem Auto, Motorhaube) · R: zurück auf die Strasse · T: Tempomat · N: nächster Sender
- Touch: Joystick links, Kamera rechts wischen, Knöpfe rechts

## Datenquellen
- Bauzeit der Wohnhäuser: GWR (© BFS) über geo.admin.ch, `tools/prep_gwr.py` erzeugt `epoche.js`; `world.js` leitet daraus Fensterform, Läden und Rahmen ab
- Gelände (swissALTI3D), Luftbild (SWISSIMAGE 10 cm), Gebäude (swissBUILDINGS3D 3.0), Strassen, Gewässer, Namen (swissTLM3D), Gemeindegrenze (swissBOUNDARIES3D): © swisstopo, Open Government Data (freie Nutzung, Quellenangabe Pflicht)
- Alpenpanorama: Höhenmodell DHM25/200 m, © swisstopo, gerechnet mit `tools/alpen/pano.c` vom Säckelamtshüsli aus (Höhe über dem Horizont 1,9-fach überhöht); Rundblicke der vier Randentürme mit `tools/alpen/rundum.c` (Felder und Wald in der Ferne sind angedeutet, die Geländeform ist echt)
- Bäume: Vegetationshöhenmodell LFI (LiDAR) © BAFU/WSL

Fassaden sind regelbasiert nachgebildet. Das Radio „Rhy Wave 82.0 FM“ ist fiktiv, die Musik wird live im Browser erzeugt.


## Aktuelle Version – Schifflände bis Rheinfall (neue Grafik)

Das Hauptverzeichnis enthält die Strecke in der neuen Grafik (three.js WebGPU, mit WebGL als Ersatz). Gelände, Häuser und Strassen: © swisstopo. Vegetation: © BAFU/WSL LFI. Himmel, Materialien, Felsen, Laterne und Bank: Poly Haven (CC0). Autos und Fussgänger: Slop New York von Mr.doob (MIT). Munot, Turm der Stadtkirche St. Johann und Rheinfall sind selbst modelliert; Fotos dienten nur als Vorlage und sind nicht enthalten.

Bahn und Brücken (`gemeinsam/bahn.js`): Gleislage swissTLM3D, Höhen swissALTI3D und swissSURFACE3D (© swisstopo). Adresssuche: offener Suchdienst von geo.admin.ch; der Suchtext geht direkt an swisstopo, Zuhause und Kennzeichen bleiben im Browser. Blitzer und Tempolimiten: © OpenStreetMap-Mitwirkende (ODbL), aufbereitet mit `tools/prep_verkehr.py` nach `data/blitzer.json` und `data/limiten.json`. Semistationäre Anlagen: Radarkarte der Schaffhauser Polizei, mit `tools/prep_mobil.py` nach `data/mobil.json`. Bussen: Ordnungsbussenverordnung SR 314.11, Anhang 1, Ziffer 303.

## Passanten, Wetter, Ton
- `schau.js`: Knopf «Ansehen» mit kurzer Kamerafahrt (Kloster Allerheiligen, Säckelamtshüsli)
- Direktlinks: `?ziel=munot`, `?ziel=kloster-allerheiligen` usw. (Namen aus `ziele.js`)
- `zonen.js`, `data/zonen.json`: Fahrverbote der Altstadt aus swissTLM3D (`tools/prep_zonen.py`), das Schild erscheint beim Tacho, die Zielführung meidet sie wenn möglich
- `quellen.html`: alle Quellen und Lizenzen, im Spiel vom Startbild aus verlinkt
- `altstadt.js`: Schwabentor, Obertorturm, Fronwagturm, Haus zum Ritter (Bemalung: eigener Entwurf), Landsknechtbrunnen
- `wahrzeichen.js`: Alpenpanorama, Aussichtsplatz Säckelamtshüsli, Sternwarte
- `menschen.js`, `menschen/`: zwölf Figuren aus [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox) (MIT, `menschen/LICENSE-Rocketbox.md`), umgewandelt mit `tools/menschen` (zwei Detailstufen, Bewegung als Textur).
- `ton.js`: fünf Radiosender und alle Geräusche werden im Browser erzeugt, es sind keine Aufnahmen und keine fremde Musik enthalten.

## Rheinaufwärts bis Stein am Rhein
- 65 neue Kacheln (2693–2707 / 1279–1284), Rhein und Untersee mit `tools/prep_rhein.py`, Bahngleise mit `tools/prep_gleis_ost.py`.
- `diessenhofen.js`: gedeckte Holzbrücke von 1816 zum Durchfahren. Spannweiten, lichte Breite und Bauweise nach dem Inventar historischer Verkehrswege (TG 413.2.1), der Denkmaldatenbank Thurgau und Wikipedia.
- Gailingen: Strassen und Häuser rund um den Brückenkopf von Hand aus dem Luftbild abgezeichnet (fehlen im Schweizer Datensatz), Haushöhen geschätzt.
- `stein.js`: Hemishofer Eisenbahnbrücke, Licht an Burg und Toren. `fassaden.js`: Hausfronten in Unterstadt, Oberstadt und am Rathausplatz (`data/stein.json`, `tools/prep_fronten_stein.py`). Die Malereien sind eigene Entwürfe; welche Front welchen Hausnamen trägt, ist ungefähr zugeordnet.
- Burg Hohenklingen: Turmblick mit eigenem Rundpanorama (`tex/rund_klingen.webp`, `rundum 706631 280544 611.3 … 700`).

## Tempo und Bildruhe
- Bewegungsunschärfe ab etwa 35 km/h (`schlieren` in `unschaerfe.js`), ab «Mittel», nur WebGPU.
- `tools/himmel`: eigene Volumenwolken, vorberechnet zu `tex/sky.webp` (Goldene Stunde) und `tex/tag.webp`; `_k` fürs Handy.
- `baum.js`: ausgearbeitete Bäume in Kameranähe, tauschen mit den leichten Formen aus `world.js` den Platz. Blattzweige: `tools/prep_zweig.py`.
- `tank.js`: Tankstellen, Dachgrundriss swissTLM3D, Höhe swissSURFACE3D, Lage OpenStreetMap. Ohne Marken. Drei ohne erfasstes Dach und Mühlenstrasse fehlen.
- `dinge.js`: Bänke, Abfalleimer, Briefkästen, Haltestellen, Infotafeln, Wegweiser aus OpenStreetMap, alle umfahrbar.
- `sicht.js`: zeichnet nur, was von der Kamera aus zu sehen sein kann. Aus Gelände (4 m) und Dächern (2 m) entsteht rund um die Kamera ein Horizont in 512 Richtungen; was darunter liegt, fällt weg. Ferne Bäume bekommen einfachere Formen. Die Spiegelung im Rhein wird nur gerechnet, wenn ein nahes Stück Wasser im Bild ist. Prüfen: `window.__alles = 1` schaltet das Weglassen aus.
- Unter WebGPU ersetzt zeitliche Hochskalierung (TAAU aus three.js) das MSAA; unter WebGL (`?gl`) bleibt alles beim Alten. `?msaa` schaltet zum Vergleich zurück.

## Nachladen der Kacheln
Die Startstrecke (Schifflände bis Rheinfall) liegt beim Start bereit. Alle übrigen Kacheln aus `data/` (171 km²) lädt `nachladen` in `world.js` rund um das Auto und räumt sie ab 2,7 km wieder weg; weiter weg zeigt `data/fern.bin` (`tools/prep_fern.py`) grobes Gelände. Zielführung, Verkehr und Passanten laufen auf dem ganzen Strassennetz aus `data/roads.json`.

## Bildersuche
`bilder/` fragt Wikimedia Commons direkt aus dem Browser ab und filtert nach Lizenz (gemeinfrei/CC0, CC BY, auf Wunsch CC BY-SA).

## Randen

`randen.js` enthält die vier Randentürme (Beringen, Siblingen, Schleitheim, Hagen), ihre Rundblicke und die freiwillige Vier-Türme-Tour. Neue Gebiete kommen mit `tools/merge_gebiet.py` und `tools/merge_bruecken.py` in `data/`, danach `tools/prep_fern.py`.

## Hallau

`hallau.js` enthält die Bergkirche St. Moritz und die Rebzeilen (`data/reben.json` aus `tools/prep_reben.py`), der Innenraum steht in `innen.js`. Vorlage waren unter anderem zwei Innenaufnahmen von Andreas Praefcke auf Wikimedia Commons (CC BY 3.0), nur als Sehhilfe, nicht eingebunden.


## Startort, Tageszeit, Gras

- Start: immer auf der Rheinbrücke mit Blick auf Munot und Altstadt (`BRUECKE` in `main.js`). Kennzeichen (Vorgabe SH 67) und Grafikstufe stehen im Menü.
- Tageszeit (`himmel.js`): Goldene Stunde oder Tag, ein Knopf wechselt. Kein Regen, keine Nacht, keine Live-Daten.
- Gras (`gras.js`): Büschel rund um die Kamera, nur wo das SWISSIMAGE-Luftbild grün ist, nie auf Strassen, in Altstadtgassen, an Hauswänden oder im Wasser. Aus auf Stufe Niedrig.
- Startumfang: nur die Agglomeration; alles Weitere holt die Hintergrundliste `SPAET` in `world.js` nach.
- Ladebild (`titel/`): Ebenen aus dem eigenen 3D-Bild im Plakatstil, erzeugt mit `tools/titel` (run.py nimmt Farbe, Nacht und Weltkoordinaten auf, plakat.py macht die Ebenen, ein.py setzt sie in index.html ein).
- Sportwagen (`mdl/sport.bgz`): eigener Entwurf, mit Blender per Skript gebaut (`tools/auto`: sport.py formt, bild.py zeigt, fertig.py backt die Eckenschatten ein und gibt das GLB aus).
- Fussgänger: `dichte()` in `main.js`. Altstadt voll, Sehenswürdigkeiten belebt, Quartiere locker, ausserorts niemand.
