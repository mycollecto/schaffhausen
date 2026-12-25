# Stein am Rhein: Steckbriefe der Altstadt

Stand 25.12.2026. Vorlage für `fassaden.js`, `malerei_stein.js`, `gassen_stein.js`. Fotos wurden nur angesehen, nichts davon steckt im Spiel.

## Quellen
- **[GWR]** Gebäude- und Wohnungsregister (BFS), Koordinate je Hausnummer, über api3.geo.admin.ch, Ebene `ch.bfs.gebaeude_wohnungs_register`.
- **[3D]** swissBUILDINGS3D (© swisstopo), `data/b_2706_1279.bgz`: Hauswände, Traufhöhen, Dachneigung.
- **[Luft]** SWISSIMAGE 10 cm, 2022, Kachel 2706-1279 (© swisstopo): Lage Marktbrunnen, Rathausdach, Hexenturm.
- **[KGS]** Kulturgüterinventar des Bundes, Fotos zu 4449, 4450, 4451, 4454, 4455, 4457, 10162; Kurztexte der GSK als PDF: `https://api3.geo.admin.ch/featureattachments/ch.babs.kulturgueter/PDF/kgs_04451_gsk-d.pdf` (ebenso 04454, 04455, 10162; zu 04457 gibt es keines).
- **[Stadt]** Stadt Stein am Rhein, «Sanierung Rathausfassade», 3.10.2014 (steinamrhein.ch, assets/1235).
- **[Tour]** Schaffhauserland Tourismus, «Mission Mittelalter» (tourismus.steinamrhein.ch).
- **[Spec]** swiss-spectator.ch, «Town hall Stein am Rhein».
- **[Wiki]** de.wikipedia.org, Stein am Rhein und Alois Carigiet; en.wikipedia.org, Carl von Häberlin.
- **[Foto]** über die Bildersuche angesehen: Frontalaufnahmen von bodenseefotografie.de, lasourisglobe-trotteuse.fr, schwarzwald-bodensee-urlaub.de, alamy, tripadvisor, whichmuseum.de, iht-ing.ch, 360cities.net, hiltrup.eu.

## Zuordnung Hausnummer zu Hauswand
Der Registerpunkt jeder Nummer liegt 0,6 bis 1,0 m hinter der Mitte genau einer Hauswand [GWR, 3D]; die Reihenfolge der Häuser auf den Fotos stimmt damit überein. `tools/prep_platz_stein.py` rechnet das nach und bricht ab, wenn ein Punkt nicht passt.

**Berichtigung zum Auftrag:** Alois Carigiet hat nicht das Schwarze Horn, sondern den **Adler (Rathausplatz 2)** bemalt, 1956 [Wiki, Tour, Foto]. Das Schwarze Horn (Rathausplatz 17) zeigt den Einzug von Johann Rudolf Schmid von Schwarzenhorn 1664 [Tour].

## Künstler und Schutzfrist (70 Jahre nach dem Tod)
| Haus | Künstler, Jahr | Folge |
|---|---|---|
| Weisser Adler | vermutlich Thomas Schmid, um 1520–25 [KGS] | frei, Bildzonen nachgezeichnet |
| Roter Ochsen | Andreas Schmucker, 1615 [KGS] | frei, nachgezeichnet |
| Vordere Krone | unbekannt, 1734, Restaurierung 1900 [KGS] | frei, nachgezeichnet |
| Rathaus, Platzseite | Carl von Häberlin (1832–1911) [Spec, Wiki] | frei; dennoch nur Menschenmenge und Nachtszene als eigene Zeichnung |
| Rathaus, Seiten | Christian Schmidt, um 1900 [Stadt, Spec], **Todesjahr nicht gefunden** | nur Bogenfelder, Säulen, Umrisse |
| Adler | Alois Carigiet (1902–1985), 1956 [Wiki] | geschützt: nur Feldraster und Farbklang, keine Motive |
| Sonne | 1900 [Wiki], Künstler nicht belegt | nur Farbflächen und Umrisse |
| Steinerner Trauben, Hirschen, Schwarzes Horn, Nr. 5, Obere Stube, Bürgerasyl, Oberstadt 4 | nicht belegt | nur Farbflächen und Umrisse |

## Rathausplatz, Südseite von Ost nach West
Breite und Traufe aus [3D]; Rest aus [Foto] und [KGS]. OG = Obergeschoss.
| Nr. | Haus | Breite / Traufe m | Merkmale |
|---|---|---|---|
| 1 | Rathaus (1539–42, Fachwerk 1745, heutige Form 1899 [Spec]) | 14,7 / 14 | Erdgeschoss Haustein, 2+3+2 Rundbogenöffnungen; 1. OG zwei Historienbilder, Steinerker in der Mitte; 2. OG rotes Fachwerk, 7 Fenster, dunkle Läden, Andreaskreuze; Zwerchhaus mit 3 Fenstern; geschweiftes Walmdach; roter Dachreiter mit blauer Uhr |
| 3 | Hirschen | 8,0 / 12,5 | graugrüner Putz, weisse Aufsätze mit grünem Blattwerk, weisser Hirsch, Holzerker rechts mit grüner Haube |
| 5 | Name offen (vermutlich Hintere Krone) | 5,1 / 12,1 | Ockerputz, geschweifte Rahmen, blaugrauer Holzerker links mit Relieffeldern, Kupferhaube |
| 7 | Vordere Krone | 7,2 / 13,4, First 20 | Giebel, oben 3 Zonen rotes Fachwerk, weit vorstehendes Dach mit Streben und Haube; roter Putz, graue Schweifwerke, Krone; roter Erker 1707 links |
| 9 | Roter Ochsen | 6,7 / 11,8 | Steinerker 1615 links mit Wappen und spitzem Kupferdach; unten Melancholie, Weisheit, Marcus Curtius; Mitte Lucretia, Fortuna, Judith; oben David und Goliath, roter Stier, kluge und törichte Jungfrauen; gestaffelte Fenster 2-3-2 |
| 11 | Steinerner Trauben | 7,1 / 13,4 | 3 Doppelfenster je Geschoss, Kastenerker, ockerfarbenes Blattband, Traubenträger, drei Rundbögen, drei rote Lukarnen |
| 13 | Sonne | 7,3 / 13,9 | braunroter Holzerker links, Bildband mit Alexander, Diogenes und Sonne, oben braungraues Fachwerk mit grünen Läden |
| 15 | Name offen | 7,0 / 10,4 | rosa Putz, 3 Achsen, Rundbilder, grüne Girlanden, flacher Giebel |
| 17 | Schwarzes Horn | 10,4 / 15,6 | zwei Geschosse violettbraunes Fachwerk, verzierte grüne Läden, ockerfarbenes Bildband mit Festzug, Ovalfelder |
| 19 | Name offen | 8,1 / 9,6 | violettbraunes Fachwerk mit Krüppelwalm, heller Putz mit aufrechtem Löwen |
| 21, 23, 25 | Namen offen | 5,4 / 10,1 / 7,5 | helllila mit drei Bögen; bemalte graubraune Front mit Fachwerk oben (Thema offen); gelber Giebel mit grünen Läden |

## Rathausplatz, Nordseite von West nach Ost
| Nr. | Haus | Breite / Traufe m | Merkmale |
|---|---|---|---|
| 10 | Name offen | 8,8 / 9,7 | graugrünes Fachwerk, rote Läden mit hellem Feld; Achsen aus Schrägansicht geschätzt |
| 8 | Name offen | 8,6 / 10,1 | weiss, oben rotes Fachwerk, Blumenkästen |
| 6 | Name offen | 6,9 / 9,8 | gelbbeige, 3 Achsen, rote Läden, drei spitze Lukarnen |
| 4 | Name offen | 13,8 / 11,3 | heller Putz, 5 Achsen, grüne Läden, graue Zierfelder; Treppengiebel der Brandmauer zu Nr. 2 |
| 2 | Adler | 8,5 / 11,7 | Fensterreihen 5-3-3, lilagraues Feldraster |
| Oberstadt 1 | Weisser Adler | 6,8 / 11,5 | Fenster 3-2-2; von unten: Lust und Söldner mit Dirne; drei Szenen um die Treueprobe (Decameron, Pauli) mit weissem Adler; Klugheit, Eintracht, Schuss auf den toten Vater, Venus; Gerechtigkeit, Weisheit, Fortuna, Amor |

Nicht belegt und darum weiter gewöhnliche Fronten: Rathausplatz 12, 14, 16, 18, 27–33.

## Marktbrunnen
E 2'706'712.0 / N 1'279'727.8 [Luft]. Achteckiges Steinbecken (rund 5,4 m) auf Trittstufe, rote kannelierte Säule mit vergoldetem Kapitell, dunkler gerüsteter Mann mit Spiess und Schild [Foto]. Baujahr und Name der Figur offen.

## Understadt und Oberstadt
Farben, Fachwerk, Läden und Erker nach Strassenfotos; Reihenfolge über Breite und Traufe aus [3D] mit den Nummern verbunden. **Sicher:** Understadt 4, 6, 8, 10, 12, 18 (Lindwurm, [KGS], frontal), 24, 26, 28, Haus am Untertor (Fronhofgass 1), 13, 15, 23; Oberstadt 3 (Bürgerasyl), 4, 5, 7 (Obere Stube, frontal), 10. **Aus Schrägansicht, Achsen geschätzt:** Understadt 1, 3, 5, 7, 14, 16, 17, 19, 21, 25, 27, Haus zur Brodlaube; Oberstadt 6/8, 9, 12. **Nur Farbe, sonst offen:** Understadt 9, 11, 20, 22. Oberstadt 11–17 nicht belegt, bleiben gewöhnliche Fronten.

**Bärengass 7, Neubu** [KGS 4449]: langer heller Bau, zwei Reihen Fenster mit roten Läden, Sandsteinportal mit gesprengtem Giebel und Wappen, rotes Rundbogentor. Zahl der Achsen (8) aus der Schrägansicht geschätzt.

## Tore und Türme
- **Untertor** [KGS 10162, Foto]: stadtseitig dunkelbraunes Fachwerk, rot-blaue Uhr, spitzer Dachreiter mit Fahne; feldseitig Putz, Eckquader, Treppengiebel. 1945 zerstört und neu gebaut [Tour].
- **Obertor** = Brodlaubegass 14 [GWR, Foto]: stadtseitig rotbraunes Fachwerk mit fünf geschlossenen Läden und Bretterfeldern; feldseitig Putz mit gemaltem Doppeladler, Treppengiebel an beiden Seiten.
- **Hexenturm / Diebsturm** [KGS, Luft]: E 2'706'531 / N 1'279'827, Bruchstein, Eckquader, ziegelrotes Zeltdach.

## Offen
Lebensdaten von Christian Schmidt; Künstler und Jahr der Bemalung an Nr. 3, 5, 11, 13, 15, 17, 23; Hausnamen ohne Eintrag; Beschläge, Wirtshausschilder; Schleppgaube auf Nr. 8.
