"""Stellt eine Rocketbox-Figur (MIT) aufs E-Trottinett: Gelenke aus den Bewegungen zurückrechnen, Arme an den Lenker, Füsse hintereinander aufs Brett. Ausgabe roller/fahrer.bin (starres Netz, Arme getrennt für den Lenkerblick).
python3 tools/menschen/fahrer.py Male_Adult_05"""
import sys,struct,numpy as np
n=sys.argv[1]; d=open(f'menschen/{n}.bin','rb').read(); nv,n0,n1,nb,nf,st=struct.unpack('<6I',d[:24]); o=24
def nimm(t,k):
    global o
    a=np.frombuffer(d,t,k,o); o+=(a.nbytes+3)//4*4; return a
P=nimm('<f4',nv*3).reshape(-1,3).astype(float); N=nimm('i1',nv*4).reshape(-1,4)[:,:3]/127.; U=nimm('<u2',nv*2).reshape(-1,2); S=nimm('u1',nv*4).reshape(-1,4); W=nimm('u1',nv*4).reshape(-1,4)/255.; I0=nimm('<u2',n0); I1=nimm('<u2',n1); H=nimm('<f2',nb*nf*5*12).reshape(5,nf,nb,3,4).astype(float)
B=['Pelvis','Spine','Spine1','Spine2','Neck','Head','LCl','LUp','LFo','LHa','RCl','RUp','RFo','RHa','LTh','LCa','LFt','LTo','RTh','RCa','RFt','RTo']; ix={b:i for i,b in enumerate(B)}
def gelenk(p,c):      # Punkt, der bei Eltern- und Kindknochen in allen Bildern gleich liegt
    A=[];b=[]
    for a in(0,1,2,4):
        for f in range(0,nf,3): X,Y=H[a,f,ix[p]],H[a,f,ix[c]]; A.append(X[:,:3]-Y[:,:3]); b.append(Y[:,3]-X[:,3])
    j,r,_,_=np.linalg.lstsq(np.concatenate(A),np.concatenate(b),rcond=1e-3); return j
M=H[1,0].copy(); w=lambda b,j:M[ix[b],:,:3]@j+M[ix[b],:,3]
def dreh(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def setz(bs,R,von,nach):
    for b in bs: i=ix[b]; M[i,:,3]=R@(M[i,:,3]-von)+nach; M[i,:,:3]=R@M[i,:,:3]
def glied(p,a,b,c,rest,ziel,pol):      # zwei Knochen auf ein Ziel, Knick zeigt nach pol
    js,je,jw=gelenk(p,a),gelenk(a,b),gelenk(b,c); s,e,h=w(a,js),w(b,je),w(b,jw); l1,l2=np.linalg.norm(e-s),np.linalg.norm(h-e); z=np.array(ziel,float); v=z-s; D=min(np.linalg.norm(v),(l1+l2)*.995); v/=np.linalg.norm(v); q=(l1*l1-l2*l2+D*D)/(2*D); hh=np.sqrt(max(0,l1*l1-q*q)); pl=np.array(pol,float); pl-=v*(pl@v); pl/=np.linalg.norm(pl); e2=s+v*q+pl*hh; h2=s+v*D
    R=dreh(e-s,e2-s); setz([a],R,s,s); R=dreh(h-e,h2-e2); setz([b],R,e,e2); print(a,'Längen',round(l1,3),round(l2,3),'Ende',h2.round(3)); return h,h2,R
ft=[w('LCa',gelenk('LCa','LFt')),w('RCa',gelenk('RCa','RFt'))]; becken=w('Pelvis',gelenk('Pelvis','Spine')); print('Knöchel',[f.round(3) for f in ft],'Becken',becken.round(3)); vorn=1 if True else -1
hoch=.165; M[:,1,3]+=hoch-.035; M[:,2,3]+=-.10-becken[2]; M[:,0,3]-=becken[0]      # auf dem Brett, leicht in den Knien
for i in range(6): pass
kn=ft[0][1]+hoch; links=1 if ft[0][0]>0 else -1
for s,z,x in(('L',.10,.028*links),('R',-.24,-.028*links)):
    h,h2,R=glied('Pelvis',s+'Th',s+'Ca',s+'Ft',None,(x,kn,z),(x*2.2,0,1)); a=.12*links*(1 if s=='L' else 3.2); T=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); setz([s+'Ft',s+'To'],T,h,h2)
for s,q in(('L',links),('R',-links)):
    h,h2,R=glied(s+'Cl',s+'Up',s+'Fo',s+'Ha',None,(.225*q,1.085,.20),(.9*q,-.8,-.25)); setz([s+'Ha'],R,h,h2)
    v=w(s+'Ha',gelenk(s+'Fo',s+'Ha')); m=(S[:,0]==ix[s+'Ha'])&(W[:,0]>.8); c=(np.einsum('ij,nj->ni',M[ix[s+'Ha'],:,:3],P[m])+M[ix[s+'Ha'],:,3]).mean(0); R=dreh(c-v,np.array([.0,-.10,.99])); setz([s+'Ha'],R,v,v)
V=np.zeros((nv,3)); K=np.zeros((nv,3))
for k in range(4): A=M[S[:,k]]; V+=W[:,k:k+1]*(np.einsum('nij,nj->ni',A[:,:,:3],P)+A[:,:,3]); K+=W[:,k:k+1]*np.einsum('nij,nj->ni',A[:,:,:3],N)
K/=np.linalg.norm(K,axis=1,keepdims=True); arm=np.isin(S,[ix[s+b] for s in 'LR' for b in('Up','Fo','Ha')]); aw=(W*arm).sum(1); T=I0.reshape(-1,3); a=(aw[T]>.6).all(1); T=np.concatenate([T[a],T[~a]])
print('Ecken',nv,'Dreiecke',len(T),'davon Arme',a.sum(),V.min(0).round(2),V.max(0).round(2)); open('roller/fahrer.bin','wb').write(struct.pack('<4I',nv,int(a.sum())*3,len(T)*3,0)+np.round(V*8000).astype('<i2').tobytes()+(b'\0\0' if nv%2 else b'')+np.c_[np.round(K*127),np.zeros(nv)].astype('i1').tobytes()+U.tobytes()+T.astype('<u2').tobytes())
np.savez('/tmp/fahrer.npz',V=V,T=T,U=U,a=a.sum())
