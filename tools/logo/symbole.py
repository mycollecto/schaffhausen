"""Alle Symbole aus logo/symbol.svg: App (randlos, rund beschneidbar), iPhone, Browser-Tab. python3 tools/logo/symbole.py"""
import re,subprocess,io
from PIL import Image
S=open('logo/symbol.svg').read()
def bild(box,n):
    s=re.sub(r'viewBox="[^"]*"',f'viewBox="{box}"',S,count=1).replace('</defs>','</defs><path fill="#ffb14f" d="M340 200h1370v110H340z"/>',1)      # Himmel nach oben verlängert
    return Image.open(io.BytesIO(subprocess.run(['rsvg-convert','-w',str(n*2),'-h',str(n*2)],input=s.encode(),stdout=subprocess.PIPE,check=True).stdout)).convert('RGB').resize((n,n),Image.LANCZOS)
APP='498 345 1050 1050'; RUND='368 215 1310 1310'; TAB='743 385 560 560'
bild(APP,192).save('icon-192.png'); bild(APP,512).save('icon-512.png'); bild(APP,180).save('icon-180.png')
bild(RUND,192).save('icon-rund-192.png'); bild(RUND,512).save('icon-rund-512.png')
t=re.sub(r'viewBox="[^"]*"',f'viewBox="{TAB}"',S,count=1); open('logo/tab.svg','w').write(t)
b=[bild(TAB,n) for n in (16,32,48)]; b[2].save('favicon.ico',sizes=[(16,16),(32,32),(48,48)],append_images=b[:2])
