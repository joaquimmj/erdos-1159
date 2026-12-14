// SA on PG(2,p): minimise obj over point sets. mode 0: sum g(y). mode 1: E=#{y!=1 mod 3} with hard max load <= M.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int p,N,mode,M; int P[30000][3]; int inc[30000][64]; // inc[pt][k]=line
static unsigned long long rs=88172645463325252ULL; static inline unsigned long long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
double rnd(){return (xr()>>11)*(1.0/9007199254740992.0);}
long g(int y){ return ((y%3)!=1) + (long)(y-1)*(y-4)/2; }
long cost(int y){ if(mode==0) return g(y); if(y>M) return 1000; return (y%3)!=1; }
int main(int argc,char**argv){ p=atoi(argv[1]); mode=atoi(argv[2]); M=atoi(argv[3]); long iters=atol(argv[4]); rs^=atol(argv[5])*2654435761ULL; double T0=atof(argv[6]);
 N=0; for(int a=0;a<p;a++)for(int b=0;b<p;b++){P[N][0]=a;P[N][1]=b;P[N][2]=1;N++;} for(int a=0;a<p;a++){P[N][0]=a;P[N][1]=1;P[N][2]=0;N++;} P[N][0]=1;P[N][1]=0;P[N][2]=0;N++;
 int *cnt=calloc(N,sizeof(int));
 for(int l=0;l<N;l++)for(int q=0;q<N;q++) if((P[l][0]*P[q][0]+P[l][1]*P[q][1]+P[l][2]*P[q][2])%p==0) inc[q][cnt[q]++]=l;
 int *x=calloc(N,sizeof(int)),*y=calloc(N,sizeof(int)); int *bx=calloc(N,sizeof(int));
 for(int q=0;q<N;q++) if(rnd()<2.0/p){x[q]=1; for(int k=0;k<=p;k++) y[inc[q][k]]++;}
 long cur=0; for(int l=0;l<N;l++) cur+=cost(y[l]); long best=cur; int bs=0;
 for(long it=0;it<iters;it++){ double T=T0*(1.0-(double)it/iters)+0.05; int q=xr()%N; int dlt=x[q]?-1:1; long dc=0;
  for(int k=0;k<=p;k++){int l=inc[q][k]; dc+=cost(y[l]+dlt)-cost(y[l]);}
  if(dc<=0 || rnd()<exp(-dc/T)){ x[q]^=1; for(int k=0;k<=p;k++) y[inc[q][k]]+=dlt; cur+=dc;
    int s=0; for(int i=0;i<N;i++) s+=x[i];
    // exclude trivial: require s>=p+2 and max load <= p-2 for mode 0 records
    if(cur<best){ int mx=0; for(int l=0;l<N;l++) if(y[l]>mx) mx=y[l]; if(mx<=p-2 && s>0){best=cur; bs=s; for(int i=0;i<N;i++) bx[i]=x[i];} } } }
 int s=0,h[64]={0}; for(int i=0;i<N;i++) s+=bx[i];
 for(int l=0;l<N;l++){int c=0; for(int q=0;q<N;q++) if(bx[q] && (P[l][0]*P[q][0]+P[l][1]*P[q][1]+P[l][2]*P[q][2])%p==0) c++; h[c]++;}
 // recompute objective
 long E=0,G=0; for(int c=0;c<64;c++){ if(c%3!=1) E+=h[c]; G+=h[c]*g(c);} 
 double f=-0.5*((double)s*(p+s)-5.0*s*(p+1)+4.0*N);
 printf("p=%d mode=%d M=%d s=%d best=%ld E=%ld sumg=%ld f=%.1f (24p+9)/8=%.2f hist:",p,mode,M,s,best,E,G,f,(24*p+9)/8.0); for(int c=0;c<=p+1;c++) if(h[c]) printf(" %d:%d",c,h[c]); printf("\n");
 if(argc>7){FILE*fo=fopen(argv[7],"w"); for(int i=0;i<N;i++) if(bx[i]) fprintf(fo,"%d %d %d\n",P[i][0],P[i][1],P[i][2]); fclose(fo);}
}
