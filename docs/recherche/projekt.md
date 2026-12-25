# Projektführung, Prüfung, Ordner und Hosting (Stand 23.12.2026)
[B] = belegt mit Quelle, [M] = hier gemessen, [E] = eigene Einschätzung.

## 1. So muss es sein
1. **Pillars entscheiden, was hineinkommt.** Höchstens 5, jede Änderung nennt ihren. Pillars leiten Entwurf und Auswahl des Vertical Slice [B: gamedeveloper.com/game-platforms/what-you-should-take-out-of-pre-production]. Zahl 5 [E].
2. **Ein Vertical Slice in fast endgültiger Qualität vor der Fläche:** kleines Stück mit Bild, Fahren und allen Kernsystemen, spielbar [B: ebenda]. Für uns [E]: Rheinbrücke → Schifflände → Munot, rund 90 s Fahrt. Neues Gebiet erst, wenn der Slice auf 2 echten Geräten besteht.
3. **Definition of Done ist schriftlich und enthält Dokumentation** [B: ebenda]. Unsere 6 Punkte [E]: Tor grün · Referenzbilder ohne ungeklärte Abweichung · Vorlagenvergleich bestanden · Quelle eingetragen · Doku nachgeführt · von jemand anderem als dem Ersteller geprüft.
4. **Jede Stufe der Asset-Pipeline hat Eingang, Ausgang und Abnahmekriterium** [B: ebenda]. Für uns [E]: 100 % der Dateien in `data/ tex/ mdl/` stehen in einem Verzeichnis mit Quelle, Lizenz, Skript, Prüfsumme, benutzt von.
5. **Bildvergleich nur in gleicher Umgebung**, weil Bilder je nach System, Hardware und Browsermodus abweichen [B: playwright.dev/docs/test-snapshots]. three.js ersetzt dafür den Zufall, prüft 400×250 und erlaubt 0,1 % abweichende Pixel [B: github.com/mrdoob/three.js, test/e2e/puppeteer.js].
6. **Das schlechteste Bildfeld zählt, nicht der Mittelwert.** Versuch mit unserem Brückenbild 1000×560, 60 Felder [M]:
   | Änderung | SSIM ganz | schlechtestes Feld | pHash (von 64) |
   |---|---|---|---|
   | Objekt 62×56 px weg | 0,996 | **0,785** | 2 |
   | Objekt 125×140 px weg | 0,978 | **0,401** | 4 |
   | alles 1 px verschoben | 0,946 | 0,737 | 0 |
   | Rauschen (sd 3) | 0,920 | 0,875 | 0 |
   Folge: pHash taugt nur gegen verwechselte oder leere Bilder. SSIM ganz bewertet Rauschen schlechter als ein fehlendes Haus. Für gerenderte Bilder schneidet FLIP laut Nutzerstudie der Autoren besser ab als andere Verfahren [B: research.nvidia.com/publication/flip].
7. **Echte Vorlage ≠ Pixelvergleich.** Foto und Spiel unterscheiden sich in Licht und Standort. Bewertung mit festem Raster, 0 bis 1 plus bestanden/nicht bestanden, ein Prüfer, ein Auftragstext: das war bei Anthropic am nächsten am Menschen, Start mit rund 20 Fällen [B, dort für Rechercheantworten, nicht für Bilder: anthropic.com/engineering/multi-agent-research-system]. Übertragung auf Bilder [E].
8. **Automatische Prüfung bei jedem Push.** Standardläufer sind für öffentliche Repos gratis und unbegrenzt, 4 Kerne, 16 GB, ohne Grafikkarte [B: docs.github.com/en/actions/reference/runners/github-hosted-runners]. Gratiskonto: 20 Aufträge gleichzeitig, 6 h je Auftrag, 256 je Matrix, 500 MB Artefakte, 10 GB Zwischenspeicher [B: docs.github.com/en/actions/reference/limits].
9. **WebGPU läuft ohne Grafikkarte über Software-Vulkan**, aber einstellig in Bildern je Sekunde; Aufnahmen ohne Fenster können schwarz sein, three.js fällt still auf WebGL zurück [B: agent-browser.dev/webgpu]. three.js selbst nutzt lavapipe, fünf Scheiben und führt eine Ausnahmeliste [B: puppeteer.js]. Also dort Bilder und Zähler prüfen, **nie** Bildrate.
10. **Leistung zählt nur auf echten Geräten.** Schweiz: Zugriff auf fremde Geräte braucht Information samt Zweck und Hinweis auf Ablehnung (Art. 45c FMG); EU: in der Regel vorherige Zustimmung ausser für Notwendiges [B: EDÖB-Merkblatt Cookies, 31.03.2026, edoeb.admin.ch]. Daher [E]: nichts automatisch senden, Bericht nur anzeigen und selbst kopieren.
11. **3 bis 5 parallele Agenten als Anfang, 5 bis 6 Aufgaben je Agent, nie zwei in derselben Datei; drei gezielte schlagen oft fünf verstreute** [B: code.claude.com/docs/en/agent-teams]. Mehr lohnt nur bei unabhängigen Aufgaben: Beim C-Compiler hingen 16 Agenten am selben Fehler fest, bis ein Vergleichsmassstab die Arbeit aufteilte; dazu fast fehlerfreie Tests und strengere CI [B: anthropic.com/engineering/building-c-compiler]. Mehrere Agenten brauchen rund 15-mal so viele Tokens wie ein Chat [B: multi-agent-research-system].
12. **Grössen:** Pages-Quellrepo empfohlen ≤ 1 GB, Website höchstens 1 GB, Bereitstellung höchstens 10 min, 100 GB/Monat und 10 Builds/h (weich; Builds entfallen mit eigenem Workflow) [B: docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits]. Repos ideal < 1 GB, dringend < 5 GB; grosse Binärdateien als Release [B: docs.github.com, about-large-files-on-github].

## 2. Abgleich
| Regel | Heute bei uns | Stand |
|---|---|---|
| 1 Pillars | `docs/SYSTEM.md`, mit Rangfolge | erfüllt |
| 2 Slice zuerst | Startstrecke da; danach schon Hallau, Stein, Randen (171 km²); Start auf echten Geräten offen (`docs/REFERENZEN.md`) | teilweise |
| 3 Definition of Done | «Weg ins Produkt»; ohne Referenzbild, Vorlage, Quelle | teilweise |
| 4 Pipeline | rund 45 Python-Skripte in `tools/`, aber kein Verzeichnis; feste Pfade `/home/claude/...` in 15 Dateien; `run_all.sh` ruft `scripts/` auf, das es im Repo nicht gibt | teilweise |
| 5, 6 Bildvergleich | `tools/bau/bild.py` hat freie Kamera (`cam`), aber keine Referenz, kein Vergleich, keinen festen Zufall (`Math.random` 13× in `main.js`). Fester Zufall und Ruheerkennung liegen uncommittet in `platz/testfahrer/tools/bau/gemein.py` | fehlt |
| 7 Vorlagen | nur von Auge durch die Leitung | fehlt |
| 8, 9 CI | kein `.github/`; `tor.py` läuft nur hier, Browser nacheinander auf 2 Kernen | fehlt |
| 10 Messung | `window.__start` (`main.js`) und Grafikname (`geraet.js`) vorhanden, werden nirgends gezeigt; `testfahrt.py` misst ohne Grenzwert. Kein Datenschutzhinweis in `quellen.html`. Adresssuche geht an geo.admin.ch (`nav.js`); `v1/`, `v2/` laden Google Fonts und jsDelivr | teilweise |
| 11 Agenten | eigene Arbeitskopien und Dateien je Rolle; aber `main.js` ist gleichzeitig in den Kopien bild und verkehr geändert, `world.js` in bild und karten | teilweise |
| 12 Grösse | Website 360 MB: gut. Repo bei GitHub **793 MB**, lokal 839 MB; davon 489 MB alte Fassungen (409 MB alte JPG). Seit 21.12. wuchs der Inhalt von 267 auf 360 MB | knapp |

Zusatzbefund [M]: `o4_*` (166 MB) und `o2_*` (56 MB) braucht nur noch `v1/`. Zu `h_*` (8,8 MB) fand ich im Browsercode keinen Aufruf. Das aktuelle Spiel braucht also nur rund ein Drittel des Ordners.

## 3. Massnahmen (Wirkung auf Spieler ÷ Aufwand)
| # | Was genau | Prüfen | Aufw. | Prinzip |
|---|---|---|---|---|
| 1 | **Messbericht zum Kopieren** unter `?bericht`: Startzeit, Stufe, Grafikname, Bildschirm, Bildzeit Mitte/95 %, Ruckler > 50 ms in 60 s. Neu `src/kern/bericht.js`, Link in `quellen.html`. Nichts gesendet, keine Kennung, im Spiel unsichtbar | Netzprotokoll zeigt 0 zusätzliche Anfragen; Berichte von Firmenlaptop und Handy | S | 4 |
| 2 | **12 feste Kamerapunkte** `tests/kamerapunkte.json` (Brücke, Schifflände, Munot, Fronwagplatz, Rheinfall …) mit `gemein.py`; `tools/bau/vergleich.py`: Alarm bei Feld-SSIM < 0,85 oder pHash > 10; Alarm = ansehen, nicht automatisch rot | Gegenprobe: ein Haus ausblenden muss Alarm geben, zwei gleiche Läufe nicht. Danach Grenzwerte nachstellen | M | 3, 5 |
| 3 | **GitHub Actions** `pruefen.yml`: bauen, `tor.py`, Bilder in 4 Scheiben; Checkout ohne `o4_*`/`o2_*`; prüfen, dass wirklich WebGPU lief und kein Bild einfarbig ist | absichtlicher Fehler macht den Lauf rot | M | 2, 4 |
| 4 | **Vorlagenraster** je Wahrzeichen, 5 Fragen: Umriss, Proportion, Farbe, Merkmale, Umgebung; bestanden ab 4 von 5; Prüfer ist nie der Ersteller. Fotos nur verlinken, nicht einchecken | Egal beurteilt 10 Orte blind, Übereinstimmung ≥ 8 von 10 | S | 5 |
| 5 | **Modulumzug nach `src/`** (Abschnitt 4) | md5 von `spiel.js` gleich | S | 2 |
| 6 | **Wachstum stoppen:** grosse Binärdateien nur in Endfassung einchecken; Tor meldet neue Dateien > 1 MB und Repo > 900 MB; `spiel.js`/`start.pak` später nur im Workflow bauen | `git count-objects -vH` vor jedem Push | S | 4 |
| 7 | **`data/QUELLEN.json`** nach Regel 4 und Prüfskript; Pfade der Skripte über eine Variable `ARBEIT` | Dateien ohne Eintrag = 0 | M | 5 |
| 8 | **Datenschutzabsatz** in `quellen.html`: lokal gespeicherte Einstellungen, Adresssuche an swisstopo, GitHub als Hoster | Text vorhanden, von `index.html` erreichbar | S | – |

**Verworfen:** automatische Telemetrie und Analysedienste (Aufwand, Recht) · Bildraten-Anzeige im Spiel (Vorgabe) · 100 Agenten (zwei Kerne, eine Browsersperre, gemeinsame Grossdateien; erst CI, dann mehr) · Git LFS (bringt der Geschichte ohne Umschreiben nichts) · Geschichte jetzt umschreiben (löscht unwiderruflich, macht 11 Arbeitskopien ungültig; brächte rund 490 MB, nur mit Zustimmung von Egal).

## 4. Zielstruktur und Umzug
```
index.html quellen.html sw.js manifest.webmanifest icon-*.png vorschau.jpg strecke.json spiel.js start.pak   (bleiben)
src/kern/    main geraet kit sicht                 src/ton/  ton
src/welt/    world karte himmel gras baum fall dinge parkplatz tank zonen fassaden
src/fahren/  wagen nav drift velo zufuss menschen unschaerfe
src/orte/    orte ziele schau altstadt schifflaende johann steigkirche iwc randen hallau stein diessenhofen innen wahrzeichen
data/ tex/ mdl/ menschen/ titel/ schrift/ lib/     Adressen unverändert
gemeinsam/ v1/ v2/ v3/ bilder/                     eingefroren, Adressen unverändert
tools/{bau,daten,assets}/   tests/{kamerapunkte.json,referenz/}   docs/   .github/workflows/
```
**Probelauf gemacht [M]:** 37 Module in einer Kopie verschoben, 80 Import-Pfade angepasst, Einstieg in `bau.mjs` geändert. Ergebnis: `spiel.js` ist **Byte für Byte gleich** (md5 `451ebdaf…`, auch gleich der heutigen Datei). Der Umzug ändert für Spieler nichts. Skript: `/home/claude/platz/ref/umzug_src.py`.
Weg, je Schritt ein Commit, einzeln rücknehmbar:
1. Alle offenen Zweige zusammenführen (sonst Konflikte in `main.js`, `world.js`), Arbeitskopien danach neu anlegen.
2. `tests/adressen.txt` aus `git ls-files` (ohne `tools/`, `docs/`, Modulquellen) und Prüfung: jede Adresse liefert 200; `/`, `/v1/`, `/v2/`, `/v3/`, `/bilder/` starten ohne Fehler.
3. Module mit Skript verschieben, `bau.mjs` anpassen, md5 vergleichen. Nur bei Gleichheit weiter. `docs/SYSTEM.md` und README nachführen.
4. `tools/prep_*`, `merge_*` nach `tools/daten/`; Aufrufe in `run_all.sh`, `build_roads.sh` und README anpassen.
5. Später, nur falls nötig: Pages per Workflow veröffentlichen, `o2_*`/`o4_*` aus einem Release holen und **an derselben Adresse** `data/` ausliefern. Die Umstellung der Pages-Quelle muss Egal freigeben.

**Fallen:** `v1/index.html` hat `<base href="../">` und braucht `data/`, `gemeinsam/`, `sw.js`, Icons im Hauptordner · `v2/main.js` benutzt `v2/munot.js` gemeinsam mit dem aktuellen Spiel: Änderungen dort ändern das Archiv (Kopie nach `src/orte/munot.js` löst das) · `paket.py` nimmt nur `data tex mdl strecke.json v2` auf: ein Umbenennen von `tex/` fiele still aus dem Startpaket · `sw.js` erkennt Kacheln an `/data/` · keine Verknüpfungen, Pages-Artefakte erlauben sie nicht [B: docs.github.com, using-custom-workflows-with-github-pages] · `.gitignore` `bild/` gilt in jeder Tiefe, Referenzbilder daher nicht so nennen.

## 5. Unsicher oder nicht gefunden
- Ob unser Spiel auf einem GitHub-Läufer in vernünftiger Zeit läuft: nicht ausprobiert. Hier liefert Chrome 158 mit SwiftShader brauchbare Bilder.
- Grenzwerte 0,85 und 10 stammen aus **einem** Bild mit künstlichen Änderungen; echte Laufschwankung unbekannt.
- Pages-Einstellung (Zweig oder Workflow) nicht einsehbar. Chromium-Seite zu SwiftShader nicht abrufbar.
- Bandbreite [E, gerechnet]: 100 GB ÷ 6,5 MB ≈ 15 000 Starts/Monat, mit Herumfahren deutlich weniger.
- Werbung im Spiel: Pages ist nicht für das Betreiben eines Online-Geschäfts gedacht; vor Einnahmen Hosting klären. Rechtliches ist eine Einordnung, keine Rechtsberatung.
