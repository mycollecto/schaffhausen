// Sehenswürdigkeiten und Ausflugsziele, abgeglichen mit Tripadvisor, Wanderlog, dem Kulturgüterinventar (A-Objekte) und OpenStreetMap (Stand 22.12.2026)
export const SEHENSWERT = [
  ['Wahrzeichen', [['Munot', 672, -110], ['Rheinfall', -1500, 1960], ['Rhyfall Tower', -1330, 1514], ['Schwabentor', 334, -416], ['Obertorturm', 68, -86], ['Fronwagturm', 182, -43], ['Bahnhof', 90, -190]]],
  ['Aussicht', [['Säckelamtshüsli', -750, -1531], ['Känzeli Steig', 6, -593], ['Rheinfall-Blick', -1556, 1870], ['Känzeli Schloss Laufen', -1193, 2081]]],
  ['Altstadt', [['Fronwagplatz', 200, -43], ['Haus zum Ritter', 300, -38], ['Haus zum Goldenen Ochsen', 222, -232], ['Rathaus', 252, -13], ['Herrenacker', 150, 55], ['Haberhaus', 88, 70], ['Stadttheater', 194, 28], ['Mohrenbrunnen', 197, -132], ['Landsknechtbrunnen', 190, -78], ['Altes Zeughaus', 274, 83], ['Mosergarten', 515, 102], ['Stadtbibliothek', 462, 60], ['Gerberstube', 567, -14]]],
  ['Kirchen und Kloster', [['Kirche St. Johann', 390, -60], ['Kloster Allerheiligen', 362, 72], ['Steigkirche', -289, -580], ['Kirche St. Maria', -196, 69], ['Klostergut Paradies', 3311, 1139], ['Bergkirche St. Moritz', -12750, -532]]],
  ['Museen', [['Museum zu Allerheiligen', 360, 132], ['IWC-Uhren-Museum', 454, 173], ['IWC Manufakturzentrum', -800, -4120], ['Museum Stemmler', 277, -77], ['Museum im Zeughaus', -458, -603], ['Smilestones', -1234, 1523], ['Rhyality', -942, 1989], ['Forstmuseum', -2527, 1755], ['Kammgarn', 420, 225]]],
  ['Schlösser und Villen', [['Schloss Laufen', -1190, 2170], ['Schlössli Wörth', -1397, 2023], ['Schloss Charlottenfels', -705, 690], ['Villa Sommerlust', 1228, 142]]],
  ['Rhein', [['Schifffahrt nach Stein am Rhein', 771, 56], ['Schifflände', 733, 40], ['Güterhof', 772, 37], ['Rhybadi', 600, 140], ['Lindli Rheinuferpark', 1763, 618]]],
  ['Freizeit und Natur', [['Sternwarte', -1602, -1047], ['Engeweiher', -1775, -660], ['KSS Freizeitpark', -724, -917], ['IWC Arena', -665, -1023], ['BBC Arena', 1152, -2727], ['Waldfriedhof', 1676, -1386]]],
  ['Rheinaufwärts', [['Bergkirche St. Michael Büsingen', 5483, -350], ['Kloster St. Katharinental', 7940, 420], ['Holzbrücke Diessenhofen', 9000, 480], ['Siegelturm', 9091, 607], ['Unterhof Diessenhofen', 8832, 580], ['Hemishofer Eisenbahnbrücke', 15262, 2480]]],
  ['Stein am Rhein', [['Rathausplatz Stein am Rhein', 17237, 3780], ['Untertor', 17098, 3625], ['Obertor', 17251, 3637], ['Kloster St. Georgen', 17290, 3860], ['Schifflände Stein am Rhein', 17085, 3750], ['Kirche Burg', 17180, 4097], ['Insel Werd', 17809, 4245], ['Burg Hohenklingen', 17160, 2970]]],
  ['Randen', [['Beringer Randenturm', -3760, -957], ['Siblinger Randenturm', -7310, -2675], ['Schleitheimer Randenturm', -7001, -6055], ['Hagenturm', -4877, -8608]]],
];
// Auswahlliste auf der Karte: beliebt (Tripadvisor, Wanderlog) und mit dem Auto gut erreichbar; alle übrigen Orte bleiben über Suche und Karte erreichbar
export const TOP = [
  ['Rheinfall und Neuhausen', ['Rheinfall', 'Schloss Laufen', 'Schlössli Wörth', 'Rheinfall-Blick', 'Rhyfall Tower', 'Schloss Charlottenfels']],
  ['Altstadt', ['Munot', 'Bahnhof', 'Haus zum Ritter', 'Fronwagplatz', 'Kloster Allerheiligen', 'Kirche St. Johann', 'Schwabentor', 'Obertorturm', 'Herrenacker']],
  ['Am Rhein', ['Schifffahrt nach Stein am Rhein', 'Schifflände', 'Rhybadi', 'IWC-Uhren-Museum', 'Lindli Rheinuferpark', 'Klostergut Paradies']],
  ['Breite und Herblingen', ['Säckelamtshüsli', 'Sternwarte', 'Engeweiher', 'KSS Freizeitpark', 'BBC Arena', 'IWC Manufakturzentrum']],
  ['Rheinaufwärts', ['Kloster St. Katharinental', 'Holzbrücke Diessenhofen', 'Rathausplatz Stein am Rhein', 'Schifflände Stein am Rhein', 'Burg Hohenklingen']],
  ['Klettgau', ['Bergkirche St. Moritz']],
  ['Randen', ['Beringer Randenturm', 'Siblinger Randenturm', 'Schleitheimer Randenturm', 'Hagenturm']],
];
// Zielkarten mit Bild am unteren Rand der Karte: Name aus der Liste oben, Bilddatei in titel/ziel
export const BILDZIELE = [['Munot', 'munot'], ['Rheinfall', 'rheinfall'], ['Schwabentor', 'schwabentor'], ['Haus zum Ritter', 'ritter'], ['Fronwagplatz', 'fronwagplatz'], ['Schifflände', 'schifflaende']];
// Startet statt einer einfachen Zielführung die freiwillige Tour über alle vier Randentürme
export const TOUR4 = 'Vier-Türme-Tour';
// Ortsnamen der Karte, deren Punkt neben dem Ort lag: Ortszentrum nach swissTLM3D, Brückenmitte, beim Mühlental die Strasse im Tal
export const LAGE = { Beringen: [-4339, -187], Merishausen: [-1744, -7231], Beggingen: [-7327, -7793], 'Dörflingen': [6919, -1182], Willisdorf: [7787, 1378], Flurlingen: [-205, 1321], Uhwiesen: [216, 2830], Dachsen: [-1254, 3178], Herblingen: [2339, -3255], 'Mühlental': [-20, -1434], 'Flurlinger Brücke': [-301, 411] };
// Anfahrt, wo die nächste Strasse nicht der Zugang ist: öffentlicher Parkplatz nach swissTLM3D
export const ANFAHRT = { 'KSS Freizeitpark': [-608, -916], Waldfriedhof: [1470, -1345], 'Insel Werd': [17813, 4479] };
export const anfahrt = z => { const a = ANFAHRT[z.n]; return a ? { ...z, x: a[0], z: a[1] } : z; };
// Beschriftung der Karte: Lage aus dieser Datei vor der Lage aus dem Aufruf; da(x, z) sagt, ob es dort eine Karte gibt
export const kartenorte = (orte, da) => { const S = new Map(SEHENSWERT.flatMap(g => g[1]).map(z => [z[0], z])); return orte.map(o => S.get(o[0]) || (LAGE[o[0]] ? [o[0], ...LAGE[o[0]]] : o)).filter(o => da(o[1], o[2])); };
