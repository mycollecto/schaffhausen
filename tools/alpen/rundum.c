// Rundblick 360 Grad von einem Aussichtsturm aus DHM25/200m (© swisstopo): ./rundum E(LV03) N(LV03) Augenhoehe ziel.rgba [Beginn in m]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int NC,NR;double X0,Y0,CS;float*H;
static float hh(double x,double y){double c=(x-X0)/CS-.5,r=NR-1-((y-Y0)/CS-.5);int i=floor(c),j=floor(r);if(i<0||j<0||i>=NC-1||j>=NR-1)return -9999;float a=H[j*NC+i],b=H[j*NC+i+1],d=H[(j+1)*NC+i],e=H[(j+1)*NC+i+1];if(a<-999||b<-999||d<-999||e<-999)return -9999;float u=c-i,v=r-j;return (a*(1-u)+b*u)*(1-v)+(d*(1-u)+e*u)*v;}
static float mixf(float a,float b,float t){t=t<0?0:t>1?1:t;return a+(b-a)*t;}
static float ha(int i,int j){unsigned n=i*374761393u+j*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float no(double x,double y){int i=floor(x),j=floor(y);float u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return (ha(i,j)*(1-u)+ha(i+1,j)*u)*(1-v)+(ha(i,j+1)*(1-u)+ha(i+1,j+1)*u)*v;}
int main(int ac,char**av){FILE*f=fopen("DHM200.asc","r");char s[64];double v;for(int k=0;k<6;k++){fscanf(f,"%63s %lf",s,&v);if(k==0)NC=v;if(k==1)NR=v;if(k==2)X0=v;if(k==3)Y0=v;if(k==4)CS=v;}H=malloc(sizeof(float)*NC*NR);for(long i=0;i<(long)NC*NR;i++)fscanf(f,"%f",&H[i]);
 double E=atof(av[1]),N=atof(av[2]),h0=atof(av[3]);int W=8192,HT=512;double lo=-14,hi=2.6;unsigned char*o=calloc(W*HT,4);
 // Hoehenwinkel -> Zeile: unter dem Horizont gestaucht, darueber 1,9-fach ueberhoeht (wie beim Alpenblick)
 #define ANG(h,r) (atan2((h)-h0-(r)*(r)/(2*6371000*1.15),(r))*57.29578)
 #define WA(a) ((a)<0?-sqrt(-(a)/14.)*8:(a)*2)
 double top=WA(hi),bot=WA(lo);
 for(int c=0;c<W;c++){double az=360.*(c+.5)/W/57.29578,dx=sin(az),dy=cos(az);double best=-90;int prow=HT;
  float cs=dx*-.88f+dy*-.33f;cs=cs<0?0:cs;float k=powf(cs,5),HZ[3]={mixf(.34,.92,k),mixf(.26,.44,k),mixf(.42,.24,k)};
  for(double r=ac>5?atof(av[5]):900;r<210000;r+=r<6000?15:r<30000?50:100){double x=E+dx*r,y=N+dy*r;float h=hh(x,y);if(h<-999)continue;
   float wald=no(x/420,y/420)*.55+no(x/150,y/150)*.45;float hx=(hh(x+200,y)-hh(x-200,y))/400,hy=(hh(x,y+200)-hh(x,y-200))/400;if(fabs(hx)>9||fabs(hy)>9)hx=hy=0;float st=sqrt(hx*hx+hy*hy);wald=wald+st*1.6+(h-600)/1400>.72;
   int see=x>706700&&h>394&&h<396.7&&st<.012;if(see){wald=0;h=395.6;}   // Unter- und Obersee
   if(wald&&h<1700)h+=(18+8*no(x/14,y/14))*(ac>5&&r<7000?r/7000*.6:1);double a=ANG(h,r);if(a<=best)continue;best=a;int row=(int)floor((top-WA(a))/(top-bot)*HT);if(row<0)row=0;if(row>=prow)continue;
   float l=sqrt(hx*hx+hy*hy+1),nx=-hx/l,ny=-hy/l,nz=1/l,sun=nx*-.80+ny*-.60+nz*.30;sun=sun<0?0:sun;float sk=.35+.65*nz;
   float fe=ha((int)floor((x*.94+y*.34)/170),(int)floor((y*.94-x*.34)/95));float C0[3]={fe<.5?.13:fe<.8?.20:.25,fe<.5?.165:fe<.8?.20:.235,fe<.5?.055:fe<.8?.085:.12};
   if(wald){float q=.7+.6*no(x/30,y/30);C0[0]=.060*q;C0[1]=.070*q;C0[2]=.030*q;sun*=.8;}
   float fels=mixf(0,1,(h-1500)/500),snow=mixf(0,1,(h-1250+(nz-.75)*900)/650);float SN[3]={.86,.84,.90},FE[3]={.20,.20,.20},LI[3]={1.75,1.05,.77},SK[3]={.36,.31,.50};unsigned char q[4];
   if(see){C0[0]=.16;C0[1]=.17;C0[2]=.24;sun=.55;sk=1.05;fels=snow=0;}float d=1-expf(-r/26000.);d*=.86;for(int j=0;j<3;j++){float t=mixf(mixf(C0[j],FE[j],fels),SN[j],snow);t=t*(sun*LI[j]+sk*SK[j]);t=mixf(t,HZ[j]*(r>40000?1.12:1),d);t=t<0?0:t>1?1:t;q[j]=(unsigned char)(powf(t,1/2.2)*255);}q[3]=255;for(int j=row;j<prow;j++)memcpy(o+4*(j*W+c),q,4);prow=row;}
 }
 f=fopen(av[4],"wb");fwrite(o,4,W*HT,f);fclose(f);
 struct{char*n;double lat,lon,h;}P[]={{"Säntis",47.2494,9.3432,2502},{"Tödi",46.8111,8.9147,3613},{"Glärnisch",47.0000,8.9986,2914},{"Titlis",46.7722,8.4376,3238},{"Finsteraarhorn",46.5373,8.1261,4274},{"Eiger",46.5776,8.0054,3967},{"Mönch",46.5585,7.9973,4107},{"Jungfrau",46.5368,7.9626,4158},{"Rigi",47.0567,8.4853,1798},{"Pilatus",46.9790,8.2524,2128},{"Feldberg",47.8740,8.0045,1493},{"Hohentwiel",47.7644,8.8186,686},{"Hohenhewen",47.8353,8.7497,846},{"Hohenstoffeln",47.7936,8.7518,844},{"Zugspitze",47.4211,10.9853,2962},{"Mont Blanc",45.8326,6.8652,4806}};
 for(int k=0;k<sizeof P/sizeof*P;k++){double p=(P[k].lat*3600-169028.66)/10000,l=(P[k].lon*3600-26782.5)/10000,e=600072.37+211455.93*l-10938.51*l*p-.36*l*p*p-44.54*l*l*l,n=200147.07+308807.95*p+3745.25*l*l+76.63*p*p-194.56*l*l*p+119.79*p*p*p;double dx=e-E,dy=n-N,r=hypot(dx,dy),a=ANG(P[k].h,r),b=-90;for(double q=1500;q<r-1500;q+=100){float h=hh(E+dx/r*q,N+dy/r*q);if(h>-999){double t=ANG(h,q);if(t>b)b=t;}}printf("%s %.0f km x %.0f z %.0f Winkel %.2f davor %.2f %s\n",P[k].n,r/1000,e+2000000-2689500,1283500-n-1000000,a,b,a>b+.02?"SICHTBAR":"verdeckt");}
}
