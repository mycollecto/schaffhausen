"""Erker an die richtigen Häuser: python3 tools/prep_erker.py  liest tools/erker.json (Adressen), holt die Lage der Adressen bei swisstopo (amtliches Gebäudeadressverzeichnis)
und setzt in data/fronten.json Feld 14 und in data/world.json (fr) Feld 11 auf 1 oder 0."""
import json,urllib.request,urllib.parse,math,os,time
A=json.load(open('tools/erker.json')); P='tools/erker_lage.json'; L=json.load(open(P)) if os.path.exists(P) else {}
for s,nn in A.items():
    if s[0]=='_': continue
    for n in nn:
        k=f'{s} {n}'
        if k in L: continue
        u='https://api3.geo.admin.ch/rest/services/api/SearchServer?type=locations&origins=address&sr=2056&limit=5&searchText='+urllib.parse.quote(k+' 8200 Schaffhausen')
        R=json.load(urllib.request.urlopen(u,timeout=20))['results']; t=[r['attrs'] for r in R if r['attrs']['detail'].lower().startswith(k.lower().replace('ä','ae').replace('ü','ue').replace('ö','oe')+' 8200')]
        if t: L[k]=[round(t[0]['y']-2689500,1),round(1283500-t[0]['x'],1)]
        else: print('nicht gefunden',k,[r['attrs']['detail'] for r in R][:3])
        time.sleep(.1)
json.dump(L,open(P,'w'),ensure_ascii=False,indent=0)
def setze(F,feld):
    n=0; weit=[]
    for f in F:
        while len(f)<=feld: f.append(0)
        f[feld]=0
    for k,(x,z) in L.items():
        b=None; bd=9
        for f in F:
            w=f[5]*f[7]
            if w<3 or f[8]<3 or f[7]<1 or f[9]==9: continue
            u=(x-f[0])*f[2]+(z-f[1])*f[3]; a=(x-f[0])*-f[3]+(z-f[1])*f[2]      # a > 0: vor dem Haus
            d=math.hypot(max(0,-u,u-w)*1.5,a)-min(w,10)*.12
            if d<bd: bd=d; b=f
        if b: n+=b[feld]==0; b[feld]=1
        else: weit.append(k)
    print('Erker',n,'ohne Front',weit)
F=json.load(open('data/fronten.json')); setze(F,14); json.dump(F,open('data/fronten.json','w'),separators=(',',':'))
W=json.load(open('data/world.json')); setze(W['fr'],11); json.dump(W,open('data/world.json','w'),separators=(',',':'),ensure_ascii=False)
