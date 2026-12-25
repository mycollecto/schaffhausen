# Regeln für jeden Agenten in diesem Projekt

Zuerst lesen: `docs/SYSTEM.md` (Aufbau, Budgets), `docs/PLAN.md` (offene Punkte). Massstab: 1 Einheit = 1 m, Ursprung E 2'689'500 / N 1'283'500 (LV95), Höhe minus 380 m, x nach Osten, z nach Süden.

**Ablauf je Auftrag:** Code lesen und Plan nennen → nur diesen Plan ausführen → bauen (`bash tools/bau/bauen.sh`) → prüfen → ein zusammenhängender Stand.

**Muss danach noch gehen (Bewahrungsliste):** Start auf der Rheinbrücke mit Munotblick unter 10 s · Steuerung mit Finger, Tastatur, Gamepad · Tempomat · Minikarte antippen und ziehen · Zielwahl und Führung · Menü mit Kennzeichen · Tag und Goldene Stunde · zu Fuss · Schiffe nur bis zum Güterhof · Geländer, Laternen, Bäume fest.

**Belegpflicht (Auftraggeber, 25.12.2026):** Jedes Gebäude und Objekt, das nicht generisch ist (Wahrzeichen, Kirchen, Türme, Brücken, Brunnen, Denkmäler, besondere Häuser), wird nach echten, frei zugänglichen Vorlagen gebaut: **zuerst** mehrere Fotos und Beschreibungen suchen und ansehen, **dann** bauen, danach Bild neben Foto halten. Nichts «nach üblicher Bauart» setzen: Was nicht belegt ist (Uhr, Farbe, Fensterform, Portal), bleibt weg und steht als offen in `docs/BAUWERKE.md`. Fotos dienen nur als Vorlage und werden nicht eingebaut. Generisch sind gewöhnliche Fassaden, Bäume, Autos, Strassenmöbel. **Abstufung (Auftraggeber, 25.12.):** Gewöhnliche Dorfkirchen und Kapellen ohne Vorlage dürfen schlicht bleiben; bekannte Kirchen und Kulturerbe müssen den vollen Standard erfüllen.

**Quellenprüfung, eigenständig und ohne Nachfrage (Auftraggeber, 25.12.):** Vor jedem Punkt, Wahrzeichen und Aussichtspunkt diese Liste abarbeiten und im Steckbrief unter `docs/recherche/` je Quelle festhalten: gelesen, nichts gefunden oder nicht erreichbar.
1. Eigene Fotos des Auftraggebers (`/home/claude/platz/ref`), sie gehen vor.
2. Amtliche Daten: swissSURFACE3D-Laserpunkte, swissALTI3D, SWISSIMAGE 10 cm, swissBUILDINGS3D, swissTLM3D, für die deutsche Seite LGL.
3. Kulturgüterinventar des Bundes (KGS) mit Amtsfotos und Kurztexten, Bundesinventare (ISOS, BLN).
4. Wikipedia-Artikel und Wikimedia Commons (Kategorie des Objekts, mehrere Blickrichtungen).
   Dazu **immer** Pixabay, Unsplash und Pexels nach dem Ort und dem Objekt durchsuchen (Auftraggeber, 25.12.). Unsplash+ ist kostenpflichtig und zählt nicht. Urheber, Lizenz und Link in `docs/recherche/bilder.md`.
5. Eigene Website des Objekts, dann Gemeinde, Kanton, Schaffhauserland Tourismus, Naturpark.
6. Weitere öffentliche Quellen (Baublatt, Denkmalpflege, Vereine), widersprüchliche Angaben notieren.
Mindestens zwei unabhängige Quellen und zwei Blickrichtungen, sonst gilt das Teil als offen. Gesperrte oder überlastete Seiten nicht umgehen, sondern später erneut versuchen.

**Wiederholen (Auftraggeber: «AAA plus fotorealistisch ist der Schlüssel»):** Jeder wichtige Ort durchläuft mehrere Runden Bild gegen Foto, je Runde die drei grössten Abweichungen beheben, bis nichts Auffälliges bleibt. Oberflächen lieber rechnen als malen (Beispiel: Radspuren aus simuliertem Verkehr, `world.js` SPUR).

**Fremder Blick (aus dem Prompt-Paket des Auftraggebers, 25.12.):** «Fertig» heisst erster Entwurf. Vor grösseren Veröffentlichungen beurteilt ein Agent, der nicht mitgebaut hat, die Bilder neben den Fotos wie ein pingeliger Grafiker und nennt die drei schlechtesten Stellen. Diese beheben, dann noch einmal neu beurteilen lassen, höchstens zwei Runden je Ort. Hilft Flicken zweimal nicht, das Teil neu bauen statt weiter flicken.

**Spielen wie ein Mensch:** Neues nicht nur ansehen, sondern mit echten Tasten und Knöpfen durchspielen und dabei versuchen, es kaputtzumachen (Wand, Wasser, Knopf doppelt, während der Fahrt umschalten).

**Prüfungen, alle grün und jede Zeile gelesen, sonst nicht veröffentlichen:**
1. `python3 tools/bau/tor.py` Budgets und Konsolenfehler
2. `python3 tools/bau/gefuehl.py` Fahren, Karte, Zusammenstösse
3. `python3 tools/bau/standort.py` nichts steht auf der Fahrbahn (nach Änderungen an Karte, Brücken, Dingen)
4. `bash tools/bau/bild.sh` Bild der geänderten Stelle ansehen, auf «Leicht» und «Mittel»
5. `python3 tools/bau/vergleich.py` sechs feste Bilder gegen `tools/bau/soll` (gewollte Änderung: Bilder ansehen, dann `vergleich.py neu`)
6. `python3 tools/bau/dauerlauf.py` Speicher über vier Runden (nach Änderungen am Laden)
7. `python3 tools/bau/tunnel.py` Durchfahrt aller Tunnel (nach Änderungen an Auto, Kacheln, Brücken)

8. `python3 tools/bau/roller.py` E-Trottinett (nach Änderungen an Fahren, Kamera, Zusammenstössen)

Browsertests nacheinander mit `flock /tmp/browser.lock`. Nie einer Zusammenfassung glauben, nur Bild und Messung. Keine erfundenen Orte, nur freie Inhalte mit Quelle (`quellen.html`).


**Versionsangaben (Auftraggeber, 25.12.):** Jede Veröffentlichung bekommt eine Versionsnummer (JJ.MM.laufende Nummer) und einen Eintrag zuoberst in `neu.html`, dazu die Nummer im Startbild (`index.html`). Nur beschreiben, was in dieser Version geprüft und wirklich drin ist.

**Agenten ohne Leerlauf (Lehre aus Baku, 25.12.):** Höchstens zwei Bauagenten gleichzeitig, denn alle teilen sich einen Prüfplatz. Kleine Aufträge mit eigenen Dateien. Bilder sammeln und in einem Lauf machen. Nicht auf die Browsersperre warten: Lauf im Hintergrund starten, an einem anderen Teil weiterarbeiten.
