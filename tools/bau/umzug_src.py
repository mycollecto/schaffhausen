# Trockenlauf 23.12.2026: verschiebt die Module nach src/ und passt die import-Pfade an. Nur in einer Arbeitskopie: python3 -I umzug_src.py <Ordner>. Danach in tools/bau/bau.mjs den Einstieg auf src/kern/main.js setzen, bauen, md5 von spiel.js vergleichen (muss gleich bleiben).
import re,os,shutil
import sys; P=os.path.join(os.path.abspath(sys.argv[1]),'')
Z={'kern':'main geraet kit sicht','welt':'world karte himmel gras baum fall dinge parkplatz tank zonen fassaden','orte':'orte altstadt diessenhofen hallau innen iwc johann randen schifflaende steigkirche stein wahrzeichen ziele schau','fahren':'wagen nav drift velo zufuss menschen unschaerfe','ton':'ton'}
W={n+'.js':f'src/{d}/{n}.js' for d,l in Z.items() for n in l.split()}
have={f for f in os.listdir(P) if f.endswith('.js') and f not in('spiel.js','sw.js')}
print('ohne Ziel',have-set(W),'fehlt',set(W)-have)
T=0
for f,z in W.items():
    if f not in have: continue
    s=open(P+f).read()
    def r(m):
        global T
        q=os.path.normpath(m[3]); n=W.get(q,q); rel=os.path.relpath(n,os.path.dirname(z)); T+=1
        return m[1]+m[2]+(rel if rel.startswith('.') else './'+rel)+m[2]
    s=re.sub(r'''(\bfrom\s*|\bimport\s*\(?\s*)(['"])(\.{1,2}/[^'"]+\.js)\2''',r,s)
    os.makedirs(os.path.dirname(P+z),exist_ok=True); open(P+z,'w').write(s); os.remove(P+f)
print('Pfade geändert',T)
