"""Landmark labels (+ Munot centroid etc.) appended to world.json after prep_tlm."""
import json, shapely
from pyogrio import raw
D='out/data'; w=json.load(open(f'{D}/world.json')); idx=json.load(open(f'{D}/index.json')); E0,N0=idx['origin']
def poly(l,where):
    m,f,g,fl=raw.read('work/tlm_sh.gpkg',layer=l,where=where); return shapely.union_all([shapely.force_2d(shapely.from_wkb(x)) for x in g])
c=lambda l,wh: poly(l,wh).centroid
mun=c('nutz',"name='Festung Munot'"); gel=c('nutz',"name='Schulhaus Gelbhausgarten'"); lau=c('nutz',"name='Schloss Laufen'"); wor=c('nutz',"name='Schlössli Wörth'")
cha=c('nutz',"name='Ausbildungszentrum Charlottenfels'"); kss=c('frei',"name like 'Wasser- und Wellnesspark KSS%'"); iwa=c('fp',"name='IWC Arena'"); ksp=c('nutz',"name='Spitäler Schaffhausen, Kantonsspital'"); stg=c('nutz',"name='Schulhaus Steig'"); stw=c('fp',"name='Sternwarte Schaffhausen'"); sbr=c('fp',"name='Stadion Breite'")
FOOD=[('Güterhof', 2690272.0, 1283463.0), ('Villa Sommerlust', 2690728.5, 1283357.9), ("D'Chuchi", 2690011.8, 1283518.0), ('Klosterhalle', 2689803.8, 1283667.4), ('Haberhuus Bar & Food', 2689593.8, 1283429.3), ('Wirtschaft zum Frieden', 2689636.5, 1283417.6), ('Gerberstube', 2690067.8, 1283509.1), ('Beckenburg', 2689603.5, 1283259.1), ('Al Andalus', 2690123.3, 1283486.1), ('OSO Restaurant', 2689843.0, 1283614.3), ('Fass Beiz', 2689897.8, 1283756.4), ('Neu Sternen', 2689834.0, 1283766.1), ("noah's Schützenstube", 2689814.3, 1283830.0), ('Schützenhaus', 2689166.3, 1283921.1)]
L=[(n+' · Restaurant',x,y,14) for n,x,y in FOOD]+[('Haus zum Ritter',2689797,1283526,16),('Zum Goldenen Ochsen',2689722,1283732,16),('Haus zum Steinbock',2689622,1283578,16),('Kaufleutstube',2689816,1283600,16),('Rathaus',2689752,1283513,16),('Zunfthaus Schmiedstube',2689821,1283525,16),('Zunfthaus Herrenstube',2689690,1283539,16),('Zunfthaus zum Rüden',2689597,1283581,16),('Zunfthaus Gerberstube',2690067,1283514,16),('Haus zum Luchs',2689654,1283415,16),('Haus zum Korallenbaum',2689740,1283430,16),('Korn- und Kaufhaus',2689621,1283450,16),('Grosses Haus · Stadtarchiv',2689709,1283643,16),('Stadthaus',2689765,1283616,16),('Stadtbibliothek',2689962,1283440,16),('Kammgarn',2689898,1283345,16),('Altes Zeughaus',2689774,1283417,16),('Haus zur Wasserquelle · Zieglerburg',2689966,1283534,16),('Staatsarchiv',2689750,1283480,16),('Haberhaus',2689588,1283430,16),('Bachschulhaus',2689918,1283851,16),('Rheinfallfelsen',2688322,1281495,25),('Museum zu Allerheiligen',2689862,1283379,32),('Münster',2689926,1283424,28),('Münsterplatz',2689862,1283452,30),('Kloster Allerheiligen',2689905,1283399,80),('Munot',mun.x,mun.y,110),('St. Johann',2689899,1283556,60),('Obertorturm',2689568,1283586,40),
   ('Mohrenbrunnen',2689697,1283632,14),('Landsknechtbrunnen',2689690,1283578,10),('Fronwagplatz',2689700,1283610,45),('Herrenacker',2689700,1283450,50),('Bahnhof Schaffhausen',2689640,1283745,70),
   ('IWC Schaffhausen',2690018,1283339,50),('Rhybadi',2690120,1283335,45),('Schifflände · Güterhof',2690280,1283450,60),('Flurlingerbrücke',2689199,1283089,55),('Feuerthaler Brücke',2690225,1283354,50),('Rhyfall Village (RIVI)',2688200,1281980,110),
   ('BBC Arena',2690680,1286225,90),('Schulhaus Gelbhausgarten',gel.x,gel.y,70),('Steigkirche',2689304,1283431,60),('Coop Rhymarkt (Feuerthalen)',2690690,1282930,85),
   ('Rheinfall',2688230,1281420,140),('Schloss Laufen',lau.x,lau.y,70),('Schlössli Wörth',wor.x,wor.y,50),('Schloss Charlottenfels',cha.x,cha.y,80),
   ('KSS Freizeitpark',kss.x,kss.y,110),('IWC Arena',iwa.x,iwa.y,80),('ABB',2690270.2,1284909.0,70),('Georg Fischer',2690420.3,1284911.3,70),('Kantonsspital Schaffhausen',ksp.x,ksp.y,110),('Steigschule',stg.x,stg.y,70),('Säckelamtshüsli',2688729.5,1285038.5,60),('Schwabentor',2689834,1283916,40),('Fronwagturm',2689681,1283552,30),('Sternwarte Schaffhausen',stw.x,stw.y,60),('Altes Stadion Breite',sbr.x,sbr.y,110),('Herblinger Markt',2691987,1286300,110),('Flurlingersteg',2689207.3,1281987.5,55)]
w['lm']['flag']=[round(2688322.3-E0,1),round(N0-1281494.6,1)]
w['lm']['ships']=[[round(2690262-E0,1),round(N0-1283412,1),1.62]]
w['lm']['mohren']=[round(2689697-E0,1),round(N0-1283632,1)]
w['lm']['landsknecht']=[round(2689690-E0,1),round(N0-1283578,1)]
w['lm']['food']=[{'n':n,'p':[round(x-E0,1),round(N0-y,1)]} for n,x,y in FOOD]
w['lm']['labels']=[{'n':n,'p':[round(x-E0,1),round(N0-y,1)],'r':r} for n,x,y,r in L]
json.dump(w,open(f'{D}/world.json','w'),separators=(',',':')); print(len(L))
