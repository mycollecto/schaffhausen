"""Neues Gebiet in data/ einfügen: python3 tools/merge_gebiet.py <arbeitsordner>  (Kacheln, Strassen, Häuser, Bewuchs, Luftbilder; Randkacheln werden aufgefrischt)"""
import json,sys,glob,os,shutil,gzip,numpy as np
from multiprocessing import Pool
from PIL import Image
R=sys.argv[1]; K=json.load(open(f'{R}/work/kacheln.json')); ALT={'2687_1282'}   # dort hat der Bestand die vollständigeren Strassen
RAND=[t for t in K['rand'] if t not in ALT]
def bild(p):
    o='data/'+os.path.basename(p)[:-4]+'.webp'; b=os.path.basename(p)
    if not os.path.exists(o): Image.open(p).convert('RGB').save(o,'WEBP',quality=78 if b.startswith('o_') else 74 if b.startswith('o2_') else 70,method=4)
if __name__=='__main__':
    for t in K['neu']+RAND:
        for k in 'gb':
            p=f'{R}/schaffhausen/data/{k}_{t}.bgz'
            if os.path.exists(p): shutil.copy(p,f'data/{k}_{t}.bgz')
    with Pool(2) as p: p.map(bild,[q for t in K['neu'] for k in ('o','o2','o4') for q in glob.glob(f'{R}/out/data/{k}_{t}.jpg')],chunksize=1)
    a=json.load(open('data/roads.json')); b=json.load(open(f'{R}/out/data/roads.json')); N=a['_names']; ix={n:i for i,n in enumerate(N)}
    def nr(i):
        if i<0: return -1
        n=b['_names'][i]
        if n not in ix: ix[n]=len(N); N.append(n)
        return ix[n]
    neu={t:[r[:4]+[nr(r[4])]+r[5:] for r in b.get(t,[])] for t in K['neu']+K['rand']}
    for t,L in neu.items():
        alt=a.get(t,[]); S={(r[0],r[1],r[2],tuple(r[3])) for r in alt}; a[t]=alt+[r for r in L if (r[0],r[1],r[2],tuple(r[3])) not in S]
    a['_names']=a.pop('_names'); json.dump(a,open('data/roads.json','w'),separators=(',',':'),ensure_ascii=False)
    i=json.load(open('data/index.json')); H={t['id'] for t in i['tiles']}
    for t in K['neu']:
        if t not in H: i['tiles'].append({'id':t,'b':os.path.exists(f'data/b_{t}.bgz'),'tris':0})
    json.dump(i,open('data/index.json','w'),separators=(',',':'))
    # Kantenprobe
    g={}
    for f in glob.glob('data/g_*.bgz'): g[os.path.basename(f)[2:11]]=np.frombuffer(gzip.open(f).read()[:251*251*2],'<u2').reshape(251,251).astype(int)
    for t in g:
        e,n=map(int,t.split('_'))
        for q,x,y in ((f'{e+1}_{n}',lambda a:a[:,-1],lambda a:a[:,0]),(f'{e}_{n-1}',lambda a:a[-1],lambda a:a[0])):
            if q in g:
                d=np.abs(x(g[t])-y(g[q]))/50
                if d.max()>.15: print('Kante',t,q,round(d.max(),2),(d>.15).sum())
    print(len(g),'Kacheln')
