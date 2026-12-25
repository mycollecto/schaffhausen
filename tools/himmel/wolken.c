// Rechnet einen Himmel mit Volumenwolken als Rundumbild (Azimut x Höhenwinkel). Eigene Umsetzung: 3D-Rauschen, Strahlverfolgung, genäherte Mehrfachstreuung.
// wolken <modus 0 Tag|1 Goldene Stunde> <breite> <hoehe> <hintergrund.f32 oder -> <aus.f32>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
typedef struct{float x,y,z;}V;
#define N 128
#define D 32
static float B[N*N*N],Dt[D*D*D]; static int W,H,MO; static float *bg,*out; static V S;
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mx(float a,float b,float t){return a+(b-a)*t;}
static inline float ss(float a,float b,float x){float t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t);} static inline float rm(float v,float a,float b,float c,float d){return c+(v-a)/(b-a)*(d-c);}
static unsigned h3(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;h^=h>>16;h*=2246822519u;return h^(h>>13);}
static float r1(int x,int y,int z,int k){return (h3(x+k*17,y+k*59,z+k*83)&0xffffff)/16777216.f;}
static float grad(int x,int y,int z,float a,float b,float c){int h=h3(x,y,z)&15;float u=h<8?a:b,v=h<4?b:(h==12||h==14)?a:c;return((h&1)?-u:u)+((h&2)?-v:v);}
static float perl(float x,float y,float z,int p){int i=floorf(x),j=floorf(y),k=floorf(z);float f=x-i,g=y-j,h=z-k,u=f*f*f*(f*(f*6-15)+10),v=g*g*g*(g*(g*6-15)+10),w=h*h*h*(h*(h*6-15)+10);
#define M(a) (((a)%p+p)%p)
#define G(a,b,c) grad(M(i+a),M(j+b),M(k+c),f-a,g-b,h-c)
 return mx(mx(mx(G(0,0,0),G(1,0,0),u),mx(G(0,1,0),G(1,1,0),u),v),mx(mx(G(0,0,1),G(1,0,1),u),mx(G(0,1,1),G(1,1,1),u),v),w);}
static float wor(float x,float y,float z,int p){int i=floorf(x),j=floorf(y),k=floorf(z);float b=9;for(int a=-1;a<2;a++)for(int c=-1;c<2;c++)for(int e=-1;e<2;e++){int X=M(i+a),Y=M(j+c),Z=M(k+e);float dx=i+a+r1(X,Y,Z,1)-x,dy=j+c+r1(X,Y,Z,2)-y,dz=k+e+r1(X,Y,Z,3)-z,d=dx*dx+dy*dy+dz*dz;if(d<b)b=d;}return 1-cl(sqrtf(b),0,1);}
static float samp(const float*T,int n,float x,float y,float z){x*=n;y*=n;z*=n;int i=floorf(x),j=floorf(y),k=floorf(z);float f=x-i,g=y-j,h=z-k;int m=n-1,i1=(i+1)&m,j1=(j+1)&m,k1=(k+1)&m;i&=m;j&=m;k&=m;
#define T_(a,b,c) T[((c)*n+(b))*n+(a)]
 return mx(mx(mx(T_(i,j,k),T_(i1,j,k),f),mx(T_(i,j1,k),T_(i1,j1,k),f),g),mx(mx(T_(i,j,k1),T_(i1,j,k1),f),mx(T_(i,j1,k1),T_(i1,j1,k1),f),g),h);}
static float U,O,COV,SC;   // Unterkante, Oberkante, Bedeckung, Grösse
static float dens(V p,float hoch,int fein){ float h=(hoch-U)/(O-U); if(h<=0||h>=1)return 0; float cx=p.x/SC,cz=p.z/SC; float c=samp(B,N,cx*.13f+.37f,.31f,cz*.13f+.71f)*.6f+samp(B,N,cx*.047f+.1f,.77f,cz*.047f+.4f)*.4f; c=ss(COV-.16f,COV+.22f,c)*ss(900,5200,sqrtf(p.x*p.x+p.z*p.z)); if(c<.01f)return 0;
 float top=.30f+.70f*c, pr=ss(0,.07f,h)*ss(top,top*.45f,h); float b=samp(B,N,p.x/SC*.62f+h*.10f,hoch/SC*.62f,p.z/SC*.62f); float d=rm(b*pr,1-c*.92f,1,0,1); if(d<=0)return 0; d=cl(d,0,1);
 if(fein){ float e=samp(Dt,D,p.x/SC*4.6f,hoch/SC*4.6f,p.z/SC*4.6f),e2=samp(Dt,D,p.x/SC*13.f,hoch/SC*13.f,p.z/SC*13.f); e=e*.68f+e2*.32f; float q=mx(1-e,e,cl(h*5,0,1)); d=rm(d,q*.54f,1,0,1);} return d>0?d*(.35f+.65f*ss(0,.4f,h)):0; }
static float hg(float c,float g){return (1-g*g)/powf(1+g*g-2*g*c,1.5f)*.0796f;}
static void pix(int x,int y,float*o){ float az=((x+.5f)/W-.5f)*6.2831853f, el=((H-1-y)+.5f-16.f*H/1040)/(1024.f*H/1040)*1.5707963f; V d={cosf(az)*cosf(el),sinf(el),sinf(az)*cosf(el)}; float sd=d.x*S.x+d.y*S.y+d.z*S.z; const float*b=bg+3*(y*W+x); float sky[3]={b[0],b[1],b[2]},L[3]={0,0,0},T=1,dw=0,ds=0;
 if(el>.022f){ const float R=6371000; float a=R*d.y; float t0=-a+sqrtf(a*a+2*R*U+U*U),t1=-a+sqrtf(a*a+2*R*O+O*O); if(t1>t0+16000)t1=t0+16000; int n=MO?150:150; float st=(t1-t0)/n,t=t0+st*((h3(x,y,7)&1023)/1024.f);
  float ph[4],g=1; for(int i=0;i<4;i++){ph[i]=mx(hg(sd,.80f*g),hg(sd,-.22f*g),.32f)*12.566f;g*=.55f;}
  float sun[3],am[3],un[3]; if(MO){sun[0]=1.75f;sun[1]=.80f;sun[2]=.40f;am[0]=.27f;am[1]=.19f;am[2]=.36f;un[0]=.34f;un[1]=.14f;un[2]=.20f;}else{sun[0]=1.22f;sun[1]=1.16f;sun[2]=1.05f;am[0]=.40f;am[1]=.50f;am[2]=.66f;un[0]=.34f;un[1]=.38f;un[2]=.42f;}
  for(int i=0;i<n&&T>.01f;i++,t+=st){ V p={d.x*t,d.y*t,d.z*t}; float hoch=sqrtf(p.x*p.x+p.z*p.z+(p.y+R)*(p.y+R))-R; float q=dens(p,hoch,1); q*=1-ss(.945f,.985f,sd); if(q<=.002f)continue; q*=.030f; float tau=0,ls=55; V r=p; for(int k=0;k<7;k++){ r.x+=S.x*ls;r.y+=S.y*ls;r.z+=S.z*ls; tau+=dens(r,r.y+(p.x*p.x+p.z*p.z)/(2*R),k<4)*ls*.030f; ls*=1.55f; }
    float E=0,A=1,C=1; for(int k=0;k<4;k++){E+=A*ph[k]*expf(-tau*C);A*=.56f;C*=.42f;} float pow_=1-expf(-q*140); E*=mx(.55f+.45f*pow_,1,cl(sd,0,1)); float h=(hoch-U)/(O-U),dT=expf(-q*st),w=T*(1-dT); for(int c=0;c<3;c++)L[c]+=w*(sun[c]*E*.62f+mx(un[c],am[c],ss(0,.8f,h))*.62f); dw+=w;ds+=w*t;T*=dT; } }
 float dist=dw>0?ds/dw:0,f=expf(-dist/(MO?26000.f:30000.f))*ss(.022f,.075f,el); // Dunst vor fernen Wolken
 // Schleierwolken in 9 km Höhe
 float ci=0; if(el>.05f){ float tt=9000/(d.y+.03f),X=d.x*tt/26000,Z=d.z*tt/26000,wa=samp(B,N,X*.6f,.2f,Z*.6f)*.5f; float s1=samp(B,N,X*.9f+Z*.5f+wa*.4f,.55f,(Z*.9f-X*.5f)*.22f+wa*.12f),s2=samp(B,N,X*3.1f+Z*1.7f+wa,.15f,(Z*3.1f-X*1.7f)*.3f+wa*.3f); ci=ss(.42f,.86f,s1*.72f+s2*.34f)*ss(.05f,.22f,el)*(MO?.34f:.20f); }
 float cs[3]; if(MO){float k=ss(-.4f,.95f,sd);cs[0]=mx(.78f,1.25f,k);cs[1]=mx(.40f,.66f,k);cs[2]=mx(.52f,.42f,k);}else{cs[0]=1.0f;cs[1]=1.02f;cs[2]=1.04f;}
 for(int c=0;c<3;c++){ float v=mx(sky[c],cs[c],ci); float cw=L[c]+v*T; o[c]=mx(v,cw,f); } }
static void*job(void*q){ long k=(long)q; int nt=2; for(int y=k;y<H;y+=nt)for(int x=0;x<W;x++)pix(x,y,out+3*(y*W+x)); return 0; }
static void*vol(void*q){ long s=(long)q; for(int z=s;z<N;z+=2)for(int y=0;y<N;y++)for(int x=0;x<N;x++){ float X=(float)x/N,Y=(float)y/N,Z=(float)z/N,p=0,a=.5f; int f=4; for(int o=0;o<6;o++){p+=a*perl(X*f,Y*f,Z*f,f);a*=.5f;f*=2;} p=cl(p*.95f+.5f,0,1); float w=wor(X*6,Y*6,Z*6,6)*.60f+wor(X*12,Y*12,Z*12,12)*.27f+wor(X*24,Y*24,Z*24,24)*.13f; B[(z*N+y)*N+x]=cl(rm(p,w-1,1,0,1)*.62f+w*.42f-.02f,0,1);} return 0; }
int main(int c,char**v){ MO=atoi(v[1]);W=atoi(v[2]);H=atoi(v[3]); bg=malloc(W*H*12);out=malloc(W*H*12); FILE*f=fopen(v[4],"rb"); if(!f||fread(bg,12,W*H,f)!=(size_t)W*H){puts("Hintergrund");return 1;} fclose(f);
 if(MO){S=(V){-.80f,.30f,.60f};U=1500;O=4300;COV=c>6?atof(v[6]):.50f;SC=3000;}else{S=(V){-.62f,.62f,.48f};U=1250;O=3500;COV=c>6?atof(v[6]):.50f;SC=2300;} float l=sqrtf(S.x*S.x+S.y*S.y+S.z*S.z);S.x/=l;S.y/=l;S.z/=l;
 pthread_t t[2]; for(long i=0;i<2;i++)pthread_create(t+i,0,vol,(void*)i); for(int i=0;i<2;i++)pthread_join(t[i],0);
 for(int z=0;z<D;z++)for(int y=0;y<D;y++)for(int x=0;x<D;x++){float X=(float)x/D,Y=(float)y/D,Z=(float)z/D;Dt[(z*D+y)*D+x]=wor(X*3,Y*3,Z*3,3)*.58f+wor(X*6,Y*6,Z*6,6)*.28f+wor(X*12,Y*12,Z*12,12)*.14f;}
 float m=0,mi=9,ma=0;for(int i=0;i<N*N*N;i++){m+=B[i];if(B[i]<mi)mi=B[i];if(B[i]>ma)ma=B[i];} printf("Rauschen %.3f %.2f..%.2f\n",m/(N*N*N),mi,ma);
 for(long i=0;i<2;i++)pthread_create(t+i,0,job,(void*)i); for(int i=0;i<2;i++)pthread_join(t[i],0); f=fopen(v[5],"wb");fwrite(out,12,W*H,f);fclose(f);return 0;}
