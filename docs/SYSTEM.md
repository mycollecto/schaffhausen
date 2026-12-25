# Rhy City: Aufbau, Budgets, Arbeitsweise

## Prinzipien (jede Änderung wird daran gemessen)
1. Vorbild GTA 6 · 2. State of the art · 3. Wow-Effekt · 4. Spielbarkeit: schneller Start, flüssig, wenig Anzeige · 5. Wiedererkennung.
Bei Widerspruch gilt: **Spielbarkeit vor Wiedererkennung vor Schmuck.** Nur was es wirklich gibt, nur lizenzfrei oder mit Quelle.

## Schichten
| Schicht | Inhalt | Wann |
|---|---|---|
| 0 Auftritt | Startbild, Titel, Knopf (`index.html`, `titel/start_*.webp`) | sofort |
| 1 Start | `spiel.js` + `start.pak`: 2 Kacheln, Schifflände, Munot, Brücke | vor «Losfahren» |
| 2 Umgebung | Ring aus 4 Kacheln, dann `SPAET` in `world.js`, Nächstes zuerst | im Hintergrund |
| 3 Region | übrige Strassen, Bahn, Fernsicht (`*_b`), Orte ab 3,5–4,5 km | im Hintergrund / beim Hinfahren |

Neues Gebiet oder neuer Ort = Daten je Kachel (`g_`, `b_`, `o_`), Strassen in `roads_b.json`, Bauwerk als Generator `function* baueX()` mit `yield` zwischen den Blöcken und **eine Zeile in `SPAET`**. Der Start bleibt davon unberührt.

## Budgets, geprüft mit `tools/bau/tor.py`
| Mass | Grenze |
|---|---|
| Startpaket + Programm (gepackt) + Startbild | 6,5 MB |
| Dateien vor dem Start | 12 |
| Shadercode der leichten Stufe / Pipelines | 1,1 MB / 80 |
| Zeichendurchgänge je Bild (leicht) | 5 |
| Zeichenaufrufe je Bild (leicht, Mittel) | 320 (24.12.: auf dem Testhandy bremst der Prozessor, darum ist das die wichtigste Zahl) |
| Dreiecke je Bild (leicht, Mittel) | 1,5 Mio. |
| Fehler in der Konsole | 0 |

Vorgaben von Spieleplattformen: Poki empfiehlt höchstens 8 MB und unter 10 s bis zum Spiel.

## Gerätestufen (`geraet.js`)
Beim Start festgelegt, während der Fahrt nie gewechselt. Unterwegs ändert sich nur die Zeichenauflösung. Neues Material braucht immer einen Zweig für `LEICHT`: ein Farbbild, keine Normalkarte, keine Schleifen. Farbvarianten nie als eigenes Material, sondern als Attribut je Instanz.

## Rollen
Die Leitung (Hauptsitzung) vergibt Aufträge, prüft und veröffentlicht als Einzige. Jeder Fachagent arbeitet in einer eigenen Arbeitskopie (`git worktree`) nur in seinen Dateien.
| Rolle | Dateien | Liefert |
|---|---|---|
| Karten & Gelände | `tools/teile.py`, `tools/prep_*`, `data/` | kleinere, richtige Kacheln |
| Strassen & Verkehr | `wagen.js`, `parkplatz.js`, `nav.js`, Verkehrsteil `main.js` | fahrbares Netz, lebendiger Verkehr |
| Bauten & Dinge | je Bauwerk eine Datei, `dinge.js` | wiedererkennbare Orte aus Vorlagen |
| Bild & Auftritt | `index.html`, `titel/`, `himmel.js` | Startbild, Licht, Look |
| Testfahrer | nur `tools/bau/` | Mängelliste mit Koordinaten und Bild |
| Prüfer | liest nur | Fehlerliste vor jeder Veröffentlichung |

## Arbeitsplatz eines Fachagenten
- `bash tools/bau/platz.sh <name> <port>` legt eine eigene Arbeitskopie `/home/claude/platz/<name>` auf eigenem Zweig an. Dort immer `export PORT=<port>`.
- `bash tools/bau/bauen.sh js` nach Änderungen am Programm, ohne `js` nach Änderungen an Daten des Startpakets. Der Browser lädt nur `spiel.js` und `start.pak`, nie die Quelldateien.
- `bash tools/bau/bild.sh '<JSON>' <Stufe>` macht Bilder (Hilfe in der Datei), `python3 tools/bau/tor.py` misst.
- Es gibt zwei Rechenkerne und keine Grafikkarte: Browsertests laufen über die Sperre `/tmp/browser.lock` nacheinander. Eigene Skripte mit `flock /tmp/browser.lock` starten.
- **Nie einchecken:** `spiel.js`, `spiel.js.LEGAL.txt`, `start.pak` und die Versionsnummern in `index.html`. Die baut nur die Leitung. Nie pushen, nie andere Zweige anfassen.
- `main.js` hat sehr lange Zeilen. Pro Runde ändert sie nur eine Rolle.

Für Bauwerke gilt zusätzlich `docs/BAUWERKE.md`.

## Weg ins Produkt
1. Auftrag mit messbarem Ziel · 2. Arbeit in eigener Kopie · 3. `tools/bau/tor.py` grün · 4. Leitung sieht Bilder an und prüft gegen die fünf Prinzipien · 5. zusammenführen, bündeln (`tools/bau/bauen.sh`), `testfahrt.py`, veröffentlichen.

- `fest.js`: Objekte ohne eigene Bewegung werden nach 4 Bildern nicht mehr einzeln aufgefrischt (`?voll` schaltet es ab). Zeitabhängige Uniforms gehören deshalb in `renderGroup`; nach Lichtwechsel `allesNeu()`.
- `rast.js`: sitzende und redende Leute, Haltungen aus `tools/menschen/haltungen.py`.
- `obertor.js`: Platte aus Höhengitter (`PLATTEN` in `world.js`, zählt in `deckAt`). Brücken mit `pl:1` liegen im Netz, werden aber nicht gezeichnet. Ausgangsdaten unverändert in `work/obertor`.
- `tunnel.js`: Portale aus `world.port`; Innenraum gerechnet im Material, Durchfahrt per Ausblenden.
- `buendel.js`: zeichnet feste Teile der Hauptkamera als aufgezeichnete Bündel je 500-m-Feld (`?ohneb` aus). Neues, das sich bewegt, darf kein `userData.fest` tragen.
- `himmelslicht.js`: Karte 4 m, wie viel Himmel ein Ort sieht (`?ohnehl` aus); wirkt über `setupAmbientOcclusion` auf alle beleuchteten Materialien, Ausnahme `userData.ohneHL`.

**Altstadtfronten (`fronten.js`, 25.12.):** `python3 tools/prep_fronten_altstadt.py <osm/export.json>` rechnet aus den Hauskacheln je Strassenwand eine Front (`data/fronten.json`, eigene Modelle in `tools/fronten_aus.json` ausnehmen, `DBG`/`DBG2` als Umgebungsvariable zeigen, warum eine Wand fehlt). Felder zu 40 m, Radius 45/75/105 m je Stufe, höchstens 2,5 ms je Bild; `__v3.fstand` zeigt den Stand. Weiter weg bleibt das gemalte Raster mit denselben Farben.

- `kirchen.js` baut Kirchen näher als 900 m aus `data/kirchen.json` (`tools/prep_kirchen.py messen|schreiben`, ändert auch `b_`-Kacheln; vor einem zweiten Lauf die Kacheln aus git zurückholen). Was sich mit der Kamera bewegt, bekommt `userData.nie = 1`.

**Belegpflicht:** Nicht generische Bauwerke nur nach echten Fotos und Beschreibungen, nie nach üblicher Bauart; Unbelegtes bleibt weg (Wortlaut in `AGENTS.md`, Stand je Bauwerk in `docs/BAUWERKE.md`).
- **Ordner `burg/`:** Bauwerke und Innenräume als eigene Dateien, im Browser nachgeladen (`burg.js`, `burgteile.js`), nicht in `spiel.js`; Bausteine kommen als Argument, kein `import` von three. `burg/` muss mit veröffentlicht werden. Zu Fuss im Munot führt `schritt()` aus `burg/munot_innen.js` über Zonen mit eigener Höhe.
