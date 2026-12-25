# Standard für Bauwerke

Angeregt von zwei MIT-Projekten (gelesen am 23.12.2026, nichts davon installiert oder kopiert):
[3DWorldBuilding.skill](https://github.com/Newzil-git/3DWorldBuilding.skill) und [world-building-skills](https://github.com/Th-Hjj/world-building-skills). Zahlen unten sind auf unser Budget im Browser umgerechnet und damit eigene Startwerte.

## 1. Erst der Steckbrief, dann das Modell
Je Bauwerk vor dem ersten Eingriff festhalten:
- **Erkennungszeichen in drei Entfernungen:** Silhouette (60–300 m), Strassenbild (8–60 m), von nahem (0–8 m). Je ein bis zwei Merkmale, nicht mehr.
- **Farben und Material** nach echten Fotos, dazu: was *nicht* vom Nachbarhaus übernommen werden darf.
- **Beleg je Merkmal:** `belegt` (Quelle nennen), `abgeleitet` (aus Plan oder Höhe geschlossen), `ergänzt` (von uns erfunden). «Ergänzt» ist bei Wahrzeichen nicht erlaubt.

## 2. Aufwand nach Rang
| Rang | Was | Dreiecke höchstens | Kamerapunkte |
|---|---|---|---|
| A | Wahrzeichen an der Hauptstrecke: Munot, Güterhof, Fronwagturm, Haus zum Ritter, Schwabentor, Münster, Schloss Laufen | 25 000 | 4, je Tag und Goldene Stunde |
| B | Häuser, die man im Vorbeifahren sieht | 4 000 | 2 |
| C | Hintergrund | 500 | 1 |

Gebaut wird nur, was vom Auto oder zu Fuss aus sichtbar ist.

## 3. Vier Tore je Bauwerk
1. **Platz:** kein Teil in der Fahrbahn; Durchfahrten mindestens 4,5 m hoch, Fusswege 2,6 m (sofern das echte Tor nicht niedriger ist). Prüfung: `tools/bau/abfahren.py`.
2. **Raster:** Fenster, Gesimse und Bemalung einer Fassade kommen aus einer gemeinsamen Tabelle. Keine zwei Flächen am selben Ort (Abstand mindestens 2 cm, in der Ferne mehr). Keine Leisten unter 4 cm.
3. **Tiefe:** Tore und Laubengänge sind echte Öffnungen. Glas ist eine einzelne Fläche.
4. **Bild:** feste Kamerapunkte, vorher und nachher, beide Lichtstimmungen, Stufe «Leicht». Beurteilt von jemandem, der das Bauwerk nicht gebaut hat.

## 4. Reihenfolge
Ein Muster fertig bauen und abnehmen, erst dann dieselbe Bauart auf andere Häuser übertragen. Grobe Form in grauem Material prüfen, danach Farbe und Licht.

## 5. Verzeichnis der besonderen Bauwerke (Recherche 25.12.2026)
Quellen: Kulturgüterinventar des Bundes (Kantonsliste SH, Stand 1.1.2025; Fotos und Koordinaten über api3.geo.admin.ch, Ebene ch.babs.kulturgueter), swissTLM3D, OpenStreetMap, Liste der Burgen (Wikipedia, alleburgen.de), Schaffhauserland Tourismus. Amtsfotos nur als Vorlage, Rechte bei den Fotografen. Arbeitskopie: /home/claude/kgs.
Stand: **belegt** nach Fotos gebaut · **teils** · **offen** (Form aus swisstopo, Einzelheiten noch nicht geprüft) · **fehlt**.

**Kirchen, national (A):** Bergkirche St. Moritz Hallau (belegt, innen) · Münster und Kloster Allerheiligen (belegt, innen) · St. Johann (belegt, innen) · St. Maria Schaffhausen (offen) · Klosterkirche St. Georg Stein (in Arbeit) · Kloster St. Georgen Stein (offen) · Kirche auf Burg Stein (offen)
**Kirchen, regional (B):** Beggingen, Beringen, Buch, Dörflingen, Gächlingen, Hallau Dorfkirche, Hemmental, Herblingen, Buchthalen, Lohn, Löhningen, Neuhausen kath., Neunkirch Bergkirche und Stadtkirche, Oberhallau, Opfertshofen, Osterfingen, Ramsen (St. Peter und Paul, reformiert), Siblingen, Thayngen, Trasadingen, Wilchingen, St. Konrad, Stein Herz-Jesu (alle offen) · Buchberg-Rüdlingen, Schleitheim, Merishausen (in Arbeit) · Steig (belegt)
**Kapellen:** Marienwallfahrtskapelle Ramsen, Pauluskapelle Schaffhausen, Oswaldkapelle, St. Otmar Insel Werd (offen)
**Burgen und Schlösser, erhalten:** Munot (belegt; Kasematte, Reitschnecke und Zinne zu Fuss) · Hohenklingen (belegt, oberster Turmraum) · Schloss Laufen ZH (belegt; Belvedere, Fischetz, Känzeli) · Schloss Herblingen (offen) · Schloss Oberhof und Stadtbefestigung Neunkirch (offen) · Schlösschen Wörth (teils) · Charlottenfels (teils) · «Schloss» Beringen (offen) · Schloss Oberhof Thayngen (offen) · Schloss Wiesholz Ramsen (offen) · Bibermühle (offen) · Felsenburg Buchberg (offen) · Sonnenburggut, Landhäuser Belair, Fäsenstaub, Stokarberg, Riet, Hohlenbaum (offen) · nahe Nachbarn: Unterhof Diessenhofen, Kloster Rheinau, Klostergut Paradies, St. Katharinental
**Ruinen:** Radegg, Randenburg (darauf steht der Schleitheimer Randenturm), Hartenkirch, Neuburg, Wolkenstein (fehlt)
**Stadttürme:** Schwabentor, Obertorturm, Fronwagturm (belegt) · Stadtbefestigungen Stein, Neunkirch, Diessenhofen (teils)
**Aussichtstürme:** Hagenturm, Schleitheimer, Siblinger («Chläggiblick») und Beringer Randenturm (belegt, besteigbar) · Burg Hohenklingen
**Aussichtspunkte (OpenStreetMap):** gebaut: Munot, Säckelamtshüsli, Belvedere, Fischetz, Känzeli · offen: Alpenzeiger Hohflue, Fenisberg, Haardflue, Spitzflue, Uf der Stig, Säntisblick, Scheerestiig Merishausen, Hohberg, Burghügel, Rheinfallfelsen

**Begehbarkeit (Auftraggeber):** Besondere Wahrzeichen bekommen einen Innenraum oder einen Aufstieg, aber nur, wo man in echt hineindarf. Unzugängliches (z. B. Schloss Herblingen, privat) bleibt aussen.

## 6. Steckbriefe Burgen (gebaut 25.12.2026)
Belege und Masse: `docs/recherche/burgen_tuerme.md`. Alles, was hier unter «offen» steht, fehlt im Modell oder ist ausdrücklich nur abgeleitet.

**Munot** (`munot.js` Sicht von aussen im Start; `burg/munot_rest.js` Graben, Kaponnieren, Zinnenboden; `burg/munot_innen.js` Kasematte, Reitschnecke, Gehzonen)
- Belegt (Höhenmodell, KGS 10160, Luftbilder, zwei Fotos des Auftraggebers von der Zinne): Höhen von Turm, Nordmauer und Südmauer, sechseckiger Fuss mit Schulter, drei Kaponnieren, vier Erker, zwei Brandmauern, vier Lichtschächte (Lage im Höhenmodell sichtbar: 665.6/−113.6, 669.8/−103.2, 675.9/−117.5, 679.8/−107.2), vertiefter Vorplatz vor der Turmtür, Fachwerkgeschoss, Glockenlaube, Kamin, Aufzuggiebel; innen neun Pfeiler, Gewölbehöhe, vier Schiesskammern, Sodbrunnen.
- Abgeleitet: drei Umgänge der Reitschnecke (12,3 m Höhe, Fensterabstand am Turm rund 4 m), Drehrichtung, Verlauf der Kasemattenwände zwischen den Pfeilern, Gang zum Nordeingang, Lage der Bodenstrahler, Bankreihen auf der Zinne.
- Offen: Mast mit Fahne (belegt, Ort unbekannt, nicht gebaut), Geländerform der Nordbrücke und am Vorplatz (schlicht), erhöhte Schiesskammern innen, Latrine, unterer Gang zu den Kaponnieren (Türe zu), Stern der Bänke im Einzelnen.

**Schloss Laufen** (`burg/laufen.js`, Mauern und Dächer aus swissBUILDINGS3D)
- Belegt: weisses Neues Schloss mit fünfstufigem Giebel und Ziegelkappen, Bruchstein und Fachwerk mit blaugrünen Läden am Alten Schloss, rote Läden am Südflügel, Gauben (Lage im Höhenmodell), Fensterfront und Erker zum Rhein, Torturm, Zinnenmauer, Lift; Terrasse mit Natursteinboden, Holzgeländer mit Drahtgitter, Zürcher Fahne, rotem Bügel und Münzfernrohr (Fotos des Auftraggebers), Känzeli.
- Abgeleitet: Zuordnung der fotografierten Terrasse zur gemessenen Ebene auf y 5 über der Fallkante; genaue Fensterachsen.
- Offen: Boden der überdachten Kanzel (y −1,8 geschätzt, nur von aussen), rote Wand mit Glasfront im Innenhof, Fenster am niedrigen Anbau vor dem Südflügel, Treppenweg zwischen den Plattformen und Stufenzahl, Historama.

**Hohenklingen** (`burg/klingen.js`, Grundriss und Dächer aus swissSURFACE3D 2024)
- Belegt: Palas mit Zinnenmauer im Westen, Mittelbau, roter Laden, Laube, Südbau und Ostbau (fehlten im Gebäudemodell), Zwingmauer, Liftschacht, Bergfried mit Eckquadern; Südseite zwei, Ostseite drei Öffnungen bis unter die Traufe; oberster Raum mit Backsteinboden, Balken, Treppenloch, Kanone.
- Offen: Öffnungen der Westseite (zugemauert gelassen), genaue Teilung der Nordseite, Mauerstärke oben (1,15 m angenommen), Fahne oder Figur auf der Westmauer, grünes Türmchen neben dem Laden, die drei Tore im Vorwerk, Räume unterhalb.
