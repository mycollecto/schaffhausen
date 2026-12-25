# Kirchen und Kapellen: Steckbriefe nach Fotos

Stand 25.12.2026. Reine Recherche, noch nichts gebaut. Alle Höhen in Metern über dem mittleren Boden (`bo`), wie in `tools/kirchen_vorlage.py`.

**Wie gemessen:** Wände, Traufen, Giebel und Turmspitze stammen aus den Spieldaten (swissBUILDINGS3D, wie `prep_kirchen.py messen`). Öffnungen, Uhren und Gesimse sind auf Fotos im Verhältnis zu diesen bekannten Höhen abgelesen: Genauigkeit rund ±0,5 m, bei steilem Blick von unten ±1 m. Farben sind vom Foto geschätzt, nicht gemessen.
**Fotos:** angesehen als Vorschaubilder der Bildersuche (die Adresse nennt die Seite, auf der das Bild steht) und als Bilder des Kulturgüterinventars (`data.geo.admin.ch`). Nichts davon ist gespeichert oder übernommen.

**Kürzel wie in der Vorlage:** `s` Schallöffnung · `u` Uhr · `f` Fenster Rundbogen · `m` Fenster zweiteilig mit Masswerk · `o` Rundfenster · `l` Lichtschlitz · `b` Gesimsband · `q` Eckquader · `G` Giebel · `t` Tür · `V` Vordach · `P` Portal. Angabe `u/w y1–y2 b` heisst: Versatz von der Wandmitte in m (+ = im Bild rechts, von aussen gesehen), Unterkante–Oberkante über Boden, lichte Breite. «ab W-Ecke 3,3» = Abstand von dieser Ecke.
**Neu nötig (die Vorlage kann das noch nicht):** `fs` Spitzbogenfenster/-schallöffnung, `fr` Rechteckfenster, weitere Zifferblätter (siehe je Kirche), Turmhelme als Zwiebel, Holzverkleidung am Dachreiter.
**Seiten als Vektor (x, z):** z wächst nach Süden, also Norden (0,-1), Osten (1,0), Süden (0,1), Westen (-1,0).

---

## 1. Kirche auf Burg, Stein am Rhein (reformiert, KGS 4458)
**Lage** (17191.6, 4102.7), Boden 37,6. Schiff Traufe 6,1 / First 12,1; Dachreiter Schaft 8,1–17,4; swisstopo-Spitze 18,6 (ohne Zwiebel und Nadel).
**Fotos:** data.geo.admin.ch/ch.babs.kulturgueter/image/kgs_04458_0002, _0005, _0008, _0009.jpg; ref-sh.ch, meisterkonzerte.ch, shn.ch (Bildersuche).
**Wichtig:** Das swisstopo-Modell zeigt nur den Schaft. Es fehlt die **Zwiebelhaube**; ohne sie ist die Kirche nicht zu erkennen.
- **Seiten:** Westgiebel n(-.93,-.36) · Südseite n(-.35,.94) · Nordseite n(.35,-.94) · Chor im Osten, vieleckig gerundet.
- **Dachreiter** auf dem Chordach dicht am Schiff, Mitte (17190.7, 4102.3): achteckiger Schaft, Ø rund 3,1 m, **hellgraue senkrechte Holzbretter** 0xb9bcbb, bis 17,4. Je Schrägseite eine kleine rechteckige Lamellenöffnung 14,6–15,6, b 0,55, dunkel. **Kein Zifferblatt.**
- **Haube:** rotbraunes Kranzgesims 17,3–17,9 (0x5a2f28, 0,35 m vorstehend); **Zwiebel** dunkle Schindeln 0x33302f, 17,9–22,0, grösste Breite 3,9 m auf 19,4; geschweift in Nadel bis 24,2; vergoldete Kugel 24,2 (Ø 0,35) und zweite kleinere darüber; Wetterfahne bis rund 26. Höhen über 18,6 aus dem Foto, ±1 m.
- **Südseite, 24,4 m:** ab W-Ecke `f 2,6: 4,0–5,2 b0,8` (kurz) · darunter kleines Rundfenster `o 1,9: y2,0 Ø0,8` · `f 7,1: 2,4–5,2 b1,0` · über dem Portal `f 12,6: 3,4–5,2 b0,9` · `f 17,7: 2,4–5,2 b1,0` · `f 22,6: 2,4–5,2 b1,0`. Portal `t 12,4` b1,5 h2,3 mit **Vordach** `V` b3,2, Pultdach dunkel auf Holzpfosten.
- **Nordseite:** ab O-Ecke `m 3,2: 1,9–5,3 b1,5` (Spitzbogen mit Masswerk) · `m 8,2: 2,2–5,3 b1,2` · dann Baum (offen) · `f 17,5: 2,2–5,2 b1,0` · `f 21: 3,9–5,1 b0,7` · `o 21,7: y2,6 Ø0,7`.
- **Chor:** Lanzettfenster `fs 1,9–4,8 b0,8`, je Seite 2 sichtbar.
- **Westgiebel:** Tür leicht links der Mitte (u -0,9) b1,4 h2,4 mit Pultvordach auf zwei Pfosten; ein kleines Rechteckfenster u 0: 7,8–8,6 b0,7.
- **Farben:** Wand Kalkputz weiss (238,236,228), rau; Einfassungen kaum abgesetzt hellgrau 0xcfccc2; Dach alte Biberschwanzziegel dunkelbraun 0x4b3a30.

## 2. St. Maria, Schaffhausen (katholisch, KGS 4425)
**Lage** (-195.9, 69.2), Boden 46,6. Schiff Traufe 13,1 / First 21,8; Turm Mitte (-185.2, 77.7); Unterbau bis 25,8; Achteck 26,4–36,9 (Giebel bis 38,7); Spitze 51,9.
**Fotos:** data.geo.admin.ch/…/kgs_04425_0001.jpg; kathschaffhausen.ch, mcli-schaffhausen.ch, shn.ch, nordagenda.ch, commons (Bildersuche).
- **Schauseite** n(.77,.64) mit vorgestelltem Turm. Turmunterbau Breite 7,4, an den Ecken abgetreppte Strebepfeiler mit schrägen Abdeckungen.
- **Turmfront von unten:** Portal `fs 0: 0–7,5 b3,6` tief gestuft, dunkel · **Rosette** `o 0: y11,8 Ø4,6` (12 Speichen, Stein 0xc9c3ae, Rahmen 0,5) · Gesims 15,2 · `m 0: 16,0–21,9 b2,4` Spitzbogen, dreiteilig mit Masswerk · Uhr · Gesims `b 26,1` umlaufend mit dunkler Blechkante.
- **Uhr:** Mitte **24,2**, Ø 2,1, an der Front und an den Seiten n(.63,-.78) und n(-.63,.78) gesehen; Rückseite offen. **Schwarzer Ring, goldene Zahlen, grüne Mitte** (Patina 0x4f9a86), goldene Zeiger.
- **Turmseiten** unter der Uhr: gekuppeltes Spitzbogenfenster 19,5–22 b je 0,7.
- **Achteck:** auf **jeder der 8 Seiten** `fs 0: 29,2–35,1 b1,1` mit dunklen Lamellen; darüber im Giebel ein Dreipass Ø0,7 auf 36,9. Acht Dreiecksgiebel 36,9–38,7 mit dunkler Blechkante. An den acht Ecken **Wasserspeier** auf 36,6, 0,9 m waagrecht vorstehend, Grünspan 0x46584f; dazwischen kleine Strebepfeiler.
- **Helm:** achteckig, spitz, **Schiefer/Blech dunkelgraublau** 0x3f4750, kein Muster. Vergoldete Kugel auf 51,5 (Ø 0,7), darüber schmiedeeisernes Kreuz 1,8 m.
- **Schiffsfront links und rechts:** `m ±6,4: 8,7–15 b1,6` Spitzbogen; darunter Seitenportal `fs ±6,2: 0–5 b2,2`.
- **Langseiten** n(.63,-.78) und n(-.63,.78): zwischen Strebepfeilern je Feld ein Spitzbogenfenster. Die swisstopo-Wände haben 8 Felder zu 5,9 m; je Feld `m 0: 4,5–11 b1,5` (Höhe vom Foto nur schräg zu sehen, ±1 m).
- **Farben:** Wand **weiss** (236,236,232), Gewände hell sandgrau 0xb8b19c, Dach **grau-violettbraune Ziegel** 0x6d5f5f.

## 3. Reformierte Kirche Thayngen
**FEHLT IM SPIEL:** kein Eintrag in `tools/kirchen_lage.json`, kein Turm in den Gebäudekacheln 2695_1289 und Nachbarn (höchster Bau dort 20 m). Amtlicher Standort (Gebäuderegister, Kirchplatz, Geb. 263, Sakralbau, Grundfläche 417 m²): **x 5930, z -5798**. Zuerst die Gebäude dort nachladen (das «historische Areal Wehrkirche» liegt daneben, 5950/-5778).
**Fotos:** natourpark.ch, shn.ch, ref-sh.ch, commons (Bildersuche).
Höhen darum nur aus dem Verhältnis zur geschätzten Turmbreite 8 m, ±10 %:
- **Turm:** quadratisch, Kante ~8; Wand bis 19,4; vier **Dreiecksgiebel** 19,4–25,5; darüber achteckiger Spitzhelm **Kupfer grün** 0x4f7d70 bis ~42, Kugel vergoldet, Wetterhahn. **Eckquader ja**, ockergelb 0xb99a5e. Gesimse 19,4 / 11,9 / 5,3, ocker. An den Traufecken waagrechte Wasserspeier 1 m.
- **Uhr** in den Giebeln (zwei Nachbarseiten gesehen): Mitte 21,3, Ø 3,4; **Ring schwarz mit weissgoldenen Feldern, Mitte weinrot** 0x8a1f26, Zeiger golden.
- **Schallöffnung** je Seite eine: `m 0: 14,6–18,4 b1,7` Spitzbogen, zweiteilig mit Masswerk, Einfassung ocker. Darunter Schlitze `l` auf 12,6 / 9,6 / 6,6, b0,4 h1,0.
- **Schiff:** Traufe ~6,5, First ~12,5. Hofseite: Spitzbogenfenster mit Masswerk (3 sichtbar, b1,2, 1,8–5), dazwischen kleiner **Windfang mit Spitzgiebel** und rundbogiger brauner Tür. Wand weissgrau (226,224,218), Dach braun 0x5a4a3e.

## 4. Bergkirche Neunkirch (reformiert)
**Lage** (-9754.8, 1280.8), Boden 71,0. Turm Wand 21,3 / Giebel 27,6 / First 29,2, Mitte (-9756, 1275); Schiff Traufe 8 / First 15,6.
**Fotos:** ref-sh.ch (4 Ansichten), alamy.com, outdooractive.com, natourpark.ch, commons.
- **Seiten:** Nord n(-.23,-.97) und Süd n(.23,.97), je 6,1 breit, mit Traufe · West n(-.97,.23) und Ost, je 7,5 breit, mit Giebel.
- **Uhren:** Nord und West belegt, Süd steckt unten im Schiffsdach (keine zu sehen), Ost offen. Mitte **14,3**, Ø 3,4. **Schwarzer Ring, goldene Zahlen, rote Mitte** 0xa83422, goldene Zeiger (= Blatt 0 der Vorlage).
- **Schallöffnungen:** Nord `m 0: 17,1–20,1 b1,5` gekuppelter Spitzbogen mit Masswerk · Süd `fs 0: 17,0–20,0 b1,3` mit Lamellen · West/Ost `f 0: 17,3–19,5 b1,0`. Im Giebel `l 0: 22,6–23,5 b0,4`.
- **Gesimse** `b` umlaufend, braunroter Sandstein 0x8a5f48: 16,4 / 12,4 / 8,5 / 4,4 (h 0,25). **Eckquader** `q` vom Boden bis 21,3, gleiche Farbe.
- **Dach:** Satteldach mit Krüppelwalm, leicht geschweift, **glasierte Ziegel grün** 0x3f7a3a mit **Rauten**: je Raute aussen gelb 0xd9a83a, innen rotorange 0xb9472a, Mittelpunkt weiss; Raute 1,2 breit × 1,8 hoch, Reihen versetzt im Abstand 1,2 (3 bis 4 Rauten je Reihe, 4 Reihen). Zwei Nadeln an den Firstenden mit Goldkugel und Wetterfahne.
- **Schiff Westgiebel:** `m +0,3: 8,4–11,1 b1,5` Spitzbogen zweiteilig, Rahmen sandgrau; **Kamin** auf der Giebelspitze. **Südseite:** `fs` 2,5–6,0 b1,0, im Schiff 3 bis 4 (ab W-Ecke 2,6 / 9 (Baum davor) / 15 / 20), im Choranbau 1; die Ecke des Anbaus mit Quadern. Portal offen.
- **Farben:** Wand cremeweiss (242,238,226), Schiffsdach hellbraun gesprenkelt 0x7a6248, Traufbrett rotbraun.

## 5. Stadtkirche Neunkirch (reformiert)
**Lage** (-9907.0, 738.5), Boden 47,2. Traufe 7,8 / First 13,5; Giebelreiter (-9910.2, 738.7), Breite 2,7; Wand 11,8–17,0, Giebel 18,9, Spitze 28,1.
**Fotos:** natourpark.ch, nau.ch, flickr.com, ref-sh.ch, commons.
- **Giebelreiter** aus **gelblichem Sandstein** 0xb9a77f. Je Seite eine Schallöffnung `f 0: 13,6–15,7 b0,7` mit grünlichen Lamellen; Sockelgesims 12,2. **Uhr** je Giebel (N, S, W gesehen): Mitte 16,9, Ø 1,5, **schwarzer Ring, blaue Mitte** 0x2f6fb0, goldene Zahlen und Zeiger. Vier Dreiecksgiebel mit Kupferkante; Helm achteckig spitz, **Kupfer blaugrün** 0x4a7f86; Goldkugel, Wetterfahne.
- **Westgiebel** n(-.99,.1), 10,4 breit: `fs 0: 5,4–10,5 b1,5` · `fs ±2,9: 5,2–8,2 b0,9` · Portal `fs 0: 0–3,9 b1,6` braun · `o ±2,9: y2,4 Ø0,9`. Giebelschultern mit **Volutensteinen**, Ecken mit braunroten Quadern 0x7d5240.
- **Südseite** n(.09,1): Schiff 4 Lanzettfenster `fs 3,0–7,0 b0,9` gleichmässig, Spitzbogentür mit Haubengesims unter dem östlichsten; Eckquader am Chorabsatz; Chor 2 grössere `fs 2,6–7,4 b1,2`. **Nordseite:** nahe der W-Ecke `fs ab 4,6: 3,2–7,0 b1,2`, übrige offen.
- **Farben:** Wand weissgrau (228,226,218), Einfassung grau, Dach rotbraun 0x7b5542.

## 6. Bergkirche St. Othmar, Wilchingen (reformiert)
**Lage** (-11987.9, 3132.4), Boden 86,4. Turm Wand 18,5 / Giebel 21,1 / First 23,2, Mitte (-11997.3, 3135.4); Schiff Traufe 8,5–9 / First 17,2, Walmdach, Osten dreiseitig.
**Fotos:** mappsch.com, natourpark.ch, tripadvisor (3), klettgauerbote.ch, ref-sh.ch, swisscastles.ch.
- **Turm West** n(-.96,.29), 6,8 breit: Tür `t -0,9` Rundbogen b1,4 h2,2 dunkel · `f 0: 9,5–10,8 b0,75` · Uhr · `m 0: 15,6–17,8 b1,2` **zwei Rundbögen und Kreis darüber**, Lamellen · Giebel `f 0: 19,6–20,4 b0,6`. **Nord** n(-.3,-.95) und **Süd** n(.28,.96), 6,2 breit: gleiche Schallöffnung und Uhr; Süd zusätzlich ovales Fenster `o 0: y4,0 0,6×0,9`. Ost: nur Giebelfenster gesehen.
- **Uhr** (W, N, S): Mitte **13,4**, Ø 3,2. **Ring weiss mit schwarzen römischen Zahlen, Mitte dunkelrot** 0x8f2433, Zeiger golden, feiner schwarzer Rand.
- **Keine Eckquader, keine Gesimse**, glatter Putz. Dach Satteldach mit Krüppelwalm, geschweift, braunrote Ziegel 0x7d5a44, zwei dunkle Nadeln mit Kugel.
- **Schiff Süd** n(.31,.95), 22,5 lang: 4 Fenster ab W-Ecke 3,2 / 8,2 / 13,2 / 18,6: `f 3,5–7,4 b1,2`, **Sandsteinrahmen rechteckig 0,3 breit** und darüber kleiner **Dreiecksgiebel** 7,9–8,3 (b1,5). **Zwei Türen** unter Fenster 1 und 4: Rundbogen b1,3 h2,9, braun. Zwischen Fenster 2 und 3 Sonnenuhr (nur Stäbe). Ostseiten (3): je 1 gleiches Fenster in der Mitte. Schräge Westseite neben dem Turm: 1 gleiches Fenster. Nordseite offen.
- **Farben:** Wand weiss (238,238,234), Rahmen 0xb7b09a, Sockel grau.

## 7. Dorfkirche Hallau (reformiert)
**Lage** (-12674.3, -90.8), Boden 53,7. Turm Mitte (-12670.6, -93.5): Unterbau 6,3 breit bis 19,0; Glockenstube 5,3 breit bis 22,9; Giebel 26,3; Spitze 39,2. Schiff Traufe 6,8 / First 14,7, Walmdach.
**Fotos:** ref-sh.ch, flickr.com, abbaye-stmaurice.ch, alamy.de, de.wikipedia.org (Zeichnung).
- **Unterbau** weisser Putz (240,234,218), je Seite `l 0: 17,0–17,9 b0,3`. Auf 19,0 Steinkranz mit **Eisengeländer** ringsum (h 1,0).
- **Glockenstube** aus **grauem Quaderstein** 0x86857d: je Seite `f 0: 19,6–21,4 b1,0` mit Lamellen. Kranzgesims 22,9.
- **Uhr** in jedem der vier Giebel (alle gesehen): Mitte 24,4, Ø 1,9; **schwarzer Ring, goldene Zahlen, blaue Mitte** 0x5f86b5.
- **Helm** achteckig spitz, **Kupfer grün** 0x55796a; an den vier Traufecken kleine Kugelspitzen; Goldkugel, Wetterfahne.
- **Südseite** n(.21,.98), 22,6 lang, ab W-Ecke: `f 1,5` · Blindoval 3,8 · `f 5,9` · **Rundfenster** `o 8,5: y5,4 Ø1,3` über dem Portal · `f 11,5` · `f 16,1` · Blindoval `o 19,4: y5,3 2,0×1,4`. Fenster: Oberkante 5,9, b1,1, breite hellgraue Laibung, Unterkante offen (unter 1,6). Portal ab W-Ecke 8,5 mit **Ziegelvordach** Oberkante 3,2. Ecke rechts mit hellgrauen Quadern.
- Dach **orangerot** 0xa8522f mit dunklen Flecken. Übrige Seiten offen.

## 8. Kirche Beringen (reformiert)
**Lage** (-4380.7, -294.4), Boden 87,6. T-förmig. Traufen 5,6 (West/Nord) und 4,7 (Südost); First 9,9; Dachreiter Mitte (-4383.2, -293.1), Breite 2,9, 8,1–13,4; Spitze 23,2.
**Fotos:** staedte-fotos.de, natourpark.ch, orgel-verzeichnis.de (3), kirchenbote-online.ch, ref-sh.ch.
- **Dachreiter** mit **rotbraunem Holz/Schindeln** 0x7a3526. **Süd** n(0,1): nur **Uhr**, Mitte 10,4, Ø 2,3, **weisser Ring, schwarze römische Zahlen, graue Mitte**, schwarze Zeiger. **Nord, Ost, West:** je zwei kleine Rechtecköffnungen `fr ±0,55: 11,0–12,0 b0,55`, dunkel, **keine Uhr**.
- **Helm:** unten ausschwingend (Traufe 0,7 vorstehend), dann achteckig spitz; **glasierte Ziegel grün** 0x2f5a48, unregelmässig **gelb, hellblau und braun gesprenkelt**, kein Raster. Goldkugel, Kreuz.
- **Südseite West** (x -4394 bis -4378, 15,8 lang): Fenster leicht spitzbogig `fs 2,3–4,6 b1,1` ab W-Ecke 3,3 / 6,4 / 10,5 / 14,1. Tür ab 8,2 b1,3 h2,4 mit Blech-Pultvordach auf 2,7. Zwischen Fenster 3 und 4 **gemalte Sonnenuhr** ab 12,3: 3,0–5,1 b1,7 (ocker, gelb). Darunter vier Grabtafeln.
- **Südseite Ost** (9,8 lang, 0,9 m vorspringend): `fs 2,1–4,1 b1,0` ab W-Ecke 1,8 und 6,4, dazwischen Tür 4,2 mit Vordach.
- **Nordgiebel** n(0,-1), 13,9 breit: `f ±3,4: 2,1–5,3 b1,1` · `f 0: 3,4–5,3 b1,0` · darunter Tür mit Vordach 3,0 · Traufgesims 5,6 über die ganze Breite · drei Rundfenster `o ±3: y7,2 Ø0,8`, `o 0: y8,5 Ø0,8`. Westgiebel glatt; Ostgiebel offen.
- **Farben:** Wand weiss (236,234,226), Dach dunkelbraun 0x4f4036.

## 9. Kirche Löhningen (reformiert)
**Lage** (-5855.1, -258.7), Boden 96,9. Traufe 7,4 / First 15,0; Dachreiter Mitte (-5852.1, -259.4), Breite 3,1, nah am Ostgiebel, 13,2–20,5; Spitze 28,3.
**Fotos:** ref-sh.ch (3), facebook.com (Kirchgemeinde), de-academic.com, natourpark.ch.
- **Dachreiter** **rote senkrechte Bretter** 0x8c3527. **Süd** n(.09,1) und **Ost** n(.99,-.14): hohes Lamellenfeld `fr 0: 16,0–20,1 b1,3` und davor offener **Uhrring**: Mitte 18,6, Ø 2,2, Ring hellgrau, Zahlen schwarz/gold, Mitte offen (Lamellen sichtbar), Zeiger golden. **West:** Lamellenfeld 17,8–20,1 b1,4 ohne Uhr. Nord offen.
- **Helm** ausschwingend, achteckig, **glasierte Ziegel dunkelgrün** 0x3d5f4c, oben Blechspitze; Kugel, Fahne.
- **Südseite** 18,9 lang, ab W-Ecke: 2,8 zwei Fenster übereinander `f 5,4–6,9 b0,8` und `f 2,2–3,7 b0,8` · `f 3,5–5,8 b0,85` bei 5,5 / 11,3 / 15,4. Ecken mit glattem grauem Streifen `e` b0,6.
- **Ostgiebel:** 4 Schlitze (±1,2 auf 12,3; ±2,2 auf 9,5, h0,7 b0,25), unten zwei Rundbogenfenster ±2,3 (Höhe 2,5–5). **Westgiebel:** Pultdach über die ganze linke Hälfte auf ~3. Nordseite offen.
- **Farben:** Wand weiss (240,239,235), Dach rotbraun gefleckt 0x6d4f45.

## 10. Kirche Siblingen (reformiert)
**Lage** (-8398.7, -1896.8), Boden 128,2. Traufe 5,1 / First 8,9; Dachreiter Mitte (-8394.4, -1897.7), Breite 2,4, 7,7–12,7; Spitze 17,8.
**Fotos:** ref-sh.ch, gettyimages.co.uk (3), klettgauerbote.ch, alpine-wandergruppe.de.
- **Dachreiter** mit **grauweissen schrägen Brettern** 0xc9c7c4, Eckbretter ocker. **Nord** n(-.15,-.99) und **Süd** n(.15,.99): zwei Öffnungen mit Dreiecksspitze `fs ±0,45: 11,0–12,1 b0,45`, darunter **Uhr** Mitte 9,8, Ø 1,5: **weissgrauer Ring, goldene Zahlen, rote Mitte** 0xc03a26, goldene Zeiger. **Ost** (und West nach Symmetrie, offen): nur die zwei Öffnungen.
- **Helm** ausschwingend mit braunem Traufbrett, achteckig; **glasierte Ziegel grün** 0x2f7a4e mit weissen und rötlichen Flecken; Kugel, Kreuz, Hahn.
- **Südseite** 21 lang, ab O-Ecke 2,6 / 7,2 / 14,0: Stichbogenfenster `2,4–4,2 b1,0`, weisse Kreuzsprossen, Laibung ocker. Am Westende **Kamin** weiss vor der Wand bis 9,2.
- **Nordseite** ab O-Ecke 3,4 / 7,6 (weitere ab 14,8 verdeckt): gleiche Fenster `2,6–4,2 b1,1`; Tür 11,7 rechteckig b1,5 h2,6, Steinrahmen braun. Kleine **Schleppgaube** auf dem Norddach nahe O-Ende.
- **Ostgiebel:** ein Stichbogenfenster rechts u +2: 2,4–4,2, kleine Öffnung in der Giebelspitze 8,0.
- **Farben:** Wand weissgelblich (232,226,210), Dach braun gesprenkelt 0x6b5140.

## 11. Kirche Gächlingen (reformiert)
**Lage** (-9841.3, -548.6), Boden 71,1. Querrechteckiger Saal 29 × 20 mit Walmdach (Traufe 9,9 / First 15,3); Turm Mitte (-9841.4, -553.5), Kante 5,8, Wand 21,4, Giebel 25,0, Spitze 35,6.
**Fotos:** natourpark.ch, ref-sh.ch (2), flickr.com.
- **Uhren** auf S, W und N gesehen (O offen): Mitte **18,9**, Ø 3,2; **schwarzer Ring, goldene Zahlen, rote Mitte** 0xb03524.
- **Schallöffnung** auf der freien Nordfront n(-.55,-.84): `f 0: 8,6–12,5 b1,3`, grüne Holzlamellen, **Rahmen rotbraun** 0x8a5446. Seitenflächen dort leer. Gesims `b 15,8` rotbraun; Zahnschnittband unter dem Dach 21,2.
- **Giebel** (vier) mit **dunklem Schiefer/Blech** 0x3b4246, darin je `f 0: 22,2–23,6 b0,9` dunkel. Giebeldächer und achteckiger Helm **Kupfer grün** 0x5b8478; Kugel, Kreuzfahne.
- **Südfront** n(.54,.84), 29,1 lang, ab W-Ecke: `f 1,8–7,1 b1,7` bei 3,3 / 9,1 / 14,5 / 20 (Baum) / 25,4; Türen Rundbogen b1,7 h2,9 braun bei 6,4 und 22,7. **Westfront:** 3 gleiche Fenster gleichmässig. **Nordwand:** hohe **Blendbögen** mit rotbraunem Rahmen b2,4, Oberkante 7,5 (zwei gesehen).
- **Farben:** Wand cremeweiss (238,232,214), Rahmen rotbraun, Dach braun 0x5d4a3e mit helleren Feldern.

## 12. Kirche Oberhallau (reformiert)
**Lage** (-11443.1, -824.6), Boden 51,1. Turm in der Westfront n(-1,-.08), 3,6 breit, Mitte (-11448.8, -825.7), Wand 17,0, Spitze 22,5; Schiff Traufe 7,9 / First 12,4, Osten dreiseitig.
**Fotos:** kirchenbote-online.ch, klettgauerbote.ch, en.wikipedia.org, natourpark.ch, ref-sh.ch.
- **Westfront, Turmachse von unten:** Portal `t 0` Rundbogen b1,6 h2,8, rotbraune Tür, **profilierter Steinbogen grau** 0xb4b4ae b2,4 mit Schlussstein · `l 0: 4,6–5,8 b0,45` · `l 0: 9,0–9,9 b0,4` · `l ±0,65: 11,3–12,0 b0,35` · **Uhr** Mitte 13,3, Ø 2,5 · Gesims `b 14,9` grau · `f 0: 15,3–16,4 b0,8`.
- **Uhr nur West:** Ring **cremeweiss mit dunkelgrauen römischen Zahlen, Mitte graublau** 0x8f9fc0, Zeiger golden.
- **Turm Nord und Süd:** `f ±0,4: 15,2–16,5 b0,5`, darunter `l 0: 12,2–12,9 b0,3`; **keine Uhr**.
- **Westfront Seitenteile:** `f ±3,6: 8,8–10,0 b0,75` · `f ±3,6: 4,5–6,0 b0,75` · rechts `fr +3,8: 1,2–2,2 b0,5` (links verdeckt). Einfassungen grau gemalt; graue Eckstreifen `e` b1,0.
- **Turmdach** Pyramide mit Schwung in schlanke Spitze, **glasierte Ziegel einfarbig dunkelgrün** 0x2f5a3a; Goldkugel, Kreuz. Schiffsdach braunrot gefleckt 0x7a5645, geschweifte Traufe; am Ostende Nadel mit Goldkugel.
- **Langseiten:** hohe Fenster, Zahl offen. **Wand** cremeweiss (240,234,216).

## 13. Kirche Beggingen (reformiert)
**Lage** (-7410.8, -7866.1), Boden 180,5. Westgiebel n(-.88,.48), 13,3 breit, Traufe 7,1 / First 13,8; Turmaufsatz auf dem Westgiebel, Mitte (-7412.5, -7863.3), Wand bis 17,0, Spitze 24,1.
**Fotos:** ref-sh.ch (2), commons (Kategorie Reformierte Kirche Bohlgass), schaffhauser-foto-archiv.ch.
- **Westgiebel ganz aus grauem Kalkquader** 0x8d8878 (Fugenbild sichtbar!), übrige Wände weiss (242,240,234) mit ockerfarbenen Eckquadern an der SW-Ecke.
- Kleine Rechteckfenster: drei bei u -1,6/-0,7/+0,2: 8,7–9,5 b0,45 · vier bei +1,2/+2,1/+3,1/+4,1: 4,9–5,6 b0,5 · unter dem Vordach fünf links -6 bis -2: 1,4–2,1 b0,5.
- **Vordach** über die ganze Breite auf 2,7, flach, dunkel, 2,2 m tief, eine **weisse Rundsäule** bei u +3,3. Tür u 0 b1,6 h2,2 braun.
- **Turmaufsatz** weiss (238,232,222): **West** `f 0: 14,7–16,6 b1,1` dunkelrote Lamellen · **Süd** n(.48,.88) **Uhr** Mitte 15,0, Ø 2,2, **weisser Ring, schwarze Zahlen, rote Mitte**, goldene Zeiger · **Nord** `fr 0: 15,1–16,3 b0,8`, keine Uhr · Ost offen.
- **Helm** achteckig spitz mit flachem Traufkranz, **rotbraun** 0x5f3a2c; Kugel, Hahn. **Südseite:** Rundbogenfenster 2,4–4,8 b0,9 mit ockerfarbener Einfassung, ab W-Ecke 2,6 und 5,8, weitere verdeckt. Dach braun 0x5a4236.

## 14. Kirche Hemmental (reformiert)
**Lage** (-3956.7, -4309.3), Boden 224,1. 19,2 × 8,2; Traufe 6,8 / First 11,1; Dachreiter Mitte (-3955.3, -4309.6); Schaft bis 12,1; Spitze 19,4.
**Fotos:** natourpark.ch, tripadvisor, ref-sh.ch.
- **Wand ganz in Altrosa/Ziegelrot** (200,104,90), als einzige der hier untersuchten Kirchen. Gewände weissgrau.
- **Dachreiter** Kante 2,4, **rot gestrichenes Holz** 0x7e2f2c: Süd **Uhr** Mitte 10,7, Ø 1,1, **blau** 0x2e55b8 mit goldenen/weissen Zahlen und goldenen Zeigern; darüber schmales Lamellenband 11,5–11,9. Andere Seiten: Lamellenband, keine Uhr gesehen (West gesehen, Nord/Ost offen).
- **Helm** unten weit ausschwingend, achteckig, braune Biberschwänze 0x6a5747 mit roten Gratziegeln; Kugel.
- **Südseite** n(.1,1), ab W-Ecke: Tür 1,9 Rundbogen b1,2 h2,5, **Sandsteinbogen** mit hellem Schlussstein, Türblatt **blau** · darüber Rundfenster `o 2,0: y5,1 Ø1,0` mit tiefer Laibung · `f 6,5: 3,0–5,1 b0,8` · kleine Rechtecknische 9,2: 4,0–5,3 b0,45 weiss gerahmt · `f 11,8` · `f 16,2` gleich.
- **Westgiebel:** `f 0: 6,5–8,0 b0,55` weiss gerahmt · kleines Rundloch 0/2,0 Ø0,35. Nord- und Ostseite offen. Dach Biberschwanz graubraun 0x6f6452, stark bemoost.

## 15. Kirche Herblingen (reformiert)
**Lage** (2258.9, -3201.4), Boden 82,1. Nordgiebel n(-.43,-.9), 12,9 breit; Traufe 7,8 / First 15,1; Turmaufsatz bündig in der Giebelfront, Kante 3,1, Mitte (2255.8, -3207.4), Wand 19,1, Spitze 24,3; Chor im Süden dreiseitig.
**Fotos:** natourpark.ch, kirchenbote-online.ch (Luftbild), de-academic.com, bluechurch.ch.
- **Turm Nord:** `f ±0,75: 17,2–18,3 b0,6` · `f 0: 15,2–16,3 b0,6` · `fs 0: 10,8–12,2 b1,0`. **Turm West** n(-.9,.44): Uhr in der Mitte zwischen `f ±1,05: 17,2–18,3 b0,55`. Ost (Spiegelbild) und Süd offen.
- **Uhr:** Mitte **18,2**, Ø 1,35, **weisser Ring, schwarze römische Zahlen, dunkle Mitte**, schwarze Zeiger.
- **Helm** ausschwingend, achteckig, **glasierte Ziegel grün** 0x2f6b45 mit hellen, gelben Flecken; Kupferspitze, Kugel, Hahn golden.
- **Nordfront unten:** `fs ±3,0: 5,0–6,6 b1,1`, Portal in der Mitte mit braunem Pultvordach. Giebelkante **geschweift mit heller Steinabdeckung und Volute** an der Traufe.
- **Westseite** n(-.9,.44), 15,5 lang: `fs 1,4–5,0 b1,3` ab N-Ecke 6,7 und 10,8. An der anschliessenden schrägen SW-Wand Tür mit Vordach 3,0–3,9; Chorfenster gleich.
- **Farben:** Wand weiss (240,240,236), Dach rotbraun 0x80574a mit hellen Flecken.

## 16. Kirche Buchthalen (reformiert)
**Lage** (2030.9, -90.8), Boden 78,7. Länglicher Achteckbau 13,7 × 10,2; Traufe 5,5 / First 9,7; Dachreiter am Westende, Mitte (2029.1, -91.2), Kante 2,0, bis 12,7; Spitze 16,0.
**Fotos:** natourpark.ch, nordagenda.ch, ref-sh.ch, shn.ch.
- **Dachreiter** **rote Schindeln/Holz** 0x8a4238: je Seite zwei Rechtecköffnungen `fr ±0,35: 11,4–12,5 b0,35` mit Lamellen. **Uhr nur Nord** n(0,-1): Mitte 10,6, Ø 1,0, **schwarzer Ring, weissgoldene Zahlen, rote Mitte**. Helm ausschwingend, braune Ziegel mit hellen Graten; Kugel, Fahne.
- **Südseite:** `f 3,0–4,8 b0,65`, breite Laibung (0,9), ab W-Ecke 2,0 und 6,2; am Ostende kleiner **weisser Windfang** 4 m breit, 1,9 hoch, **Kupferdach** grün bis 2,6. **Nordseite:** 2 gleiche Fenster ab O-Ecke 2,5 / 6,7. Schräge Westseite: 1 kleineres Fenster 3,1–4,6. Ostseiten offen.
- **Farben:** Wand weiss (236,235,228), Dach braun 0x6d5546.

## 17. Kirche Lohn (reformiert)
**Lage** (2907.0, -6755.2), Boden 258,1. Turm am Ostende, Mitte (2919.7, -6766.4), 7,8 × 6,0, Wand 13,0, **Satteldach** First 18,1, Giebel nach O n(.76,-.65) und W n(-.76,.65); Schiff Traufe 6,1 / First 10,4; Chor/Anbau im Westen niedriger (4,4).
**Fotos:** shn.ch (1 Ansicht von Südwesten, gross).
- **Westgiebel des Turms:** **Uhr** Mitte 14,1, Ø 1,8: **schwarzer Ring mit hellgrünen Strichfeldern, Mitte hellgrün** 0x7fae5a, Zeiger weiss · `l 0: 10,8–12,3 b0,35`.
- **Südseite des Turms** n(.65,.76): Uhr in **braunem Rechteckrahmen** `fr 0: 10,6–12,4 b1,6` · `l 0: 8,9–9,9 b0,3`. Nord und Ost offen.
- Dachkanten (Ortgang, Traufe) **weinrot** 0x6b2230 gestrichen; auf dem First zwei Nadeln.
- **Schiff Süd** 22,8 lang: **5 Rundbogenfenster** mit tiefer Laibung, b0,9, Oberkante 5,3, Unterkante verdeckt; gleichmässig, das östlichste 2,5 vor der O-Ecke. Portal offen.
- **Farben:** Wand weiss (240,240,238), Dach rotbraun gefleckt 0x86655a.

## 18. Kirche Opfertshofen (reformiert)
**Lage** (2232.9, -9078.7), Boden 186,2. 21 × 8,7; Traufe 6,3 / First 10,0; Dachreiter bündig über dem Westgiebel n(-.95,.31), Mauer bis 11,5/13,7, Spitze 17,5.
**Fotos:** ref-sh.ch (Bild ohne Ortsangabe; Zuordnung über Masse und Dachreiter am Westgiebel, sicher aber nicht beschriftet), zweite Ansicht fehlt.
- **Dachreiter:** unten verputzt weiss mit **Uhren** West und Nord: Mitte 10,9, Ø 1,4, **schwarzer Ring, weisse Zahlen, hellblaue Mitte** 0x7fa6c4; darüber **offene dunkelbraune Holzstube** 11,6–12,8 mit kurzen Stützen. Helm achteckig, ausschwingend, braune Ziegel mit roten Graten; Kugel.
- **Westgiebel:** Rundbogentür u 0 b1,5 h2,6, helles Holz, gelbliche Steinfassung · breites **Pultvordach** auf 5,2 über die ganze Breite auf schrägen Holzstreben · darunter kleines Rechteckfenster u 0: 3,6–4,6 b0,9 · Schlitz 7,3.
- **Nordseite** n(-.3,-.95): 4 **Spitzbogenfenster** `fs 1,8–4,8 b0,9`, tiefe Laibung, ab W-Ecke 2,3 / 7,2 / 12 / 17. Südseite offen.
- **Farben:** Wand weiss, Dach dunkelbraun 0x43342b.

## 19. Kirche Buch (reformiert)
**Lage** (11390.3, -2541.2), Boden 37,7. Turm vor der Südfront n(0,1), Kante 5,3, Mitte (11390.6, -2533.6), Wand 23,9, Spitze 29,9; Schiff Traufe 8,5 / First 13,3.
**Fotos:** ref-sh.ch (2 Ansichten, eine beschriftet «Karfreitag in Buch»).
- **Turm ganz aus gelblichem Sandsteinquader** 0xc9b98e. Süd von unten: Portal `f 0: 0,7–5,6 b1,9` mit zweistufigem Rundbogen aussen 3,0, braune Tür mit Oberlicht, Stufen · `f 0: 7,8–11,9 b1,4` · `o 0: y14,8 Ø1,2` · Gesims `b 17,3` · grosse **Rundbogenöffnung** `f 0: 18,1–23,0 b2,0`, zweigeteilt, unten **dunkelrote Lamellen** 0x6a1f24, im Bogen die **Uhr** Mitte 21,7, Ø 1,9: **weiss mit schwarzen Zahlen und Zeigern**. Ost gleich (gesehen), West/Nord offen. Konsolfries unter dem Dach 23,4.
- **Dach** Pyramide mit Traufschwung, graubraune Ziegel 0x5d5148 gesprenkelt; Kugel, Kreuz.
- **Schiff:** weiss (240,240,238) mit Sandstein-Ecklisenen `e` b1,2; Rundbogenfries unter der Traufe; Ostseite n(1,0) **4 Fenster** `f 3,3–7,2 b1,1` gleichmässig; Westseite offen. Traufbretter dunkelrot, Dach braunrot.

## 20. Kirche Dörflingen (reformiert)
**Lage** (6887.7, -1237.0), Boden 71,7. Westgiebel n(-.88,-.48), 10,4 breit, Traufe 5,7 / First 10,4; Turmaufsatz 3,5 × 3,7, Mitte (6883.7, -1238.4), 8,6–16,1; Spitze 23,7.
**Fotos:** ref-sh.ch (2 aktuelle Farbbilder), commons, antik-auktion.ch (alt, anderer Zustand: heller Putz).
- **Heute:** Aufsatz mit **dunkelgraubrauner Verkleidung** 0x4a3f3b, glatt. **Nord** n(.46,-.89) und **Süd** n(-.45,.89): **Uhr** Mitte 14,3, Ø 2,1, **schwarzer Ring, goldene Zahlen, rote Mitte** 0xc23a22. **West:** Lamellenfeld `fr 0: 13,0–15,0 b2,4`, **helles Holz** 0x9a7a58, keine Uhr. Ost offen.
- **Dach** flaches Zeltdach, daraus achteckiger Helm, **Kupfer grün** 0x4f7a68; Goldkugel, Fahne.
- **Westgiebel:** zwei Rundfenster `o ±1,0: y6,6 Ø1,0`, Sprossenkreuz; Portal offen. Südseite: Rundbogenfenster (mindestens 1 sichtbar), Zahl offen.
- **Farben:** Wand cremeweiss (240,234,216), Dach dunkelbraun 0x4d3a30.

## 21. Kirche Osterfingen (reformiert)
**Lage** (-10444.3, 3803.1), Boden 66,3. Turm in der Südfront n(-.29,.96), Schaft ~2,8 breit, Mitte (-10446.1, 3807.5), Wand 14,4, Spitze 17,7; Schiff Traufe 7,7–8,2 / First 12,5, Ecken abgeschrägt.
**Fotos:** ref-sh.ch (2), natourpark.ch, benevol-jobs.ch.
Der Vorplatz liegt höher als der mittlere Boden: Portal mit `hat()` setzen, Rest wie angegeben.
- **Turm Süd:** oben **Schindelfeld** 12,3–14,3 **dunkelgrün** 0x2f4f42 mit vier weissen Kreuzornamenten (Ø0,6) und einem kleinen; darin mittig rote Lamellen `fr 0: 13,1–14,2 b0,6` · **Uhr** Mitte **11,5**, Ø 1,6: **grüner Ring** 0x2f7a5a, **goldene Zahlen, rote Mitte** · `f 0: 9,1–10,0 b0,5`. Seiten: rote Lamellen `13–14,2 b0,7`, graue Schindeln, keine Uhr gesehen.
- **Helm** achteckig, stark ausschwingend, braunrote Ziegel 0x6b4636, **helle Grate**; Kugel, Hahn.
- **Südfront:** `fs 0: 5,2–7,2 b1,2` in grosser grauer Fassung · Rundbogenportal b1,2 h2,0, rotbraun, Steinfassung grau, kurze Treppe · graue **Pilaster** `e` b0,45 bei ±2,0 und an den Ecken, darüber grauer Bogenfries.
- **Westseite** n(-.96,-.29): 3 Spitzbogenfenster `fs 1,6–7,0 b1,1` gleichmässig. Nordende: Walm, **Kamin** weiss, kleiner Windfang. Ostseite offen.
- **Farben:** Wand hellgelb (236,228,196), Dach braun 0x5c4a40.

## 22. Kirche Trasadingen (reformiert)
**Lage** (-14985.2, 3330.5), Boden 27,1. Turm am Westende, Kante 4,7, Mitte (-14990.6, 3329.6), Wand 16,0, Spitze 22,4; Schiff Traufe 7,6 / First 12,6, Osten dreiseitig.
**Fotos:** ref-sh.ch (Luftbild «Pastorationsgemeinschaft TOW», Bodenbild von Südosten).
- **Uhr** Süd n(-.1,1) und Ost n(1,.1) gesehen (W/N offen): Mitte **14,6**, Ø 2,3; **dunkelgrüner bis schwarzer Ring, goldene Zahlen, rote Mitte** 0xa8453a. Keine Schallöffnung auf diesen Seiten gesehen.
- **Turm Süd** darunter: kleines Loch 12,3 · `fr 0: 8,9–9,8 b0,5` · `fr 0: 5,6–6,5 b0,5` · `fr 0: 1,4–2,1 b0,5`.
- **Dach** Pyramide mit Traufschwung, **ziegelrot** 0x9a5a40, Grate mit grünlichem Blech; Kugel, Fahne. Keine Quader, keine Gesimse.
- **Südseite** n(-.13,.99): `f 3,2–7,0 b1,1` ab W-Ecke 3,5 / 7,4, helle Fassung bläulichgrau; Tür ab 11,6 b1,2 h2,3 mit **Ziegelvordach auf Holzstreben** 2,9–3,9. Südostseite: `f 0: 2,9–6,6 b1,3`. Ostseite glatt. Nord offen.
- **Farben:** Wand cremeweiss (238,232,218), Sockel hellgrau, Dach rotbraun gefleckt 0x7d5a54.

## 23. St. Peter und Paul, Ramsen (katholisch)
**Lage** (13449.4, -1579.8), Boden 34,0. Turm am Westende, Kante 4,9, Mitte (13425.0, -1572.3), Wand 18,3; Schiff Traufe 7,8 / First 13,0; breiter Ostteil mit Seitenräumen (2,6) und runder Chorapsis.
**Fotos:** kathschaffhausen.ch, kath-amseeundrhy.ch, commons, schaffhauser-foto-archiv.ch.
**Wichtig:** Das swisstopo-Modell hat oben nur ein Zeltdach (Spitze 23,0). In Wahrheit **Zwiebelhaube**.
- **Haube:** Kranzgesims 18,3–18,7 mit waagrechten kleinen Wasserspeiern an den Ecken; Zwiebel **dunkles Kupfer, schwarzgrün** 0x2f3a36 mit senkrechten Falzen, 18,7–23,0, grösste Breite 6,2 auf 20,3; Nadel bis 24,5, Kugel, Kreuz bis 26.
- **Glockengeschoss** 13,0–18,3 mit flachen Eckpilastern `e` b0,6; Gesims `b 13,0`; darunter je Seite flache Rundbogenblende b3,2, Scheitel 12,4, darin Schlitz `l 0: 9,3–10,3 b0,35`.
- **Schallöffnung** `f 0: 14,0–16,1 b0,95`, dunkle Lamellen; **Uhr** direkt darüber, überdeckt den Bogen: Mitte 16,9, Ø 1,4. **Dunkelroter Grund, helle Zahlen und Zeiger, dunkler Rand** (West und Süd gesehen, N/O offen).
- **Schiff Süd** n(.3,.95), 16,1 lang, ab W-Ecke: `f 2,4–6,7 b0,9` bei 2,7 / 6,2 / 9,8 / 13,4, graue Fassung; Steintafel zwischen 2 und 3. Ostteil: gleiche Fenster (mindestens 1). Nord offen, Portal offen.
- **Farben:** Wand reinweiss (244,244,242), Dach braunrot gefleckt 0x6e5143.

## 24. Reformierte Kirche Ramsen
**Lage** (13654.4, -1438.7), Boden 36,3. Schiff Traufe 7,3 / First 12,3; Turmaufsatz am Westgiebel, Kante 2,4, Mitte (13653.5, -1438.3), 11,2–16,6; Spitze 18,4.
**Fotos:** de.wikipedia.org (Ramsen SH), nur eine Ansicht von Südosten.
- **Aufsatz** hellgraubeige, fleckig 0xc4bfb0: je Seite (Süd und Ost gesehen) `f 0: 15,1–15,7 b0,65` und darunter `fr 0: 13,4–14,6 b0,7`, dunkelgrün. **Keine Uhr** auf diesen Seiten.
- **Dach** niedrige Pyramide mit Traufschwung, **glasierte Ziegel grün** 0x4a7a42 gefleckt; Kugel, Hahn.
- **Schiff:** schmale hohe **Rechteckfenster** `fr 2,2–5,6 b0,5`, Steinrahmen grau mit kleinem Sturzaufsatz; Süd n(.46,.89) mindestens 3, ab O-Ecke rund 2,5 / 5 / 7,5. Ostgiebel hat Fenster (vom Baum verdeckt). Rest offen.
- **Farben:** Wand hellgrau-beige (222,218,206), Dach braunrot 0x63403a.

## 25. Marienkapelle Ramsen-Wiesholz («Maria-Hilf»)
**Lage** (15348.7, -1768.8), Boden 52,0. Westgiebel n(-.94,.33); Traufe 7,1 / First 11,3; Giebelreiter Kante 2,3, Mitte (15339.8, -1768.0), 10,2–15,0, Giebel 16,1, Spitze 23,6; Anbau im Südosten.
**Fotos:** orgel-verzeichnis.de (2 grosse Aussenansichten), kathschaffhausen.ch.
- **Giebelreiter** verputzt cremegrau 0xd9d2bf: je Seite `f 0: 11,3–14,2 b1,3`, braune Lamellen; vier Spitzgiebel mit Rundloch Ø0,45 auf 15,5; Ecken mit kleinen Aufsätzen. **Helm** achteckig spitz, **Blech/Schiefer grau** 0x5c6168; Kugel, Kreuz.
- **Westgiebel:** Blendnische Rundbogen 7,2–9,2 b1,3 unter **getrepptem Bogenfries**; **Uhr** Mitte 4,8, Ø 2,1, **weiss mit grauem Rand, dunkle Zahlen**; seitliche Eckpfeiler mit grauer Schrägabdeckung. Portal offen.
- **Südseite** n(.32,.95), 13,5 lang, ab W-Ecke: `f 2,8: 3,7–5,5 b1,1` · Dreiergruppe `f 5,9 / 7,1 / 8,2: 1,4–4,1 b0,75` · Rundbogenfries unter der Traufe. Anbaugiebel: zwei Rundbogenfenster, darüber drei kleine Quadrate.
- **Farben:** Wand creme (230,222,200), Dach orangebraun 0x8f553c. Eine zweite kleine Kapelle bei (13213.5, -3928.6): Name und Aussehen offen.

## 26. Reformierte Kirche Neuhausen
**Lage** (-840.8, 1698.8), Boden 33,1. Schiff 28 × 14,4, Westgiebel n(-.82,-.57), Traufe 7,7 / First 15,2, Osten vieleckig. **Freistehender Turm** auf der Südseite, Kante 4,6, Mitte (-844.0, 1702.3), Wand 32,0, Spitze 34,1.
**Fotos:** ref-sh.ch, shn.ch (Luftbild), commons, explorial.com, kirchenbote-online.ch.
- **Turm:** glatter weisser Schaft bis **21,9**, dort graue Abdeckplatte. Darüber **offenes Glockengerüst aus grauem Beton** 0xb5b2a8, 21,9–32,0: je Seite drei Felder, dünne Pfeiler (0,3), waagrechter Riegel auf 25,2 und 28,4; Glocken sichtbar. Kein Putz, keine Lamellen: die Spielwand muss hier durchbrochen oder dunkel hinterlegt werden.
- **Uhr** im obersten Feld, West und Süd und Nord gesehen: Mitte 30,2, Ø 3,2, **offenes Gerippe: helle Stundenblöcke auf dunklem Ring, blaugrüne Mitte**, goldene Zeiger.
- **Dach** flache Pyramide **Kupfer grün** 0x6f8a78; Stange mit Fahne, 4 m. Dunkles **Metallrelief** (Tier) am Schaft Westseite auf 20.
- **Westgiebel:** Tür Spitzbogen `fs 0: 0–3,0 b1,5` braun, graue Steinfassung · `f 0: 4,0–5,9 b1,0` · drei liegende Ovale `o ±1,6: y9,3 0,8×0,5` und `o 0: y12,1`.
- **Südseite** n(-.56,.83): 3 bis 4 Rundbogenfenster `f 2,7–6,3 b0,8` mit tiefer Laibung ab W-Ecke 3,5 / 8 / 12,5. **Nordseite:** gleiche Fenster, mindestens 3.
- **Farben:** Wand weiss (240,238,230), Dach braun 0x5d4a40 (Nordseite fast schwarz bemoost).

## 27. Heiligkreuz, Neuhausen (katholisch)
**Lage** (-1002.3, 1593.4), Boden 48,9. Neuromanische Basilika, Hauptfront n(.66,-.75): Giebel Traufe 15,4 / First 21,4; Seitenschiffe 8,2; Turm seitlich, Kante 8,2, Mitte (-988.2, 1589.4), Viereck bis 23,0, Spitze 42,1; Apsis rund, eigenes Kegeldach.
**Fotos:** kath.neuhausen-hallau.ch, commons (Kategorie Heiligkreuz-Kirche).
**Alles aus hellem gelblichgrauem Bruchquader** 0xc6bea2 (bossiert, Fugen deutlich), kein Putz. **Keine Uhr gesehen.**
- **Turmviereck:** Gesimse `b` 6,0 und 15,5; Zone dazwischen fast leer mit einem kreuzförmigen Schlitz `l 0: 12,5–14,0 b0,4`; auf 6,0 je ein Rundbogenfenster 6–7,6 b0,8. Glockenzone: je Seite **zwei** `f ±1,8: 18,0–21,1 b1,3` mit Lamellen in Blendbögen b2,6 bis 22,0. Rundbogenfries auf Konsolen, **Steinbrüstung** 22,0–23,3.
- **Vier runde Ecktürmchen** Ø 1,8, 22–25, mit braunen Kegeldächern bis 26,8.
- **Achteck** 23–31, Kante ~2,9: `f 0: 26,3–29,2 b1,2` mit Lamellen auf vier Seiten, kleine Quadratlöcher auf den anderen; darunter Rundbogen 23,5–24,9. **Helm** achteckig 31–42,1, **braune Ziegel** 0x4a4038; Kreuz mit Fahne.
- **Front- und Querhausgiebel:** Rundbogenfenster hoch, zu dreien (b1,2, 7–13), Rundbogenfries, im Giebel gestaffelte Blendbögen mit Rundfenster Ø1,4; Kreuzblume auf der Spitze.
- Dach braun mit grünlichem Moos 0x5b5344. Portal offen.

## 28. Stadtkirche St. Dionysius, Diessenhofen
**Lage** (8855.5, 522.4), Boden 24,6. Schiff Traufe 8,7 / First 16,3, Südseite 32,1 lang; Turm auf der Nordseite, Kante 7,7, Mitte (8855.5, 521.0), Wand 24,7, Giebel 26,9, Spitze 43,0.
**Fotos:** de.wikipedia.org (2), thurgauerzeitung.ch, alamy.de, flickr.com (4), diessenhofen.ch.
- **Turm:** je Seite von oben: **Uhr** Mitte 24,9, Ø 1,85, im geknickten Traufgiebel · `f ±0,85: 22,0–23,8 b1,2` **Zwillingsbogen** dunkel offen · Gesims `b 20,4` · `f ±0,85: 16,6–18,8 b1,2` · auf einer Seite Schlitz `l 0: 14,2–15,3 b0,4` · Gesims `b 13,3`. **Eckquader ja, grau** 0x9a968c, vom Boden bis 24,5.
- **Uhr** (Süd, Nord und eine Seitenwand gesehen): **schwarzer Ring, goldene Zahlen, blaue Mitte** 0x2f6fc0, goldene Zeiger.
- Kranzgesims grau, an der Mitte jeder Seite dreieckig aufgebogen. **Helm** achteckig 26,9–43, unten ausschwingend, **braunrote Schuppenziegel** 0x8a5f45, dunkle Grate; Goldkugel, Kreuz.
- **Südseite** n(-.11,.99): **7 Spitzbogenfenster** b1,3, Oberkante 7,6, Unterkante unter 4,4 (offen, rund 2,8), helle Fassung; ab W-Ecke 4,1 / 8,8 / 13,1 / 17,7 / 22,0 / 25,9 / 29,7. Portal offen. **Nordseite** westlich des Turms: mindestens 3 gleiche Fenster.
- **Farben:** Wand weiss (243,243,240), Dach braunrot gefleckt 0x7b4b3c, Rinnen Kupfer.

## 29. Klosterkirche Rheinau
**Lage** (-1628.8, 5983.7), Boden -23,9. Zwei Westtürme je 9,3 Kante, Mitten Nord (-1648, 5975) und Süd (-1645, 5996.8), Viereck bis 32,5, swisstopo-Spitze 47,0; Mittelfront 11,8 breit; Schiff Traufe 14,7, Querhaus Traufe 20,1 / Giebel 27,7.
**Fotos:** tripadvisor (frontal, Nordseite, Luftbild), kathrheinau.ch, rheinau.ch, data.geo.admin.ch kgs_07608_0003/_0004.
**Türme** (West n(-.99,.14); Viereck beider Türme gleich), Kalkquader hellgrau 0xcfcabb, Fugen sichtbar:
- `fs 0: 0–3,9 b2,6` Spitzbogentür braun · Steintafel 4,3–7,2 b1,7 · Gesims `b 7,8` · `fs 0: 7,9–10,8 b1,5` · Gesims `b 14,8` · **Rundfenster** `o 0: y16,0 Ø1,7` mit Masswerk · `fr 0: 19,8–20,7 b0,5` · Gesims `b 23,2` · **grosse Schallöffnung** `m 0: 23,5–28,4 b3,1` **Rundbogen mit gotischem Masswerk, dreiteilig, rote Läden** · Kranzgesims 30,9 · **Steinbalustrade** 31,1–32,5.
- **Achteck** 32,5–38,9, Ø 8, Quader; an vier Seiten **Erkerfenster mit roten Läden** 36–38 b1,1 auf Konsolen; Ecken mit **rotgoldenen Drachen-Wasserspeiern** 38,5, 1,1 vorstehend.
- **Uhr** nur am **Südturm** sicher (Achteckseiten Nordwest und Südwest): Mitte 36,8, Ø 1,9, **schwarzer Ring, goldene Zahlen, blaue Mitte** 0x3a78cf. Nordturm frontal ohne Uhr; Ostseiten offen.
- **Kuppelhaube:** geschweifte Zwiebel **ziegelrot** 0xa8382a, 38,9–44,3, grösste Breite 7,4 auf 41,5; **acht Grate mit buntem Zickzackband** (weiss, gelb, blau, rot) b0,45. Rote Spitze bis 47, **Goldkugel** 48, Kreuz, **goldener Posaunenengel** bis 53.
**Mittelfront** hellcreme (240,234,212): Portal `f 0: 0–4,3 b2,5` in Säulenrahmen mit Sprenggiebel bis 7,6 · `f 0: 8,3–14 b2,6`, Rahmen grau · Nischen mit Figuren `±4,6: 8,5–12,6 b1,4`, Dreiecksgiebel · unten Fenster `fr ±4,5: 2,4–5,4 b1,5`, Bogengiebel · Kranzgesims 18,7–19,5 · **Volutengiebel** 20,6–27,3 mit Figurennische und zwei Ovalen; Kreuz bis 30.
**Nordseite** n(-.14,-.99): gelblich (240,232,205), ockerfarbene Lisenen 0xcdb98a. Zwei Reihen: oben `f 8,4–13,7 b1,9`, unten Stichbogen `3,0–6,5 b2,0`. Von Osten: Chor 4,4 / 11,0; Querhaus 4,1 / 9,3; Schiff ab Querhaus 3,0 / 10,4 / 17,4 / 25,8. Querhausgiebel: Rahmen ocker, `o 0: y24,7 1,5×1,0`, Nische 0: 20–22, `o ±2,7: y21,3 Ø1,0`. Südseite Schiff vom Kreuzgang verdeckt, gleiche Fenster.
**Vierungsreiter** über dem Querhaus: Achteck dunkelrot 27–30, **Zwiebel Kupfer grün** 0x3f6b60 bis 33. Dach braunrot 0x6b4033.

## 30. Klosterkirche St. Michael, Paradies
**Lage** (3448.5, 1279.2), Boden 19,3. 46 lang, Traufe 10,3 / First 15,9, Chor im Osten vieleckig; Kloster im Norden angebaut. Dachreiter Kante 4,3, Mitte (3446.8, 1277.8), 13,5–18,5, Spitze 31,5.
**Fotos:** kath-amseeundrhy.ch, alamy.com, tripadvisor, gettyimages.co.uk, klostergutparadies.ch; kgs_05188_0010–0012.jpg (nur Klosterflügel).
- **Dachreiter** mit **graubraunen Schindeln** 0x776b60; vier Spitzgiebel bis 21,3 mit Kupferkante; an den Traufecken **Drachen-Wasserspeier**. **Süd** n(-.16,.99): `f ±0,4: 17,1–18,3 b0,45` und **quadratisches Zifferblatt** Mitte 15,6, 1,5 × 1,5, **weiss mit rötlichem Rand**, Zeiger dunkel. **Ost:** nur zwei Öffnungen, **keine Uhr**. Nord/West offen.
- **Helm** achteckig, sehr spitz, **braune Schuppenziegel** 0x5e4a3e; Goldkugel, Kreuz.
- **Südseite**, gemessen vom Wandknick bei x 3443: nach Westen `f 1,6: 6,4–9,3 b1,2` und darunter `fr 1,6: 3,7–4,6 b1,2` · **Portal** Spitzbogen 5,4: 0,3–3,0 b1,7, braun, darüber **rotes geschweiftes Blechdach** 3,6–5,2 b3,0 · `7,4` wie 1,6. Nach Osten: `f 4,3: 6,3–8,7 b1,4` über **halbrundem Treppentürmchen** r1,3, bis 5,0, mit Ziegelkegel bis 5,5 · Regenrohr 8,5 · drei hohe `f 3,0–8,0 b1,0` bei 9,6 / 14 / 18,5.
- **Chor:** je Seite hohes `f 2,6–8,4 b1,4`; eines vermauert mit Rundfenster oben.
- **Farben:** Wand weiss (241,240,235), Dach rotbraun bunt 0x7e4f3e.

## 31. Bergkirche St. Michael, Büsingen
**Lage** (5489.3, -347.5), Boden 41,9. Schiff 20,4 × 8,2, Traufe 6,4 / First 9,5; Turm auf der Südseite am Ostende, Kante 3,9, Mitte (5489.2, -346.1), Wand 13,5, Spitze 21,9; Chor niedriger (5,6).
**Fotos:** ekiba.de, kulturkirchen.com (2), maps.adac.de, bergkirche-buesingen.org.
- **Turm** glatt weiss, **keine Uhr, keine Quader, keine Gesimse**. Je Seite `f ±0,45: 11,5–13,3 b0,75` Zwillingsbogen mit grauer Steinfassung (S, W, N gesehen).
- **Helm** achteckig, unten leicht ausschwingend, **dunkelbraune Schuppen** 0x4f3d2e; Goldkugel, Fahne.
- **Südseite** n(.16,.99): kleine hochliegende `f 4,7–5,8 b0,4`, ab W-Ecke 6 / 9,5 / 13; nahe W-Ecke Rundbogentür b1,2 und Blendfenster. **Nordseite** n(-.16,-.99): `f 4,7–5,7 b0,45` ab O-Ecke 3,0 / 6,0 / 9,1 / 12,5, grösseres bei 17,6; Spitzbogenfenster 1,5: 3,2–4,4; kleines Rechteck 11: 1,5–2,3.
- **Westgiebel** ohne Fenster; auf 5,5 über die ganze Breite ein **Pultdach auf schrägen Holzstreben**, 1,2 tief; Dachüberstand 0,8 mit sichtbaren Balken.
- **Farben:** Wand weiss (244,243,238), Dach graubraun bemoost 0x6d5b4a. Umfassungsmauer aus Bruchstein rund um den Hügel.

## 32. Kirche Marthalen (reformiert, ZH)
**Lage** (1430.0, 7850.4), Boden 14,1. Traufe 7,8 / First 14,7, Osten vieleckig; **sechseckiger** Dachreiter Mitte (1430.2, 7850.2), 11,4–18,3; Spitze 43,6 (Nadel 25 m).
**Fotos:** it.wikipedia.org, shn.ch, youtube.com, kirche-wm.ch.
- **Dachreiter** graue Schindeln 0x5f676c; je Seite zwei Schlitze `±0,4: 13,0–14,8 b0,4`; **Uhr** (zwei Seiten gesehen) Mitte 16,7, Ø 2,3, **offener Ring kupferrot mit goldenen Zahlen, dunkle Mitte**, goldene Zeiger. Dunkelbraunes Traufbrett.
- **Helm** sechseckig, stark ausschwingend, dann sehr schlank, **graue Schindeln** 0x7c7a74; Kugel, Hahn.
- **Osten:** Rundbogenfenster in Gruppen: Schrägseiten zu zweien `f ±0,55: 2,2–4,9 b0,8`, Ostseite zu dreien. Südseite Paare schmaler Fenster; Zahl offen. Wand weiss, Dach graubraun 0x6e5f52.

## 33. Kirche Flaach (reformiert, ZH)
**Lage** (-1899.7, 13676.8), Boden -3,4. Turm am Nordende 7,0 × 6,7, Wand 17,9, **Satteldach** 22,7, Giebel Nord n(.3,-.95) und Süd; Schiff Traufe 7,8 / First 14,1.
**Fotos:** andelfinger.ch, wikidata, shn.ch.
- **Uhr** Nord und Süd im Giebel: Mitte 19,9, Ø 1,7, **schwarzer Ring, goldene Zahlen, blaue Mitte** 0x4f86bd.
- **Schallöffnungen:** Süd `f 0: 16,1–18,1 b0,9` · Nord `m 0: 15,4–18,0 b1,3` Spitzbogen zweiteilig · Ost/West `m 0: 14,9–17,6 b1,0`. Darunter `fr 0: 10,8–12,6 b0,5`, unten `f 0: 2–5,5 b1,1` (Nord, Ost).
- **Westseite** n(-.95,-.3): 4 `f 2,0–6,2 b1,0` ab N-Ecke 3,3 / 8 / 13,2 / 18 (das vierte verdeckt). Südgiebel `fr +0,3: 8,9–10,3 b0,5`. Keine Quader.
- **Farben:** Wand weiss (242,241,236), Dach dunkelgrau-braun 0x413a37. Goldkugel und Fahne auf dem First.

## Beifang: Kirche Laufen am Rheinfall (Laufen-Uhwiesen, ZH)
**Lage** (-1186.5, 2253.5), Boden 29,5; Dachreiter Kante 4,0, Mitte (-1185.5, 2253.7), 10,1–18,6; Spitze 31,3. Direkt über dem Rheinfall und darum gut sichtbar. **Foto:** kircheamrheinfall.ch.
- Dachreiter **dunkelrote Schindeln** 0x8a3527; je Seite `fr 0: 15,1–17,2 b2,4` dreigeteilt mit Lamellen und Holzsims; **Uhr** Mitte 13,7, Ø 2,1, **dunkler Ring, goldene Zahlen, blaue Mitte**. Helm: unten breites **grünes Kupferdach** 0x6f8f6c bis 21, darüber schlanke dunkle Nadel; Goldkugel, Hahn. Schiff offen.

---

# Zuordnung und offene Punkte
**Einträge in `kirchen_lage.json` richtig benannt** (über Kulturgüterinventar, Ortsnamen und Masse): -13009/658 Hallau katholisch (Satteldachturm 16,3/18,5; nicht geprüft) · -12443/3146 Wilchingen, zweiter Bau (kein Turm) · -3986/47 Beringen, zweiter Bau (nach den Massen ein Bau mit bis fast zum Boden gezogenem Steildach; nicht geprüft) · -2265/13996 bei Flaach, Turm 31 m, Name offen · -1966/5815 Rheinau Bergkirche (nicht geprüft) · -7684/13550 Eglisau · -7068/9185 wohl Rafz (keine Kachel im Spiel, nicht geprüft).

**Fehlt ganz im Spiel:** Thayngen reformierte Kirche (5930, -5798). Ebenfalls ohne Eintrag: die katholische Kirche Thayngen (Saalbau mit freistehendem Betonturm, Foto natourpark.ch). Im ganzen Reiat östlich von Lohn steht kein einziger Eintrag: Ob in Altdorf, Bibern, Hofen und Barzheim Kirchen stehen, ist nicht geprüft.

**Zwiebeln und Kuppeln fehlen im swisstopo-Modell:** Stein Burg, Ramsen katholisch, Rheinau (Haube vereinfacht). Diese drei brauchen eigene Rotationskörper.

**Uhrblätter, die es neu braucht** (Vorlage kennt schwarz/rot/gold und weiss/hellblau):
| Blatt | Ring | Mitte | Zahlen | Kirchen |
|---|---|---|---|---|
| A | schwarz | rot | gold | Neunkirch Berg, Gächlingen, Dörflingen, Buchthalen, Thayngen, Trasadingen (Ring grünlich) |
| B | schwarz | blau | gold | Neunkirch Stadt, Hallau Dorf, Diessenhofen, Rheinau, Flaach, Laufen |
| C | weiss | dunkelrot | schwarz | Wilchingen, Beggingen, Siblingen (Zahlen gold) |
| D | weiss | weiss/grau | schwarz | Beringen, Herblingen (Mitte dunkel), Buch, Wiesholz |
| E | grün | rot | gold | Osterfingen |
| F | schwarz | grün | gold | St. Maria, Lohn (hellgrün) |
| G | creme | graublau | dunkelgrau | Oberhallau |
| H | blau | blau | gold | Hemmental |
| I | offen, nur Ring | Lamellen/dunkel | gold | Löhningen, Marthalen, Neuhausen reformiert |
| K | schwarz | hellblau | weiss | Opfertshofen |
| L | dunkelrot | dunkelrot | hell | Ramsen katholisch |

**Ohne Uhr (belegt oder keine gesehen):** Stein Burg, Heiligkreuz Neuhausen, Büsingen Bergkirche, Ramsen reformiert.

**Durchgehend offen:** Rückseiten (meist die Seite zum Nachbarhaus), Unterkanten von Fenstern hinter Hecken, Portale von Thayngen, Neunkirch Bergkirche, Lohn, Dörflingen, Ramsen (alle), Heiligkreuz, Diessenhofen.
