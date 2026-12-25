# Gameplay: Fahrgefühl, Kamera, Einstieg, Steuerung

Stand 23.12.2026. Belegt = Quelle mit URL. [E] = eigene Einschätzung. [R] = an unseren Formeln nachgerechnet (ebene Fahrbahn, ohne Browser, `/tmp/sim`). Nicht auf einem echten Gerät gefahren.

## 1. So muss es sein
| # | Regel | Grundlage |
|---|---|---|
| 1 | Losfahren ohne Umweg, Erklärung während der Fahrt und mit Bildern statt Sätzen | CrazyGames https://docs.crazygames.com/requirements/quality/ · Poki https://poki.com/blog/building-web-browser-games-2026 |
| 2 | Spielbereit in unter 10 s; Massstab Slow Roads: im Mittel 3,2 s, über 97 % unter 10 s | https://web.dev/case-studies/slow-roads |
| 3 | Lenkung nutzt den ganzen Weg: Vollausschlag wird bei jedem Tempo erst ab 80 % Stick erreicht; 0,2 s Tastendruck bei 100 km/h versetzt höchstens 3 m (knapp eine Spur) | [E], Zahlen [R] |
| 4 | Drift über mehrere Wege (Gas, Bremse, Handbremse), den Winkel hält das Gas. Normales Bremsen in der Kurve bleibt möglich | Wege und Gas: EA https://ea.com/games/need-for-speed/need-for-speed-heat/news/under-the-hood-the-handling-model · letzter Satz [E] |
| 5 | Kein Durchfahren von Wänden, bei 20, 30 und 60 Bildern/s gleiches Verhalten | [E], Test [R] |
| 6 | Jeder Zusammenstoss antwortet in unter 0,1 s mit Ton, dazu kleiner Ruck oder Vibration | [E] |
| 7 | Kamera: Absicht des Spielers geht vor Automatik; Hindernisse dürfen sie nicht gegen ihn schieben | Zusammenfassung des GDC-Vortrags von J. Nesky https://matellion.blogspot.com/2016/08/50-common-game-camera-mistakes-and-how.html |
| 8 | Wackeln und Bewegungsunschärfe vermeiden oder abschaltbar; automatisches Nachführen abschaltbar; Aussen- und Innensicht wählbar | Xbox XAG 117 https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117 |
| 9 | Alles allein mit Tastatur bedienbar; kein Zwang zu zwei gleichzeitigen Eingaben oder langem Halten; Dauergas als Umschalter; Berührungsflächen am Handy ab 15 mm | Xbox XAG 107 https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107 |
| 10 | Tasten nach Lage, nicht nach Buchstabe; keine Browser-Tasten belegen (Esc beendet Vollbild) | CrazyGames, wie oben |
| 11 | Fahren ohne Ziel trägt, wenn Mitfahren, Sichtwahl und wechselnde Landschaft da sind | Slow Roads (ausdrücklich ohne Aufgaben) https://store.steampowered.com/app/4551650 |
| 12 | Entdecken belohnen: echte Wahrzeichen und Orte. Fehler bleiben folgenlos | Forza Horizon 6 https://news.xbox.com/en-us/2026/01/22/forza-horizon-6-developer-direct-breakdown-interview/ |

## 2. Abgleich
| # | Heute bei uns | Stand |
|---|---|---|
| 1 | Ein Knopf, 1,5 s Kameraflug (`begin`, `title` in `main.js`). Danach nur ein Satz für 5,5 s (`hint`), auch wenn niemand gefahren ist. Während des Flugs ist die Eingabe gesperrt; Antippen kürzt ab, Tasten nicht | teilweise |
| 2 | Start 6 MB, echte Geräte offen (`docs/REFERENZEN.md`) | ungeprüft |
| 3 | `drive`: Die Querkraft-Grenze (12,5 m/s²) kappt die Lenkung, der Radwinkel weiss davon nichts. Voll gelenkt ist bei 50 km/h ab 50 % Stick, bei 80 ab 25 %, bei 100 ab 18 %. Taste 0,2 s bei 100 km/h: 14 Grad und 5,4 m Versatz [R] | **fehlt** |
| 4 | `driften`: Lenken über 45 % plus Bremsen ab 31 km/h löst **immer** Drift aus. Gebremst um eine Altstadtecke fahren geht so nicht. Kein Drift über Gas | teilweise |
| 5 | Ein Rechenschritt je Bild, bis 0,05 s (`loop`). Frontal mit Vollgas auf eine Wand [R]: 60 Bilder/s 0 % durch, 30 Bilder/s 12 % bei 120 km/h, 20 Bilder/s 17 % bei 50 und 37 % bei 100 km/h | **fehlt** |
| 6 | Nur umgefahrene Dinge knallen (`dinge.js` → `TON.knall`). Hauswand, Verkehr und parkierte Autos sind stumm (`push`, `alleAutos`, `PARK.stoss`). Keine Vibration, keine Hupe. Passanten werden lautlos zur Seite geschoben (`walk`, `netzVerkehr`) | **fehlt** |
| 7 | `chase` weicht Wänden aus und läuft dem Kurs nach. Rückdrehen beginnt beim Loslassen sofort; am Gamepad arbeitet es gegen den gehaltenen rechten Stick (`padTick`) | teilweise |
| 8 | Zwei Sichten (Taste C). Unschärfe ab 32 km/h auf Schön und Film, Wackeln ab 72 km/h, Schräglage bis 3,4 Grad: nichts abschaltbar. `prefers-reduced-motion` wirkt nur auf das Startbild (`index.html`) | **fehlt** |
| 9 | Touch: ein Daumen für Gas und Lenkung, kein Dauergas, keine Handbremse. Knöpfe 46 px hoch, rund 7 mm. Gamepad: kein Aussteigen, zu Fuss kein Umschauen, kein Menü | teilweise |
| 10 | `e.code`, also nach Lage: gut. Fehler: Leertaste löst zusätzlich den zuletzt angeklickten Knopf aus (kein `preventDefault`, kein `blur` der Knöpfe), z. B. Tageszeit oder Mitfahren. Beim Fensterwechsel bleibt eine gedrückte Taste hängen, das Auto fährt weiter | **fehlt** |
| 11 | Mitfahren, Motorhaube, Radio vorhanden | erfüllt |
| 12 | Ortsname 3 s unten, Aussichten, Kirchen, Fernrohr, Dinge zum Umfahren, Zurücksetzen (R, Menü, nach 1,5 s Festsitzen): gut. «Ansehen» ist leer (`SCHAU`, `WO` in `schau.js`) | teilweise |

README veraltet: nennt Shift = Nitro, F = Aussteigen, R/N = Radio und drei Kameras. Im Code: E = Aussteigen, R = Zurücksetzen, N = Sender, zwei Sichten, kein Nitro.

## 3. Massnahmen, nach Wirkung durch Aufwand
| # | Was genau | Datei | Prüfen | Aufw. | Prinzip |
|---|---|---|---|---|---|
| 1 | **Lenkung nach Tempo:** `max_` für Spieler auf `Math.min(.62/(1+v*.055), 1.1*Math.atan(34.4/Math.max(16,v*v)))`; der Autopilot behält den alten Wert. Kurvenradius bleibt gleich | `main.js` `drive` | Versatz im Test aus Regel 3: 5,4 → 2,4 m [R]; danach Probefahrt | S | 4 |
| 2 | **Feste Teilschritte:** `drive` in Stücken von höchstens 1/60 s und 0,45 m | `main.js` `step1` | Wandtest: 0 % bei 20/30/60 Bildern/s [R]; Rechenzeit auf dem Handy messen | S | 4 |
| 3 | **Tastenfehler:** Leertaste und Pfeile `preventDefault` (ausser in Eingabefeldern), Spielknöpfe nach Klick `blur()`, bei `window.blur` und `visibilitychange` alle Tasten und Finger lösen | `main.js` controls | Menü → Tageszeit klicken, Leertaste: nichts ändert sich. Alt+Tab mit W: Auto rollt aus | S | 4 |
| 4 | **Aufprall spürbar:** `TON.knall` nach Aufprallstärke bei Wand, Verkehr, Parkierten (Sperre 0,3 s), kurzer Ruck, Vibration am Gamepad und Handy, wo vorhanden | `main.js`, `parkplatz.js`, `ton.js` | Mit 20 und 80 km/h anfahren: leise/laut; Entlangschleifen knattert nicht | S | 1, 3 |
| 5 | **Einstieg ohne Satz:** Touch zeigt den Steuerknüppel als Geist mit Bewegung hoch, Tastatur vier Tasten als Bild. Verschwindet beim ersten Gas, kommt nach 8 s Stillstand einmal wieder. Eingabe schon im Kameraflug annehmen | `index.html`, `main.js` `begin`, `hint` | Fünf Personen ohne Erklärung: alle fahren in 5 s | S | 4 |
| 6 | **«Ruhiges Bild»**, ein Menüpunkt: Unschärfe, Wackeln, Schräglage und Zoom nach Tempo aus. Vorgabe folgt `prefers-reduced-motion` | `main.js` `chase`, `haubenBlick`, `uTempo`; `index.html` | Bei 120 km/h Bildhöhe und Öffnungswinkel konstant | S | 4 |
| 7 | **Drift entschärfen:** Handbremse sofort; Bremse erst ab rund 45 km/h und kräftig (Stick unter −0,6 oder Antippen unter 0,25 s, dann Gas). Handy: zweiter Finger rechts kurz tippen = Handbremse, Bremse bleibt als Weg | `main.js` `driften`, controls | Altstadtecke mit 35 km/h gebremst: kein Drift. Kreisel mit 60: Drift in 3 Versuchen | M | 1, 4 |
| 8 | **Welt antwortet:** Hupe (Taste G, Gamepad links am Stick), Autos hupen beim Schneiden, Passanten drehen sich um und gehen 2 bis 3 m weg. Gewaltfrei, niemand wird getroffen | `main.js` `walk`, `netzVerkehr`; `ton.js`, `menschen.js` | Auf Gruppe am Fronwagplatz zurollen: Reaktion vor 6 m | M | 1, 3 |
| 9 | **Gamepad vollständig:** Aussteigen, Umschauen zu Fuss, Zurücksetzen; Rückdrehen der Kamera erst 1 s nach Loslassen (auch Maus und Finger) | `main.js` `padTick`, `chase`; `zufuss.js` | Ganze Runde ohne Tastatur | M | 4 |
| 10 | **Dauergas am Handy** wählbar: Finger lenkt nur, nach unten = Bremse | `main.js` | Einhändig Brücke bis Munot | S | 4 |
| 11 | **«Ankommen» inszenieren:** beim ersten Erreichen eines der 25 Ziele 3 s Blick auf das Wahrzeichen, sofort abbrechbar durch Eingabe, einmal je Besuch, nie über 60 km/h. `schau.js` dafür füllen oder leeren Knopf entfernen | `schau.js`, `main.js` | Munot, Rheinfall, Fronwagturm; Lenken bricht in 0,1 s ab | M | 3, 5 |
| 12 | README-Steuerung berichtigen | `README.md` | Abgleich mit `keydown` | S | 4 |

Reihenfolge: 1 bis 6 in einer Runde (alles kleine Eingriffe in `main.js`, darum **eine** Rolle), dann 7 und 8.

**Verworfen (widerspricht Vorgaben):** Sammelalbum, Punkte, Fortschritt wie in Forza (kein Speichern, keine Missionen) · Wetter und Jahreszeiten wie Slow Roads · Starten an anderem Ort · Tutorialfenster · dauernde Knöpfe im Bild · frei belegbare Tasten als grosses Menü (XAG 107 verlangt es; steht gegen «wenig Anzeige», später prüfen) · 15-mm-Knöpfe überall (nur dort grösser, wo man sie beim Fahren braucht).

## 4. Unsicher oder nicht gefunden
- Zahlen mit [R] gelten für die nackten Formeln. Echte Häuser haben Ecken und zweite Wände, dort kann die Quote abweichen. Der Fix ist gerechnet, nicht eingebaut.
- Schwellen in 5 bis 8 (8 s, 45 km/h, 6 m) sind eigene Startwerte, beim Probefahren einstellen.
- Bruno Simon: Projektseite sagt nichts zu Steuerung oder Zurücksetzen. Bike Around NYC: keine Entwicklerquelle gefunden, siehe `docs/REFERENZEN.md`. GTA 6: keine brauchbare Quelle gesucht, Vorbild bleibt Einschätzung.
- Nesky-Vortrag nur über eine Zusammenfassung gelesen, XAG-Seiten sind als archiviert markiert (neue Fassung bei docs.xbox.com).
- Offene Frage an den Auftraggeber: Nitro und dritte Kamera waren gewünscht (Projektnotiz) und stehen im README, fehlen aber im Spiel. Wieder aufnehmen oder streichen?
