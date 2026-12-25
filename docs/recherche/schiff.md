# Schifffahrt: Kursschiff bis Stein am Rhein und Boote am Rheinfall
Recherche, Stand 25.12.2026. Es wurde kein Programmcode geändert. **[M]** = aus Geodaten gemessen, **[Q]** = Quelle, **[F]** = auf Fotos angesehen (Bildersuche, kleine Vorschaubilder), **[V]** = eigener Vorschlag, **offen** = nicht belegt.
Umrechnung: x = E − 2689500, z = 1283500 − N, y = Höhe − 380. Links und rechts gelten immer in Fahrtrichtung **flussaufwärts**.

## 1. Kursschiff
### 1.1 Haltestellen
Lage: swissTLM3D 2026, Ebene tlm_oev_haltestelle [M]. Zeiten: docs/PLAN.md. Fahrlinie: Abschnitt 1.2.

| Halt | LV95 | Spiel x / z | Ufer | Zeit | m ab Start | Steg |
|---|---|---|---|---|---|---|
| Schaffhausen, Schifflände | 2690265.6 / 1283432.5 | 765.6 / 67.5 | links (CH) | 9.10 | 0 | Kein Steg: Das Schiff liegt längs an der Ufermauer vor dem Güterhof [M, Luftbild]. Dunkle Holzpfähle an einer Anlegestelle der URh [F], Ort des Fotos nicht gesichert. |
| Büsingen (auf Verlangen) | 2694178.4 / 1283503.9 | 4678.4 / -3.9 | links (D) | 9.38 | 4679 | Gerader schmaler Steg vom Ufer hinaus mit kleiner Plattform am Ende [M, Luftbild]; darum herum dicke Holzpfähle, kleines Häuschen [F]. |
| Diessenhofen/Gailingen | 2698327.9 / 1283027.0 | 8827.9 / 473.0 | rechts (CH) | 10.10 | 9111 | Gepflasterter Uferplatz mit Mauer und gestutzten Bäumen, dunkle Holzpfähle und Stahlträger im Wasser, helle Metallrampe mit Geländer [F]. |
| Stein am Rhein, Schifflände | 2706521.2 / 1279764.5 | 17021.2 / 3735.5 | links (CH) | 11.15 | 18786 | Metallsteg längs der Ufermauer, je rund 34 m nach beiden Seiten, von (16996.8 / 3711.4) bis (17045.9 / 3759.4), kurzer Zugang (17025 / 3731.7) [M]. Runde graue Stahlpfähle, Gitterrampe mit Geländer, hoher Rahmen aus Stahl am Platz [F]. |

- **Gailingen hat keinen eigenen Halt.** Der Fahrplan führt «Diessenhofen / Gailingen» als einen Halt ([URh 2026](https://www.bodensee.eu/b2b/trade/2026/en/urh_season2026_en.pdf)); swissTLM3D kennt dort nur Diessenhofen. Gailingen erreicht man zu Fuss über die Holzbrücke.
- **Hemishofen ist kein Halt.** docs/PLAN.md nennt es in der Aufzählung der Stationen, in den Fahrplanzeiten fehlt es, und swissTLM3D hat dort keine Schiffshaltestelle.
- Zusätzlich gibt es die Fähre Paradies–Büsingen: 2692768 / 1282354 nach 2692700 / 1282491, 152 m [M]. Sie quert die Kurslinie.

### 1.2 Fahrlinie
18786 m, ganz im Wasser, Punkte ausser an den Halten und den Brücken möglichst flussmittig [M]. In echt 2 h 05, im Mittel rund 9 km/h. Catmull-Rom wie in `schiff.js`; nach dem Glätten Uferabstand nochmals prüfen.

```
[775,76] [792,98] [830,112] [994,138] [1202,234] [1498,438] [1882,802] [2322,1062] [2834,1182] [3110,1150] [3574,894] [3846,622] [3982,530] [4134,374] [4266,130] [4400,40] [4560,32] [4676,20] [4790,75] [5118,226] [5310,342] [5550,550] [5802,634] [6274,618] [6438,550] [6710,386] [6926,302] [7194,246] [7466,226] [7766,222] [7962,266] [8310,394] [8634,430] [8826,452] [8930,436] [9018,431.3] [9110,438] [9574,590] [10150,886] [10454,1130] [10570,1306] [10778,1494] [11118,1670] [11530,1938] [11782,2054] [11926,2106] [12102,2146] [12262,2150] [12518,2074] [12626,2010] [12806,1838] [12910,1770] [13090,1758] [13358,1910] [13478,1910] [13826,1786] [13978,1786] [14430,1946] [14730,2102] [14962,2130] [15180,2280] [15290,2366] [15327,2390] [15440,2470] [15646,2630] [15706,2754] [15746,3038] [15818,3186] [15906,3274] [16094,3342] [16406,3410] [16526,3494] [16786,3586] [16930,3680] [17014,3743]
```

- **Offen: die echte Fahrrinne.** Es gibt hier keine Tiefendaten. Die Linie ist eine Annahme, kein belegter Schiffsweg. Zwischen Stein und Diessenhofen ist sie heikel: 2022 stand der Verkehr dort wegen Niedrigwassers etwa drei Viertel der Saison still ([SRF](https://www.srf.ch/news/schweiz/schifffahrt-im-wandel-warum-die-rheinschiffe-nicht-schneller-elektrifiziert-werden)).
- **Wiffen:** Pfähle mit grün-weisser Tafel stehen zwischen Stein und Schaffhausen; Grün zeigt zur Fahrrinne ([Wikipedia](https://de.wikipedia.org/wiki/Wiffe)). Lage der einzelnen Wiffen: offen, also nicht setzen, bis sie im Luftbild gezählt sind.
- Wasserhöhe im Spiel (`water.bgz`): Schaffhausen 10.6, Büsingen 11.7, Diessenhofen 12.4, Hemishofen 14.8, Stein 15.6. Das Schiff muss den Spiegel laufend abfragen.

### 1.3 Brücken
| Brücke | Lage | Öffnungen | Folge für die Fahrt |
|---|---|---|---|
| Strasse Schaffhausen–Feuerthalen | 2690221 / 1283357 | | liegt unterhalb der Anlegestelle, wird **nicht** durchfahren |
| Bahn Feuerthalen | 2690461 / 1283370 | offen | Gleis auf 408.5 m, rund 18 m über dem Wasser [M]. Pfeiler im Spiel vor dem Bau ansehen |
| Holzbrücke Diessenhofen | 2698517 / 1283067 | fünf Felder; `diessenhofen.js`: 17.5 / 17.6 / 17.2 / 15.2 / 16.2 m | Linie durch das mittlere Feld (9018 / 431.3), Pfahlreihen bei z 439.4 und 423.2. Schiff 9.4 m breit: rund 4 m Luft je Seite. Dass die Schiffe das mittlere Feld nehmen, ist **offen**. |
| Bahn Hemishofen | 2704806 / 1281167 | 57 / 70 / 70 / 57 m ([Wikipedia](https://de.wikipedia.org/wiki/Eisenbahnbrücke_Hemishofen)) | Pfeiler (15335/2271), (15305/2335), (15276/2398); Luftbild und `stein.js` stimmen überein. Linie zwischen mittlerem und südlichem Pfeiler |
| Strasse Hemishofen | 2704844 / 1281144 | 67 / 75 / 75 / 71 / 57 m ([Wikipedia](https://de.wikipedia.org/wiki/Rheinbrücke_Hemishofen)) | **Fehler im Spiel:** `world.json` hat neun Pfeiler alle 36.6 m, in echt sind es vier. Errechnet: (15376/2288), (15344/2356), (15311/2423), (15277/2485), auf einige Meter genau. Vor der Schifffahrt berichtigen |
| Stein am Rhein | 2706692 / 1279582 | | liegt oberhalb der Anlegestelle, wird erst für den Untersee gebraucht |

Bei Hochwasser werden Steuerhausdach und Sonnendach für die Holzbrücke abgesenkt; das können alle Schiffe ausser der Konstanz ([Wikipedia](https://de.wikipedia.org/wiki/Munot_(Schiff,_1998))).

### 1.4 Schiffe
| Schiff | Baujahr | Länge × Breite | Plätze | Aussehen [F] |
|---|---|---|---|---|
| Munot | 1998 | 49.9 × 9.4 m | 335 | runder Bug, flaches Steuerhaus mit schrägen Scheiben, Saal hinten mit grossen Fenstern, offenes Deck darüber mit Sonnendach |
| Schaffhausen | 1970 | 50.0 × 9.3 m | 373 | hoher spitzer Bug, offenes Vordeck |
| Thurgau | 1965 | 47.1 × 9.3 m | 394 (Wikipedia 373) | eckiges Steuerhaus vorn, Sonnendach dahinter |
| Arenenberg | 1983 | 46.8 × 9.3 m | 350 | ähnlich Thurgau |
| Stein am Rhein | 1956 | 38.55 × 8.2 m | 234 | niedriger und schlanker, Fensterreihe im Vorschiff, Steuerhaus dahinter |
| Konstanz | 1925 | 22.65 × 4.5 m | 54 | klein, Bullaugen vorn, Fensterreihe hinten; fährt nur an rund 35 Tagen, Ausflug und Charter |

Allen gemeinsam [F]: weisser Rumpf und Aufbau, roter Streifen am Rumpf, Name in Gold am Bug, grünes Zeichen am Mast. Die grossen Schiffe haben Haupt- und Oberdeck. Emblem und Wappen am Schiff weglassen; ob der Schiffsname erlaubt ist, muss der Auftraggeber klären.
Quellen: Schiffspläne der URh [Schaffhausen](https://urh.ch/images/pdfs/schiffsplaene/URh_Flyer_A5_2020_MS_Schaffhausen_Web.pdf), [Thurgau](https://urh.ch/images/pdfs/schiffsplaene/URh_Flyer_A5_2020_MS_Thurgau_Web.pdf), [Stein am Rhein](https://urh.ch/images/pdfs/schiffsplaene/URh_Flyer_A5_2020_MS_Stein_am_Rhein_Web.pdf), [Konstanz](https://urh.ch/images/pdfs/schiffsplaene/URh_Flyer_A5_2020_MS_Konstanz_Web.pdf); Wikipedia [Munot](https://de.wikipedia.org/wiki/Munot_(Schiff,_1998)), [Arenenberg](https://de.wikipedia.org/wiki/Arenenberg_(Schiff,_1983)), [Konstanz](https://de.wikipedia.org/wiki/Konstanz_(Schiff,_1925)). Höchsttempo 27 km/h (Schaffhausen, Stein am Rhein). Höhe über Wasser: offen.
**Vorschlag [V]:** zuerst nur die Munot bauen (Heimathafen Schaffhausen, am besten auf Fotos belegt).

### 1.5 Wegpunkte
«m» = Strecke ab Schaffhausen, «Abstand» = zur Fahrlinie. Lage aus swissTLM3D oder den Zielen im Spiel [M].

| m | Ort | LV95 | Spiel x / z | Seite | Abstand | Satz | Quelle |
|---|---|---|---|---|---|---|---|
| 0 | Munot | 2689930 / 1283680 | 430 / -180 | achtern links | 430 m | Die Rundfestung über der Stadt entstand zwischen 1564 und 1589. | https://de.wikipedia.org/wiki/Munot |
| 2848 | Klostergut Paradies | 2692811 / 1282361 | 3311 / 1139 | rechts (CH) | 87 m | Im früheren Klarissenkloster ist heute die Eisenbibliothek; seit 1918 gehört das Gut der Georg Fischer AG. | https://de.wikipedia.org/wiki/Kloster_Paradies_(Schweiz) |
| 4679 | Büsingen | 2694178 / 1283504 | 4678 / -4 | links (D) | 24 m | Büsingen ist die einzige deutsche Gemeinde, die ganz von der Schweiz umgeben ist. | https://de.wikipedia.org/wiki/Büsingen_am_Hochrhein |
| 4894 | Schaaren | 2694314 / 1283267 | 4814 / 233 | rechts (CH) | 133 m | Im Schaaren gibt es noch alte Rheinläufe und grosse Auenwälder. | https://data.geo.admin.ch/ch.bafu.bundesinventare-bln/objectsheets/2017revision/nr1411.pdf |
| 5181 | Bergkirche Büsingen | 2694983 / 1283850 | 5483 / -350 | links (D) | 682 m | Die Bergkirche St. Michael auf dem Hügel östlich des Dorfs stammt aus dem 11. Jahrhundert. | https://de.wikipedia.org/wiki/Büsingen_am_Hochrhein |
| 8253 | St. Katharinental | 2697440 / 1283080 | 7940 / 420 | rechts (CH) | 152 m | Die barocke Anlage des früheren Dominikanerinnenklosters wurde 1715 bis 1718 gebaut; heute ist sie eine Klinik. | https://de.wikipedia.org/wiki/Kloster_St._Katharinental |
| 9303 | Holzbrücke Diessenhofen | 2698517 / 1283067 | 9017 / 433 | voraus | 2 m | Die gedeckte Holzbrücke von 1816 ist 85 Meter lang; bei Hochwasser senken die Schiffe das Dach des Steuerhauses. | https://map.geo.tg.ch/apps/denkmaldatenbank/services/Bauwerk/createAndOutputPDF?id=396041 und https://de.wikipedia.org/wiki/Munot_(Schiff,_1998) |
| 9397 | Gailingen | 2698650 / 1283440 | 9150 / 60 | links (D) | 380 m | Um 1850 war rund die Hälfte der Einwohner von Gailingen jüdisch; daran erinnert heute ein Museum. | https://de.wikipedia.org/wiki/Gailingen_am_Hochrhein |
| 14005 | Bibermühle | 2702594 / 1281916 | 13094 / 1584 | links (CH) | 174 m | Bei der Bibermühle mündet die Biber in den Rhein; das Hofgut ist ein spätgotischer Bau. | https://en.wikipedia.org/wiki/Biber_(Rhine) und BLN 1411 (oben) |
| 16402 | Hemishofen, Bahnbrücke | 2704806 / 1281167 | 15306 / 2333 | voraus | 36 m | Die 254 Meter lange Eisenbrücke der Nationalbahn wurde 1875 eröffnet. | https://de.wikipedia.org/wiki/Eisenbahnbrücke_Hemishofen |
| 16450 | Hemishofen, Strassenbrücke | 2704844 / 1281144 | 15344 / 2356 | voraus | 38 m | (kein Hinweis nötig, folgt sofort; eröffnet 1980) | https://de.wikipedia.org/wiki/Rheinbrücke_Hemishofen |
| 18509 | Burg Hohenklingen | 2706660 / 1280530 | 17160 / 2970 | links (CH) | 721 m | Die Burg steht rund 200 Meter über Stein am Rhein; ihr Bau begann um 1200. | https://de.wikipedia.org/wiki/Burg_Hohenklingen |
| 18786 | Kloster St. Georgen | 2706790 / 1279640 | 17290 / 3860 | voraus links, hinter der Anlegestelle | 300 m | König Heinrich II. verlegte das Kloster 1007 vom Hohentwiel nach Stein am Rhein; heute ist es ein Museum. | https://hls-dhs-dss.ch/de/articles/011601 |

Die Sätze stützen sich meist auf Wikipedia. Vor dem Einbau je einmal mit der Gemeinde- oder Kantonsseite abgleichen.

### 1.6 Deutsches Ufer
Linkes Ufer entlang der Fahrlinie [M]: Schweiz bis m 2050, **Büsingen m 2050 bis 6900**, Dörflingen (CH) bis 7650, **Gailingen m 7650 bis 13450**, danach Schweiz (Ramsen, Hemishofen, Stein). Öhningen beginnt erst oberhalb von Stein und zählt zur Erweiterung.

| Abschnitt | Heute im Spiel |
|---|---|
| Büsingen | **nicht leer:** Häuser aus swissBUILDINGS3D in 2692_1282 bis 2695_1283, Gelände und Luftbild da. swissTLM3D deckt Büsingen ab (838 Grundrisse im 500-m-Streifen) |
| Gailingen, Brückenkopf | 55 Häuser von Hand aus dem Luftbild gezeichnet, **Höhen geschätzt** (`/home/claude/stein/gailingen.py`) |
| Gailingen, Rest | **leer:** keine Häuser, keine Strassen. Gelände und Luftbild sind vorhanden |

**Offene Daten Baden-Württemberg (LGL):**
| Daten | Adresse | Format |
|---|---|---|
| Portal | https://opengeodata.lgl-bw.de/ | Auswahl je Kachel |
| Gebäude LoD2 | über das Portal; genaues Dateimuster offen | CityGML im ZIP, 2 × 2 km |
| Gelände DGM1 | über das Portal; genaues Dateimuster offen | 1-m-Raster |
| Luftbild DOP20 | `https://opengeodata.lgl-bw.de/data/dop20/dop20rgb_32_<E>_<N>_2_bw.zip` | GeoTIFF, 2 × 2 km |

- Koordinaten EPSG:25832, müssten nach LV95 umgerechnet werden. Lizenz dl-de/by-2-0, Vermerk «Datenquelle: LGL, www.lgl-bw.de, dl-de/by-2-0», bei Bearbeitung mit Zusatz «Daten geändert». Quellen: [deukos](https://deukos.de/blog/lod2-gebaeudemodelle-deutschland), [mapterhorn](https://github.com/mapterhorn/mapterhorn/issues/394). Beide sind Drittquellen; die Lizenz vor Gebrauch im Portal selbst bestätigen.
- **Von hier nicht ladbar:** opengeodata.lgl-bw.de, www.lgl-bw.de und owsproxy.lgl-bw.de sind durch die Netzeinstellung gesperrt (403), ebenso Overpass und Geofabrik (OpenStreetMap). Nötig: Freigabe von `opengeodata.lgl-bw.de` oder ein Download durch den Auftraggeber.
- Gebraucht wird nur LoD2 für Gailingen, UTM32 rund E 479906–485765, N 5280228–5283310. Gelände und Luftbild kommen schon von swisstopo. Strassen fehlen dann weiterhin (LGL Basis-DLM oder OpenStreetMap).

**Stand 25.12.2026:** Der Auftraggeber hat `opengeodata.lgl-bw.de` freigegeben. Lizenz im Portal selbst gelesen: dl-de/by-2-0, Nennung «Datenquelle: LGL, www.lgl-bw.de, dl-de/by-2-0». Dateien: `https://opengeodata.lgl-bw.de/data/lod2/LoD2_32_<E ungerade>_<N gerade>_2_bw.zip`.
**Schiffsname (Auftraggeber): MS Rhy City.**

## 2. Rheinfall
### 2.1 Fahrten
Anbieter Rhyfall Mändli (Werner Mändli AG). Alle Fahrten ab Schlössli Wörth; ab Schloss Laufen zuerst mit der Fähre hinüber.

| Linie | Weg | Dauer |
|---|---|---|
| 1 gelb, [Felsenfahrt](https://rhyfall-maendli.ch/linienfahrten-und-erlebnisse/felsenfahrt/) | zum mittleren Felsen, aussteigen, hinaufsteigen, zurück | rund 30 min: 10 Fahrt, 20 auf dem Felsen |
| 2 rot, [Überfahrt](https://rhyfall-maendli.ch/linienfahrten-und-erlebnisse/rheinueberfahrt/) | Schlössli Wörth – Schloss Laufen | rund 5 min, etwa alle 15 min |
| 4 blau, [kleine Rundfahrt](https://rhyfall-maendli.ch/linienfahrten-und-erlebnisse/kleine-rundfahrt/) | linker Fall, Becken, am rechten Fall und Mittelfelsen vorbei, nochmals linker Fall, Hafen | 15 min |
| 5 pink, [Audio-Rundfahrt](https://rhyfall-maendli.ch/linienfahrten-und-erlebnisse/audioguide/) | erst rheinabwärts zur Nohlbrücke, dann zweimal in den linken Fall, dazwischen rechter Fall und Mittelfelsen | 30 min |

Linien 3 und 6: auf den gelesenen Seiten nicht erklärt, offen. «Linker» und «rechter» Fall sind Angaben des Anbieters; vermutlich in Fliessrichtung gemeint (links = Seite Laufen), nicht bestätigt.

### 2.2 Anleger und Wege
| Ort | LV95 | Spiel x / z | Beleg |
|---|---|---|---|
| Schlössli Wörth | 2688073.7 / 1281430.5 | -1426.3 / 2069.5 | swissTLM3D |
| Schloss Laufen | 2688252.7 / 1281345.6 | -1247.3 / 2154.4 | swissTLM3D; Steg aus Metall mit Geländer, Treppe am Hang [F] |
| Mittlerer Felsen, Steg am beckenseitigen Fuss | rund 2688309 / 1281490 | rund -1191 / 2010 | aus Höhenmodell geschätzt; zwei schmale Laufstege, das Boot fährt dazwischen [F] |
| Überfahrt | gerade Linie, 198 m | | swissTLM3D, eigene Fährlinie |

Genaue Fahrspuren von Linie 1, 4 und 5: nur der Ablauf ist belegt, die Kurven sind frei zu legen.

### 2.3 Boote [F]
Offene, lange, flache Boote mit Sitzreihen, flachem Sonnendach auf dünnen Stützen und Aussenbordmotoren am Heck, dazu eine Schweizer Fahne. Gesehen: Gelb mit schwarzem Muster (am Felsen), Blau (Rundfahrt), Pink (Audio), Rot, Grün-Weiss. Schriftzüge weglassen. **Länge, Breite und Platzzahl: offen.** Das Modell in `fall.js` misst 13 × 3.1 m, dafür fand ich keinen Beleg.

### 2.4 Der Fels
- Höchster Punkt im Oberflächenmodell 381.5 m bei 2688331.5 / 1281491 (Spiel -1168.5 / 2009, y 1.5), Becken rund 359 m, also **rund 22 m** [M]. Bewuchs oder Personen können darin stecken. Der zweite, kleinere Fels liegt bei 2688338.5 / 1281477.5; er ist nicht zugänglich.
- Der Anbieter nennt über 100 Stufen und rund 30 Höhenmeter. Die 30 m passen nicht zur Messung; im Spiel die Messung nehmen und keine Höhe anzeigen.
- Treppen schmal und steil ([dewiki](https://dewiki.de/Lexikon/Rheinfall)); oben kleine Plattform mit Geländer und Schweizer Fahne, Fels bewachsen [F]. 1984/85 wurde der Fels mit Spritzbeton gesichert ([SRF](https://www.srf.ch/news/schweiz/beobachtung-mit-neuer-methode-so-wird-die-standfestigkeit-des-rheinfallfelsens-gemessen)). Stufenzahl genau, Verlauf und Grösse der Plattform: offen.
- **Verwechslung vermeiden:** Die grosse Plattform mit Fahnenmast auf vielen Fotos liegt am Ufer unter Schloss Laufen, nicht auf dem Felsen.
- Aussicht: Der Anbieter wirbt mit einem Rundblick über den Fall. Belegt sichtbar sind Schloss Laufen, Becken und Schlössli Wörth.
- **Heute im Spiel** (`fall.js`, Zeile 33 bis 35): Fahne und Geländer stehen bei -1177 / 2007 / -2.6, also rund 9 m neben und 4 m unter dem gemessenen Gipfel; die Treppe hat 34 Stufen über 16 m. Beides neu bauen, wenn man hinaufsteigen soll.

## 3. Ablauf im Spiel [V]
1. **Einsteigen:** Am Steg halten, ein Knopf «Aufs Schiff». Das Auto bleibt stehen. Auf dem Schiff nur Name des nächsten Halts und ein Knopf.
2. **Kamera:** Standard ist der Platz auf dem Oberdeck in Fahrtrichtung, mit dem Finger drehbar; nach 4 s ohne Eingabe langsam zurück. Zweite Ansicht von aussen.
3. **Hinweise:** ein Satz aus 1.5, rund 200 m vor dem Ort, auf der Bildseite, auf der er liegt, 6 s lang. Nie zwei zugleich. Kein Kamerazwang.
4. **Tempo:** 7.5 m/s, das ist das echte Höchsttempo. Dauer ohne Abkürzen rund 10 / 10 / 22 min.
5. **Abkürzen:** Knopf «Weiter bis Diessenhofen»: kurze Blende, das Schiff steht 300 m vor dem nächsten Halt. Während der Blende die Kacheln laden. Kein Zeitraffer, das Nachladen käme am Handy nicht mit.
6. **Aussteigen:** An jedem Halt 20 s Zeit, sonst fährt das Schiff weiter. Danach zu Fuss. Offen für die Leitung: Steht das Auto am Halt bereit, oder fährt man zurück?
7. **Rheinfall:** Fähre als kürzeste Fahrt; kleine Rundfahrt im Spiel rund 2 min; Felsenfahrt mit Treppe zu Fuss und Ankunftsblick oben.
8. **Technik:** ein Schiffsnetz, Steuerung auf der Kurve, keine Physik. Das Schiff braucht `userData.nie = 1`. Die Bewahrungsliste in AGENTS.md («Schiffe nur bis zum Güterhof») bleibt erfüllt, weil die Linie oberhalb der Strassenbrücke beginnt.

## 4. Bauaufwand (grob, eigene Einschätzung)
| Teil | Aufwand |
|---|---|
| Linie, Einsteigen, Kamera, Hinweise, Abkürzen | mittel |
| MS Munot nach Foto | mittel |
| Vier Anleger | klein |
| Pfeiler der Strassenbrücke Hemishofen berichtigen | klein |
| Fähre und kleine Rundfahrt mit vorhandenen Booten | klein bis mittel |
| Felsen mit begehbarer Treppe | mittel bis gross; erst mehr Fotos der Treppe suchen |
| Gailingen mit LoD2 | mittel, wartet auf die Freigabe |

Empfohlene Reihenfolge: Hemishofer Pfeiler, Kursschiff mit Munot, Fähre und Rundfahrt, Felsen, Gailingen.

## 5. Offen
Echte Fahrrinne und Wiffen · Feld der Holzbrücke, das die Schiffe nehmen · Pfeiler der Bahnbrücke Feuerthalen · Schiffshöhen · Masse der Rheinfallboote · Linien 3 und 6 · Treppenverlauf auf dem Felsen · Anleger nur auf kleinen Vorschaubildern angesehen · Erlaubnis für Schiffsnamen
