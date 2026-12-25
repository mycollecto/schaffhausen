"""Pack game data for the web: orthophotos JPEG -> WebP, binaries -> gzip (.bgz, unpacked in the browser)."""
import glob,os,gzip,sys
from multiprocessing import Pool
from PIL import Image
S=sys.argv[1]; D=sys.argv[2]; os.makedirs(D,exist_ok=True)
def f(p):
    b=os.path.basename(p)
    if p.endswith('.jpg'):
        o=f'{D}/{b[:-4]}.webp'
        if not os.path.exists(o):
            q=78 if b.startswith('o_') else 74 if b.startswith('o2_') else 70
            Image.open(p).convert('RGB').save(o+'.tmp','WEBP',quality=q,method=4); os.rename(o+'.tmp',o)
    else:
        with open(f'{D}/{b[:-4]}.bgz','wb') as h: h.write(gzip.compress(open(p,'rb').read(),9,mtime=0))
if __name__=='__main__':
    if len(sys.argv)>3: L=sorted(glob.glob(S+'/'+sys.argv[3]+'*.bin'))   # only one kind: the finished terrain tiles g_* come from prep_fit.py
    else: L=sorted(glob.glob(S+'/*.bin'))+sorted(glob.glob(S+'/o_*.jpg'))+sorted(glob.glob(S+'/o2_*.jpg'))+sorted(glob.glob(S+'/o4_*.jpg'))
    with Pool(2) as p: p.map(f,L,chunksize=1)
    print('done',len(L))
