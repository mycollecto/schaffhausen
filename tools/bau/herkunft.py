"""Übersetzt Stellen im gebündelten spiel.js zurück zu Datei und Funktion (eigene Quellkarte in /tmp, spiel.js bleibt unberührt)."""
import json,os,re,subprocess,bisect
B64={c:i for i,c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/')}
class Herkunft:
  def __init__(s,proj):
    s.ok=False; d=f'/tmp/herkunft_{os.getpid()}'; os.makedirs(d,exist_ok=True)
    try:
      js=open('/home/claude/bau/package.json').read(); open(d+'/package.json','w').write(js); os.path.lexists(d+'/node_modules') or os.symlink('/home/claude/bau/node_modules',d+'/node_modules')
      m=open(proj+'/tools/bau/bau.mjs').read().replace("outfile:R+'spiel.js'",f"outfile:'{d}/spiel.js',sourcemap:'external',sourcesContent:true"); open(d+'/bau.mjs','w').write(m)
      subprocess.run(['node','bau.mjs'],cwd=d,env={**os.environ,'PROJ':proj},check=True,capture_output=True,timeout=120)
      s.gleich=open(d+'/spiel.js').read()==open(proj+'/spiel.js').read(); k=json.load(open(d+'/spiel.js.map')); s.src=[os.path.basename(x) for x in k['sources']]; s.txt=[t.split('\n') for t in k['sourcesContent']]; s.L=[]; q=[0,0,0]
      for z in k['mappings'].split(';'):
        c=0; l=[]
        for g in z.split(','):
          if not g: continue
          v=[]; sh=n=0
          for ch in g:
            b=B64[ch]; n|=(b&31)<<sh
            if b&32: sh+=5
            else: v.append(-(n>>1) if n&1 else n>>1); sh=n=0
          c+=v[0]
          if len(v)>3: q=[q[i]+v[i+1] for i in range(3)]; l.append((c,*q))
        s.L.append(l)
      s.ok=s.gleich
    except Exception as e: s.fehler=str(e)[:300]
  def stelle(s,zeile,spalte):
    l=s.L[zeile-1]; i=bisect.bisect(l,(spalte-1,1e9))-1
    if i<0: return None
    _,q,z,c=l[i]; return s.src[q],z+1,c,s.txt[q][z][:c]
  def name(s,stack):
    """erste Stelle ausserhalb von three und den Hilfen in kit.js -> 'datei.js:Zeile Funktion'"""
    if not s.ok: return '?'
    for a,b in re.findall(r'spiel\.js[^:\s]*:(\d+):(\d+)',stack or ''):
      r=s.stelle(int(a),int(b))
      if not r or r[0].startswith('three') or r[0]=='kit.js': continue
      f=re.findall(r'(?:function\*? (\w+)|(\w+) = (?:async )?(?:function|\([^()]*\) =>|\w+ =>))',r[3]); f=[x or y for x,y in f]
      return f'{r[0]}:{r[1]}'+(' '+f[-1] if f else '')
    return '?'
