# Gemeinden des Kantons Schaffhausen: woran man sie erkennt

Recherche 25.12.2026, reine Quellenarbeit, kein Programmcode geändert. Koordinaten im Spielsystem (x, z): x = E − 2689500, z = 1283500 − N. Kirchen, Burgen, Türme und Aussichtspunkte sind nur genannt, Einzelheiten kommen aus den anderen Aufträgen.

## Lesehilfe
**Belegstufe Aussehen:** **F** = Amtsfoto des Bundes selbst angesehen · **f** = nur Vorschaubilder der Bildersuche angesehen (vor dem Bau grosse Fotos holen) · **T** = nur Text, Aussehen offen.
**Stand im Spiel:** ✔ belegt gebaut · ◐ teils oder in Arbeit · ○ steht als Form aus swisstopo, Einzelheiten offen (`BAUWERKE.md`) · **neu** = weder in `BAUWERKE.md` noch in `ziele.js`. Für Neunkirch, Schleitheim, Thayngen, Hallau und Stein rechnet `fronten.js` bereits allgemeine Fassaden.
**Quellen:** KGS = Kantonsliste Schaffhausen des Kulturgüterinventars, A- und B-Objekte mit Koordinaten ([PDF](https://www.babs.admin.ch/dam/de/sd-web/0jP0DmRdhdnB/SH.pdf)) · NP = Dorfrundgänge auf [natourpark.ch](https://www.natourpark.ch/touren/dorfrundgaenge/), je Ort `natourpark.ch/tour/<ort>/` · WP = deutscher Wikipedia-Artikel der Gemeinde · HLS = Historisches Lexikon · TLM = swissTLM3D 2026 · GSK = Kurztext zum Kulturgut auf data.geo.admin.ch.
KGS-Koordinaten der A- und B-Objekte wurden über eine Textabfrage der Liste gewonnen. Punktlagen vor dem Bau am Gebäudegrundriss prüfen (zwei Fehler siehe Widersprüche).

**ISOS, nationale Bedeutung (Ebene geo.admin.ch, 17 Orte):** Bibermühle, Dörflingen, Gächlingen, Hallau, Lohn, Löhningen, Merishausen, Neunkirch, Oberhallau, Osterfingen, Ramsen, Rüdlingen, Schaffhausen, Schleitheim, Stein am Rhein, Thayngen, Wilchingen. **Nicht darin:** Bargen, Beggingen, Beringen, Buch, Buchberg, Büttenhardt, Hemishofen, Neuhausen, Siblingen, Stetten, Trasadingen und die kleineren Ortsteile.

## Die 15 lohnendsten neuen Orte
Rang nach Wiedererkennung mal Sichtbarkeit von der Strasse. «Abstand» = Luftlinie vom Lagepunkt zur nächsten Achse in `data/roads*.json` (selbst gerechnet; bei grossen Häusern ist der Lagepunkt die Hausmitte).

| Rang | Ort | Lage (x, z) | Aussehen in Kürze | Abstand | Beleg |
|---|---|---|---|---|---|
| 1 | **Neunkirch: Obertor mit Vordergasse** | Tor ca. −9743, 769 · Oberer Brunnen −9771, 774 · Unterer Brunnen −9968, 797 | Weisser, hoher Torturm, graue Quaderecken und grauer Quadersockel, Rundbogen für die Strasse, zwei kleine Seitenbogen, Zifferblatt unter dem steilen braunen Walmdach, offenes Glockentürmchen; anschliessend Stadtmauer mit Schindelabdeckung | Strasse führt hindurch | F, KGS 10157, 9659, 4353, 4358, NP |
| 2 | **Stein: Marktbrunnen Rathausplatz** | 17212, 3772 | Grosses, vieleckiges Steinbecken, dunkle Säule mit vergoldeten Bändern und Blumen, oben eine stehende Figur in Rüstung | 6 m | f, KGS 4463 |
| 3 | **Hallau: Gemeindehaus** | −12850, 2 | Rötlich-ockerfarbener Bau mit hellen Kanten und Giebel, an der Seite schlanker Uhrturm mit dunkler Haube; 1872–75 | 8 m | f, KGS 14635, NP |
| 4 | **Bahnhof Wilchingen-Hallau** | −12506, 1997 | Heller Putzbau, braunrote Verzahnung an Ecken und Fenstern, dunkles Zierfachwerk im Kniestock, Quergiebel, weit vorstehendes Dach; modernes flaches Perrondach daneben | 7 m | f, KGS 10887, NP |
| 5 | **Osterfingen: Bergtrotte** | −10972, 3703 | Lange graue Fachwerkhalle auf Bruchsteinsockel, mächtiges Ziegeldach, auf einer Seite Fachwerkgiebel, auf der anderen abgewalmt, Tor mit hellem Streifenmuster; daneben weisser Betonkubus, ringsum Reben | 7 m | F, KGS 4362 (A), GSK: 1584 |
| 6 | **Thayngen: Haus Adler mit Brunnen** | Haus 5873, −5833 · Dorfbrunnen 5956, −5827 | Cremefarbener Bau, drei Reihen grüner Läden mit roten Geranien, zweiläufige Freitreppe, steiles Ziegeldach; davor Brunnen mit dunkler Säule | 7 m | f, KGS 4471, 4470 |
| 7 | **Schleitheim: Brauerei, Gmaandhus und Dorfbach** | Brauerei −10889, −5841 · Bach −10814, −5864 | Weisses Haus mit grünen Läden und angebauter, engmaschig rot-braun gegliederter Fachwerkscheune; dahinter weisser Giebelbau mit Uhr und Dachreiter; offener Bach zwischen Steinmauern mit Bogenbrücke | 11 m | f, KGS 4440, 14788, NP |
| 8 | **Thayngen: Haus zum Hirzen** | 5858, −5889 | Zwei versetzte Fachwerkgiebel, rotbraunes Holz auf Weiss, Erdgeschoss verputzt mit Rundbogendurchgang, Blumenkisten | 8 m | F, KGS 4472 (A) |
| 9 | **Schleitheim: Villa Aida (Gemeindehaus)** | −10974, −6017 | Gelber Historismusbau, helle Fenstergewände, Eckturm mit spitzem Helm, mittlerer Ziergiebel | 10 m | f, KGS 14276, NP |
| 10 | **Bad Osterfingen** | −10959, 4522 | Hoher heller Bruchsteinbau mit Treppengiebel, rote Fensterläden, niedriger Saaltrakt, grosse Bäume | 12 m | f (Amtsfoto alt), KGS 4361 (A), GSK: Kern 1550 |
| 11 | **Löhningen: Spitaltrotte** und Stationsgebäude | Trotte −5868, −409 · Station −5953, −492 | Trotte: hoher grauer Putzbau mit Schlitzöffnungen, Rundbogentor, sehr steiles, auf einer Seite weit herabgezogenes Dach mit Wetterfahne. Station: kleiner Bau mit rotem Fachwerk und zwei roten Türen | 14 m / 8 m | F bzw. f, KGS 4336 (A), 10156, NP |
| 12 | **Thayngen: Knorr/Unilever-Areal** | 5625, −5682 | Langes weisses Industriehochhaus mit Fensterraster direkt an der Bahn, gebogener Trakt, Kamin; keine Schriftzüge übernehmen | 18 m | f, NP |
| 13 | **Thayngen: Kesslerloch** | 4605, −5544 | Breite, flache Höhlenöffnung in hellem Kalkfels, zweite Öffnung lässt Licht durch, Geröllboden | 52 m zur Kantonsstrasse | F, KGS 4469 (A), TLM |
| 14 | **Ramsen: Bibermühle** | 13097, 1586 | Weisser Bau mit Treppengiebeln, rotes Fachwerkgeschoss, bemoostes Vordach auf roten Stützen; daneben Haus mit Mansarddach; bestes Bild vom Rhein aus | 10 m (Nebenweg) | F, KGS 4363 (A), GSK: 1529 |
| 15 | **Trasadingen: Davidbrunnen** | bei Hirschgass 2, ca. −14900, 3264 | Achteckiges Becken und runde Säule aus rötlichem Stein, darauf Figurengruppe mit Krone; dahinter gelbes Haus mit grünen Läden | 13 m | f, WP, NP |

**Knapp dahinter:** Neunkirch Rietmannsches Doppelhaus (−9962, 723, F) · Rüdlingen Gasthof Rebstock (−4226, 13050, f) · Merishausen Hauptstrasse mit Treppengiebel (f) · Thermenmuseum Schleitheim (blaue Hülle, −11382, −4835, f) · Gipsmuseum (−12844, −5677, f) · Schwarzer Stein Bargen (−4899, −12434, f) · Säge Buch (11450, −2620, f).

**Empfohlene Reihenfolge:** 1, 3, 4 und 5 ergeben zusammen eine Klettgau-Fahrt; 6, 8, 12 und 13 liegen in Thayngen nahe beieinander; 7 und 9 in Schleitheim.

## Karten je Gemeinde

### Bargen
- **Gasthaus Löwen** −1682, −10647, KGS 4318. T. neu
- **Gmaandhuus** −1689, −10739, KGS 14112. T. neu
- **Schwarzer Stein**, Grenzstein 593, nördlichster Punkt der Schweiz, −4899, −12434 (TLM: «593 Schwarze Staa»), WP. Kniehoher, flechtiger Vierkantstein mit eingehauenen Buchstaben «CS» und «GB»; dabei Holztisch und überdachte Infotafel am Feldweg. f. neu
- **Tannbüel**, Naturschutzgebiet mit Orchideen, −3711, −11596 (TLM), WP. Aussehen T. neu
- **Tankstellen und Zoll an der H4**: für Einheimische typisch (WP nennt drei Tankstellen). Lage offen.

### Beggingen
- **Aalt Gmaandhus** −7152, −7796, KGS 14537. T. neu
- **Kehlhof** Bohlgass −7359, −7871, KGS 14118. T. neu
- **Kirche** −7407, −7869 ○
- **Lage am Randenfuss** und Steig nach Hemmental (WP). **Schwedenschanze** −5340, −8902 (TLM). neu
- Brunnen und Museum: in keiner Quelle belegt. Schwächste Quellenlage im Kanton, vor Ort fotografieren.

### Beringen, mit Guntmadingen
- **«Schloss», Ortsmuseum** −4238, −264 ○: Wohnturm, 13. Jh. (WP)
- **Beringer Randenturm** −3760, −957 ✔
- **Alte Mühle** Oberdorf 65 −4391, −668, KGS 14126: zweigeschossig, spätklassizistisch, Abschluss des Dorfs (NP). T. neu
- **Badischer Bahnhof** −4239, 168, KGS 14125: historistischer Bau (NP). T. neu
- **Restaurant Gemeindehaus** von 1862 mit Sodbrunnen −4237, −232, KGS 14124, NP. T. neu
- **Guntmadingen:** Kehlhof mit Waschhaus −5566, 1265 (KGS 4326), Schulhaus 1869/70 −5534, 1238, Hofzeile mit Treppengiebeln Im Winkel −5498, 1228, Gasthof Oberneuhaus an der Landstrasse −5735, 890. NP, T. neu

### Buch
- **Historische Säge** Unterdorfstrasse 11450, −2620, KGS 4321: niedriger Fachwerkbau mit Infotafel an der Biber, Wasserrad laut Nutzerkommentar bei komoot. f (nur ein Bild). neu
- **Haus zur Säge** 11448, −2632 und **Alte Mühle** 11421, −2625, KGS. T. neu
- **Kirche** 11390, −2543 ○, neugotisch, 1851–61 (HLS)
- **Dorflinde auf dem Lindenplatz** (buch-sh.ch, nur Bildlegende). Lage offen. neu
- **Bucher Säntis**, Aussichtspunkt (WP)

### Buchberg
- **Felsenburg** Dorfstrasse 66 −5135, 13755 ○: ehemalige **Wirtschaft**, keine Burg (NP)
- **Häuserzeile Gupfe** −5251, 13860, KGS 14136, NP. T. neu
- **Pfarrhaus mit Pfarrschüür** −4645, 13522, KGS 14134, NP. T. neu
- **Schul- und Gemeindehaus** Dorfstrasse 62, massiver zweigeschossiger Bau (NP). T. neu
- **Kirche Buchberg-Rüdlingen** weithin sichtbar über dem Rebhang −4609, 13519 ◐ · **Personenfähre Tössegg** −5220, 15941 (TLM)

### Büttenhardt
- **Strassendamm im oberen Freudental**, 1971–74, rund 120 m lang und 18 m hoch (WP). Lage aus dem Höhenmodell ableitbar, hier offen. Man fährt darüber.
- **Verenahof**, frühere deutsche Exklave, 1454, −6850 (Adressregister), WP. T. neu
- **Grenzsteine beim Alten Schulhaus** (WP). Lage offen. neu
- Kein A- oder B-Objekt im KGS.

### Dörflingen
- **Kirche** 6888, −1236 ○, 1689 (WP); dunkler Turmaufsatz mit Spitzhelm über weissem Bau, davor Reben. f
- **Altes Schulhaus / Kanzlei** 6900, −1225, KGS 14140. T. neu
- **«Rebhüsli»** Dorfstrasse 1 6639, −1340, KGS 14142. T. neu
- **Rheinufer Laag mit Campingplatz** 6415, 429 (TLM). neu

### Gächlingen
- **Gotisches Haus** Dorfstrasse 13 in der Hofzeile Kreuz/Traube −9943, −636, KGS 14539: Treppengiebel, Staffelfenster (NP). T. neu
- **Gemeindehausplatz** mit Gemeindehaus und Post in der ehemaligen Kirche −10018, −584, KGS 14150, 14157. T. neu
- **Zur Alten Post** −9960, −488, KGS 14149: sehr grosses Haus am Dorfeingang (NP). T. neu
- **Mühle** an der Strassenbiegung −9467, −687, KGS 14151, NP. T. neu
- **Kirche** −9848, −547 ○ · **Wachthütte** −9994, −2258, Unterstand am Hallauerberg (NP)

### Hallau
- **Bergkirche St. Moritz** −12750, −532 ✔
- **Gemeindehaus** (Rang 3). neu
- **Häuserzeile am Mittleren Brunnen** Hauptstrasse 41–47 −12862, −14, KGS 14178: weisses Haus mit hohem Treppengiebel, davor Brunnensäule mit Schale. f. neu
- **Grosses Fachwerkhaus an der Hauptstrasse**, dunkel gestrichenes Holz auf Weiss, steiler Giebel (WP-Bild). Hausnummer offen. f. neu
- **Mantelmauern** um Dorfkirche und Schulgasse −12730, −76, KGS 14778–14781, NP: hohe Stützmauern. T. neu
- **Konservenfabrik** −12846, 374, KGS 10886 · **Weinbaumuseum** Hohlengasse −12767, −150, KGS 14180 · **Kellerei Rimuss** (WP), Lage offen

### Hemishofen
- **Eisenbahnbrücke** 15305, 2334, in `ziele.js`: Stahlfachwerk auf hohen Gitterpfeilern mit Steinsockeln. f
- **Strassenbrücke** gleich daneben: schlanker heller Balken auf wenigen Pfeilern. f. Einzelmodell offen
- **Schul- und Gemeindehaus** 14842, 1947, KGS 14201. T. neu
- **Leichenwagenhäuschen** 14904, 1940, KGS 14205. T. neu
- **Wolkenstein** 15601, 1510 (Burgstelle)

### Lohn
- **Kirche St. Martin** 2909, −6758 ○: weisser Turm mit Satteldach quer zum Schiff, dunkle Ziegel. f
- **Zwei Dorfbrunnen** 2912, −6787 und 2897, −6632, KGS 14210, 14209. T. neu
- **Galgenbrunnen** 2800, −6836, KGS 14783. T. neu
- **Ziegelei** 3016, −6763, KGS 10889; Tongewerbe seit dem 17. Jh. (HLS). Aussehen heute T. neu

### Löhningen
- **Spitaltrotte** und **Stationsgebäude** (Rang 11). neu
- **Gasthaus zum Engel** Hauptstrasse 74 −6033, −485, KGS 14223, 1637 (NP). T. neu
- **Obere Rössligasse** mit Brunnen, Waschhaus und Trafoturm −5817, −726, NP. T. neu
- **Kirche mit Pfarrhaus** −5859, −258 ○ · **Rebhäuschen** am Randenhang (NP), Lage offen

### Merishausen
- **Kirche** −1869, −7079 ◐
- **Treppengiebelhaus an der Hauptstrasse**: verputzt, Bruchsteingiebel, breite Rundbogen, steiles Ziegeldach (WP-Bild). Vermutlich Gemeindehaus −1739, −7227 (KGS 4340) oder Rössli −1685, −7091 (KGS 4337), **Zuordnung offen**. f. neu
- **Pfarrscheune** −1859, −7109, KGS 9736 (A): kleiner dunkler Fachwerkbau unterhalb der Kirche. F. neu
- **Abtscheune** −924, −5188, KGS 4338, einzeln im Tal an der H4 Richtung Schaffhausen. Kein eindeutiges Bild gefunden, T. neu
- **Altes Schulhaus** −1791, −7246, KGS 14227. T. neu

### Neuhausen am Rheinfall
- **Rheinfall, Schlösschen Wörth, Rhyfall Tower, Charlottenfels, Smilestones**: in `ziele.js`
- **Badischer Bahnhof** −1338, 1565, KGS 10890. T. neu
- **SIG-Fabrik am Rheinfall** −932, 1876, KGS 10891. T. neu
- **Cinévox** −851, 1536, KGS 10892 (A): weisses siebengeschossiges Wohnhaus mit grünen Balkonrückwänden auf dunklem Kinosockel. F. neu
- **Alte Mühle am Rheinfall** −1123, 1915, KGS 4344 · **Langtrotte** −517, 1729, KGS 14784 · **Jugendstilhäuser** Bahnhofstrasse −619, 1483, KGS 4347 · **Aazheimerhof** −3399, 2703, KGS 4343. T. neu

### Neunkirch
- **Obertor und Vordergasse mit zwei Brunnen** (Rang 1). Brunnensäule mit Aufsatz und Blumenring, ob eine Figur dazugehört, ist offen. In `BAUWERKE.md` nur als Stadtbefestigung «teils»
- **Schloss Oberhof mit Museum** −9758, 705 ○: heller Torturm mit Rundbogen und Pultdach. F
- **Gemeindehaus** Vordergasse 26 −9876, 775, KGS 4351 (A), 1568 (NP): Putzbau mit grauem Treppengiebel, Rundbogentor und Sonnenuhr. F. neu
- **Rietmannsches Doppelhaus** Herrengasse 30/32 −9962, 723, KGS 4357 (A), 1762/63 (NP): langer ockergelber Bau, grüne Läden, weinrotes Tor, gemalte Sonnenuhr mit Figuren. F. neu
- **Bergkirche** −9740, 1283 und **Stadtkirche** −9902, 733 ○ · **Haus zur Farb** mit Mansarddach −10097, 796, KGS 14246, NP. T. neu

### Oberhallau
- **Kirche** −11452, −825 ○: 1751, blaues Zifferblatt mit goldenen Zeigern (WP)
- **Mühle** Dorfstrasse 34 −11744, −606, KGS 14253: langgestreckt, zweistöckig, 1608 (NP). T. neu
- **Brunnen von 1877** am Strassenengpass bei Dorfstrasse 24 (NP). Lage genau offen. neu
- **Zehntenscheune** −11452, −1086, KGS 14255, NP · **Geburtshaus Jakob Ochsner** Hinterdorfstrasse 7, Erfinder des Ochsner-Kübels (NP). T. neu
- **Rebhang des Oberhallauerbergs** direkt über dem Dorf (WP)

### Ramsen, mit Wiesholz und Bibermühle
- **Bibermühle** (Rang 14) ○
- **Hotel zur Krone** 13404, −1488, KGS 14258. T. neu
- **Zwei Kirchen** 13444, −1579 und 13659, −1441 ○
- **Bahnhof** 14268, −1524 (TLM), Museumsbahn. T. neu
- **Wiesholz:** sogenanntes Schloss 15374, −1646 und Wallfahrtskapelle 15346, −1770 ○
- **Schüppel-Eiche**, rund 650 Jahre alt (ramsen.ch). Lage genau offen. neu

### Rüdlingen
- **Gasthof Rebstock** Dorfstrasse 18 −4226, 13050, KGS 14416: weisse Fassade mit blaugrauem, dichtem Fachwerk, Freitreppe, Dachgauben. f. neu
- **s'Chruslihuus** Haselgass 23 −4136, 13050, KGS 14412: Fachwerkwand als Gruss vom Rhein her (NP). T. neu
- **Wirtschaft zur Stube** −4249, 13315, KGS 14407, NP. T. neu
- **Rheinbrücke nach Flaach**: lange, flache helle Balkenbrücke. f. Prüfen, ob sie im Spiel schon so aussieht
- **Haus am Graben** im Weiler Steinenkreuz −4906, 12834, KGS 14424, grosser Fachwerkbau an der Kreuzung (NP). T. neu

### Schaffhausen, mit Hemmental, Herblingen, Buchthalen
Stadt: Wahrzeichen stehen in `ziele.js` und `BAUWERKE.md`. Lohnende Ergänzungen:
- **Tellenbrunnen** Vordergasse 454, −23, KGS 4429, und **Platzbrunnen** 304, −195, KGS 4424. Aussehen hier nicht geprüft. neu
- **Arbeitersiedlung Bocksriet** 956, −1931, KGS 14508 · **Schweizersbild**, Felsdach 637, −3115, 26 m neben der Strasse, KGS 4388 (A). T. neu
- **Hemmental:** Dorfplatz mit Brunnen −3887, −4232, ältester Brunnen 1534 (NP); Leuenhof −3877, −4164, KGS 14530; Kirche −3959, −4309 ○. T
- **Herblingen:** Dorfbrunnen, Waschhaus mit Arrestlokal und Gasthaus Löwen mit Krüppelwalmdach Im Höfli, 2362, −3267 (NP); Kirche 2259, −3200 ○. T
- **GVS-Lagerhaus** Gennersbrunnerstrasse 60, 1964, prägt das Herblingertal (NP). Lage genau offen. neu

### Schleitheim
- **Brauerei, Gmaandhus, Dorfbach** (Rang 7) und **Villa Aida** (Rang 9). neu
- **Kelhof/Wagnerhus** Adlerstrasse 23 −11064, −5703, KGS 14285: Fachwerkhaus, 1993 renoviert (NP). T. neu
- **Thermenmuseum Iuliomagus** −11382, −4835 (TLM), KGS 4437 (A): kantiger Bau mit leuchtend blauer Metallhülle, innen die Hypokaustpfeiler; das alte Bild zeigt noch eine helle Hülle. f. neu
- **Gipsmuseum Oberwiesen** −12844, −5677, KGS 10894: niedriger weisser Riegel mit grünen Klappläden, davor Lore mit Gipsbrocken; Stolleneingang −12851, −5664 (TLM). f. neu
- **Kirche** −10784, −5784 ◐ · **Zollgebäude Schweizerhof** −13095, −5644, KGS 14280. T

### Siblingen
- **Gemeindehaus** Hauptstrasse 46 −8258, −1906, KGS 4445. T. neu
- **Bahnhof** der früheren Strassenbahn −8511, −1939, KGS 14293. T. neu
- **Alte Mühle** −8422, −1837, KGS 10895. T. neu
- **Strassenbild**: lange Hofzeilen und Fachwerkscheunen dicht an der kurvigen Hauptstrasse. f
- **Randenturm** ✔ · **Randenhaus** −6979, −3659 (TLM), Gasthaus auf dem Randen. T. neu · **Kirche** −8402, −1897 ○

### Stein am Rhein, mit Burg
In `ziele.js`: Rathausplatz, Untertor, Obertor, Kloster, Schifflände, Kirche Burg, Insel Werd, Hohenklingen.
- **Marktbrunnen** (Rang 2). neu
- **Rathausplatz**, je mit Amtsfotos in `/home/claude/kgs/bild`: Rathaus 17242, 3798, Weisser Adler 17252, 3782, Roter Ochsen 17218, 3794, Vordere Krone 17222, 3800, dazu Hirschen 17230, 3810, Sonne 17211, 3784
- **Haus zum Lindwurm** Understadt 18 17140, 3657, Museum, KGS 4450 (A)
- **Bürgerasyl** 17296, 3738, KGS 10161, Tourist-Information (WP) · **Obere Mühle** 17484, 3511, KGS 14337 · **Hexenturm** 17031, 3675 (TLM)
- **Schützenlinde** Rietstrasse 23, rund 400 Jahre (WP). Lage genau offen. neu
Vertieftes Stein-Blatt liegt bei den Stein-Aufträgen, hier nur der Abgleich.

### Stetten
- **Schloss Herblingen** 2209, −4223 ○, liegt auf Gemeindegebiet **Stetten**
- **Gemeindezentrum** Brämlenstrasse 2, 1995, −4763 (Adressregister). T. neu
- **Dorfkern auf der Anhöhe** um 2182, −4700 mit Weitsicht (WP, stetten.ch). T
- Ausser dem Schloss kein A- oder B-Objekt. Dorfbrunnen nicht belegt.

### Thayngen, mit Barzheim, Bibern, Hofen, Altdorf, Opfertshofen
- **Adler, Hirzen, Knorr, Kesslerloch** (Ränge 6, 8, 12, 13). neu
- **Kirchplatz**: Brunnensäule mit Wetterfähnchen vor rot-weissem Fachwerk, wohl **Haus Sternen** 5944, −5844, KGS 4474. f. neu
- **Schloss Oberhof** 6103, −5942 ○ · **Haus Rebstock** 6004, −5856, KGS 4473 (A) · **Kirche** 5930, −5799 ○ · **Weier** 5451, −4550: UNESCO-Fundstelle, sichtbar nur Wiese (WP)
- **Bibern:** Mühle von 1732 an der Dorfstrasse 3294, −8600; Schreibmaschinen-Museum im alten Schulhaus 3300, −8586 (Adressen, NP). T. neu
- **Hofen:** Holländerhaus, barockes Herrenhaus von 1687, Oberhof 22, **3218, −9625** (Adressregister), KGS 4332, NP; Dorfbrunnen Erwin-Bührer-Platz. T. neu
- **Altdorf:** acht Riegelhäuser auf einen Blick, Schlüsselhof 1689, altes Schulhaus 2014, −9785, NP. T. neu
- **Opfertshofen:** Kirche 2236, −9081 ○, 1639/40; Pfarrhaus 2228, −9054; Reiatstube 2212, −9191, NP. T
- **Barzheim:** Kirche mit Schulhaus unter einem Dach 6688, −7293, KGS 14774; zwei Zollhäuser, NP. T. neu

### Trasadingen
- **Davidbrunnen** (Rang 15). neu
- **Haus Krone** −15025, 3267, KGS 14532. T. neu
- **Transformatorenstation** −14837, 3323, KGS 14534 · **Pumpenhaus beim Bahnhof** im Heimatstil, 1920/21 (NP). T. neu
- **Kirche** −14983, 3330 ○ · **Weinlehrpfad** mit 22 Tafeln (WP), Lage offen

### Wilchingen, mit Osterfingen
- **Bahnhof, Bergtrotte, Bad Osterfingen** (Ränge 4, 5, 10). neu
- **Altes Schulhaus / Ortsmuseum** −12174, 3313, KGS 4481 · **Haus Rebstock** −12119, 3362, KGS 4480 · **Goldener Löwen** Haartelstrasse 2 −11909, 3296, KGS 14389, dreigeschossig mit steinernen Stützpfeilern (NP). T. neu
- **Zehntenhuus** am Westende der Hauptstrasse −12523, 3293, KGS 14385. T. neu
- **Osterfingen:** langes Zeilendorf im Rebtal (BLN); Zwillingshöfe Ochsen und Hirschen −10640, 3828, KGS 14396; Mühle −10758, 3888; Kirche −10445, 3807 ○. T
- **Kirche St. Othmar** im Rebhang −11980, 3130 ○ · **Radegg** −9259, 5040 fehlt
- **Wangental** (BLN 1110): offener Talboden mit Wiesen und Biotop zwischen steilen Waldhängen
- **Bohnerzgruben** auf Rossberg und Südranden, Geotopfläche um −7625, 4784: Mulden bis etwa 10 m Breite, teils mit Wasser, daneben Aushubhügel ([BLN 1110](https://data.geo.admin.ch/ch.bafu.bundesinventare-bln/objectsheets/2017revision/nr1110.pdf)). Einzelgruben aus dem Höhenmodell suchen. Bohnerzweg Osterfingen–Guntmadingen (parks.swiss)

## Widersprüche und Korrekturen
1. **Marktbrunnen Stein:** Eine Reiseseite (explorial) beschreibt den heiligen Georg zu Pferd. Alle angesehenen Fotos zeigen eine stehende Figur in Rüstung. Fotos gelten; Name der Figur und Baujahr 1601 offen.
2. **Felsenburg Buchberg:** steht in `BAUWERKE.md` unter «Burgen und Schlösser», ist aber eine frühere Wirtschaft (NP). Umhängen.
3. **Schloss Herblingen:** gehört zur Gemeinde Stetten, nicht zu Herblingen (KGS, NP).
4. **Holländerhaus Hofen (KGS 4332):** Die ausgelesene KGS-Lage 6048, −5928 liegt in Thayngen, die Adresse Oberhof 22 in Hofen bei 3218, −9625. Adressregister gilt.
5. **Ramsen Fortenbach 205 (KGS 14269):** N 1284184 passt nicht zu den Nachbarn mit N 1285143 und 1285161, vermutlich Zahlendreher.
6. **Bergtrotte:** GSK nennt ein Walmdach. Die Amtsfotos zeigen eine abgewalmte Seite und eine mit Fachwerkgiebel. 1584 übereinstimmend, NP ergänzt Erweiterung 1783.
7. **Abtscheune und Pfarrscheune Merishausen** sind zwei Bauten: Abtscheune (B) rund 2 km südlich im Tal, Pfarrscheune (A) bei der Kirche.
8. **Gemeindehaus Schleitheim:** KGS meint die Villa Aida (Gass 15). Das alte Gmaandhus am Gemeindehausplatz ist privat (NP). WP nennt für dieses den Wiederaufbau 1748, NP «über 400 Jahre».
9. **Kirche Wilchingen:** WP 1515 mit Erweiterung 1588, NP Neubau 1676. **Dorfkirche Hallau:** WP älter als die Bergkirche, NP im Wesentlichen 1753. An den Kirchen-Auftrag.
10. **Kirche Buchberg-Rüdlingen:** WP und NP stimmen beim Brand überein (Wiederaufbau 1973/74); sie steht bei WP unter Buchberg, im KGS unter Rüdlingen.
11. **Kraftwerk Wunderklingen:** 1895 (WP), 1896 (HLS). **Spitaltrotte:** 1604 (WP), 1603/04 (NP). Unerheblich.
12. **Säge Buch:** Jahr 1786 und Wasserrad nur aus einem Nutzerkommentar. HLS erwähnt keine Säge. Nicht als belegt übernehmen.
13. **Kesslerloch:** showcaves.com nennt ein einziges Portal, das Amtsfoto zeigt Licht durch eine zweite Öffnung.
14. **Trasadingen:** Davidbrunnen (WP) und Zschokke-Brunnen (NP) sind derselbe.
15. **Beringen:** NP führt bei «Haus im Egg» die Beschreibung des Kellerhofs, wohl ein Versehen der Seite.

## Lücken
- **schaffhauserland.ch** war nicht abrufbar (robots.txt nicht lesbar), auch nicht die Seite zu Stein. **buettenhardt.ch** ebenso. Die Museumsliste von naturpark-schaffhausen.ch lieferte einen Fehler.
- **ISOS-Texte:** nur Liste und Lage über geo.admin.ch. Die Ortsbildblätter sind gescannt; das Blatt Oberhallau wurde versucht und war ohne Texterkennung nicht auswertbar.
- **Gemeindeseiten:** nicht aufgerufen wurden Beringen, Buchberg, Gächlingen, Hallau, Löhningen, Neuhausen, Neunkirch, Oberhallau, Rüdlingen, Schaffhausen, Schleitheim, Thayngen, Trasadingen, Wilchingen; dort trugen WP, KGS und NP (ohne Neuhausen). Die Startseiten von Bargen, Merishausen, Siblingen, Hemishofen, Dörflingen, Stetten und Stein enthielten keine Angaben zu Bauten.
- **Wikipedia:** alle Gemeindeartikel ausser der Stadt Schaffhausen gelesen, dazu Osterfingen; «Liste der Kulturgüter» nur für Wilchingen und Schleitheim geöffnet, sonst durch die amtliche KGS-Liste ersetzt. Wikipedia-Artikel der übrigen Ortsteile nicht gelesen.
- Alle mit **T** bezeichneten Bauten brauchen vor dem Bau Fotos. Von Beggingen, Büttenhardt und Stetten wurde kein brauchbares Bild gefunden oder gesucht.
