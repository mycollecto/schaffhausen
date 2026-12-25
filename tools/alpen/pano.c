#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int NC,NR;double X0,Y0,CS;float*H;
static float hh(double x,double y){double c=(x-X0)/CS-.5,r=NR-1-((y-Y0)/CS-.5);int i=floor(c),j=floor(r);if(i<0||j<0||i>=NC-1||j>=NR-1)return -9999;float a=H[j*NC+i],b=H[j*NC+i+1],d=H[(j+1)*NC+i],e=H[(j+1)*NC+i+1];if(a<-999||b<-999||d<-999||e<-999)return -9999;float u=c-i,v=r-j;return (a*(1-u)+b*u)*(1-v)+(d*(1-u)+e*u)*v;}
static float mixf(float a,float b,float t){t=t<0?0:t>1?1:t;return a+(b-a)*t;}
int main(int ac,char**av){FILE*f=fopen("DHM200.asc","r");char s[64];double v;for(int k=0;k<6;k++){fscanf(f,"%63s %lf",s,&v);if(k==0)NC=v;if(k==1)NR=v;if(k==2)X0=v;if(k==3)Y0=v;if(k==4)CS=v;}H=malloc(sizeof(float)*NC*NR);for(long i=0;i<(long)NC*NR;i++)fscanf(f,"%f",&H[i]);
 double E=688750,N=285031,h0=542;int W=4096,HT=384;double A0=95,A1=275,lo=-2.0,hi=2.4;unsigned char*o=calloc(W*HT,4);
 float*dist=malloc(sizeof(float)*W);
 #define ANG(h,r) (atan2((h)-h0-(r)*(r)/(2*6371000*1.15),(r))*57.29578)
 for(int c=0;c<W;c++){double az=(A0+(A1-A0)*(c+.5)/W)/57.29578,dx=sin(az),dy=cos(az);double best=-90;int prow=HT;
  for(double r=5000;r<210000;r+=r<30000?60:100){double x=E+dx*r,y=N+dy*r;float h=hh(x,y);if(h<-999){continue;}double a=ANG(h,r);if(a<=best)continue;best=a;int row=(int)floor((hi-a)/(hi-lo)*HT);if(row<0)row=0;if(row>=prow)continue;
   float hx=(hh(x+200,y)-hh(x-200,y))/400,hy=(hh(x,y+200)-hh(x,y-200))/400;float l=sqrt(hx*hx+hy*hy+1);float nx=-hx/l,ny=-hy/l,nz=1/l;/*Sonne aus WSW, tief*/float sun=nx*-.76+ny*-.57+nz*.31;sun=sun<0?0:sun;float sk=.35+.65*nz;
   float snow=mixf(0,1,(h-1250+(nz-.75)*900)/650);float R=mixf(.20,.86,snow),G=mixf(.21,.84,snow),B=mixf(.20,.90,snow);
   float lr=sun*1.75*1.0+sk*.36,lg=sun*1.75*.60+sk*.31,lb=sun*1.75*.44+sk*.50;R*=lr;G*=lg;B*=lb;
   float hz=1-exp(-r/62000.);hz*=.80;R=mixf(R,.80,hz);G=mixf(G,.55,hz);B=mixf(B,.56,hz);
   unsigned char q[4]={0};float C[3]={R,G,B};for(int k=0;k<3;k++){float t=C[k]/(1);t=t<0?0:t>1?1:t;q[k]=(unsigned char)(powf(t,1/2.2)*255);}q[3]=255;for(int j=row;j<prow;j++)memcpy(o+4*(j*W+c),q,4);prow=row;}
  /* unten auffüllen */ }
 f=fopen("pano.rgba","wb");fwrite(o,4,W*HT,f);fclose(f);
 struct{char*n;double e,n2,h;}P[]={{"Säntis",744187,234920,2502},{"Altmann",746090,233450,2435},{"Churfirsten",741000,223900,2306},{"Mürtschenstock",730900,214900,2441},{"Glärnisch",719050,206850,2914},{"Vrenelisgärtli",720150,206250,2904},{"Tödi",712610,185200,3613},{"Clariden",710400,188900,3267},{"Grosser Mythen",694050,209500,1898},{"Rigi",679500,212050,1798},{"Gross Windgällen",698400,184550,3187},{"Uri Rotstock",683700,190000,2928},{"Titlis",676500,180650,3238},{"Pilatus",661850,203550,2128},{"Finsteraarhorn",652200,154000,4274},{"Schreckhorn",651000,160000,4078},{"Eiger",643750,158600,3967},{"Mönch",642800,156700,4107},{"Jungfrau",640000,154000,4158}};
 for(int k=0;k<sizeof P/sizeof*P;k++){double dx=P[k].e-E,dy=P[k].n2-N,r=hypot(dx,dy),az=atan2(dx,dy)*57.29578;if(az<0)az+=360;double a=ANG(P[k].h,r),b=-90;for(double q=5000;q<r-1500;q+=100){float h=hh(E+dx/r*q,N+dy/r*q);if(h>-999){double t=ANG(h,q);if(t>b)b=t;}}printf("%s %.1f km Azimut %.2f Winkel %.2f davor %.2f %s\n",P[k].n,r/1000,az,a,b,a>b+.02?"SICHTBAR":"verdeckt");}
}
