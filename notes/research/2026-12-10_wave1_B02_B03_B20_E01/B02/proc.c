// capped random / greedy blocking process on PG(2,p), p prime.
// usage: proc p C mode(0=random,1=localgreedy,2=uncapped random) seed checkpoints(0/1)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t s1=s[0];const uint64_t s0=s[1];s[0]=s0;s1^=s1<<23;s[1]=s1^s0^(s1>>17)^(s0>>26);return s[1]+s0;}
static inline int ri(int n){return (int)(rnd()%(uint64_t)n);}
int p,N,k; int *L; // L[l*k+i] point index; self-dual: lines through point P = L[P*k+..]
int inv_(int a){int r=1,e=p-2;long b=a;while(e){if(e&1)r=(int)((long)r*b%p);b=b*b%p;e>>=1;}return r;}
void build(){
  N=p*p+p+1;k=p+1;L=malloc(sizeof(int)*N*k);
  int *iv=malloc(4*p); for(int i=1;i<p;i++) iv[i]=inv_(i);
  for(int l=0;l<N;l++){long a,b,c; if(l<p*p){a=l/p;b=l%p;c=1;} else if(l<p*p+p){a=l-p*p;b=1;c=0;} else {a=1;b=0;c=0;}
    int n=0; int *o=L+(long)l*k;
    if(b){ for(long x=0;x<p;x++){ long y=((p-(a*x+c)%p)%p)*iv[b]%p; o[n++]=x*p+y;}
           if(a) o[n++]=p*p+(int)(((p-b)%p)*iv[a]%p); else o[n++]=p*p+p; }
    else if(a){ long x=((p-c%p)%p)*iv[a]%p; for(long y=0;y<p;y++) o[n++]=x*p+y; o[n++]=p*p; }
    else { for(int x=0;x<p;x++) o[n++]=p*p+x; o[n++]=p*p+p; }
    if(n!=k){fprintf(stderr,"bad\n");exit(1);} }
  // verify self-dual indexing claim: point index P on line l iff l on line P (symmetric bilinear form). check a few
  for(int l=0;l<N;l+=97){ for(int j=0;j<k;j++){int P=L[(long)l*k+j]; int f=0; for(int jj=0;jj<k;jj++) if(L[(long)P*k+jj]==l) f=1; if(!f){fprintf(stderr,"dual fail\n");exit(1);} } }
}
int main(int argc,char**argv){
  p=atoi(argv[1]);int C=atoi(argv[2]);int mode=atoi(argv[3]);s[0]=atoll(argv[4])*2654435761ULL+12345;s[1]=0x9E3779B97F4A7C15ULL^atoll(argv[4]);
  int ck=argc>5?atoi(argv[5]):0;
  for(int i=0;i<20;i++)rnd();
  build();
  int *load=calloc(N,4),*inS=calloc(N,4),*bad=calloc(N,4),*eP=malloc(4*N),*el=malloc(4*N),*pos=malloc(4*N);
  int E=N; for(int i=0;i<N;i++){el[i]=i;pos[i]=i;eP[i]=k;}
  int *cand=malloc(4*k); long t=0; double sumK=0, maxK=0; int nck=0;
  long nextck = ck? (p/8>0?p/8:1):-1;
  while(E>0){
    if(ck && t==nextck){ nextck+= (p/8>0?p/8:1);
      // exact drift for random-capped: (1/E) sum_L avg_{adm P in L} eP
      double dr=0; int zero=0; double amin=1e9, asum=0;
      for(int i=0;i<E;i++){int l=el[i];double sm=0;int a=0;for(int j=0;j<k;j++){int P=L[l*k+j];if(!bad[P]&&!inS[P]){sm+=eP[P];a++;}}
        if(a){ if(mode==1){int bm=0;for(int j=0;j<k;j++){int P=L[l*k+j];if(!bad[P]&&!inS[P]&&eP[P]>bm)bm=eP[P];} dr+=bm;} else dr+=sm/a;} else zero++; if(a<amin)amin=a; asum+=a;}
      dr/=E; double Kef=dr*(p+1.0)/(E+p);
      int full=0,mx=0; for(int l=0;l<N;l++){if(load[l]>=C)full++; if(load[l]>mx)mx=load[l];}
      if(Kef>maxK)maxK=Kef; if(ck>1) printf("CK t/p=%.3f E=%d E/p=%.3f drift=%.4f unif=%.4f Keff=%.4f amin=%g amean/k=%.3f full=%d mx=%d\n",(double)t/p,E,(double)E/p,dr,(E+p)/(p+1.0),Kef,amin,asum/E/k,full,mx);
    }
    int l=el[ri(E)]; int n=0;
    for(int j=0;j<k;j++){int P=L[l*k+j]; if(!inS[P] && (mode==2 || !bad[P])) cand[n++]=P;}
    if(n==0){ printf("RES p=%d C=%d mode=%d ok=0 t=%ld E=%d maxK=%.3f\n",p,C,mode,t,E,maxK); return 0;}
    int P;
    if(mode==1){int best=-1,bs=-1;for(int j=0;j<n;j++){int sc=eP[cand[j]];if(sc>bs){bs=sc;best=cand[j];}} P=best;}
    else P=cand[ri(n)];
    inS[P]=1;t++;
    for(int j=0;j<k;j++){int m=L[P*k+j];
      if(load[m]==0){ // remove from empty
        int i=pos[m];int last=el[--E];el[i]=last;pos[last]=i;
        for(int jj=0;jj<k;jj++) eP[L[m*k+jj]]--; }
      load[m]++;
      if(mode!=2 && load[m]==C) for(int jj=0;jj<k;jj++) bad[L[m*k+jj]]=1;
    }
  }
  int mx=0; for(int l=0;l<N;l++) if(load[l]>mx)mx=load[l];
  printf("RES p=%d C=%d mode=%d ok=1 t=%ld t/(p ln p)=%.4f maxload=%d lnp=%.3f maxK=%.3f\n",p,C,mode,t,t/(p*log(p)),mx,log(p),maxK);
  return 0;
}
