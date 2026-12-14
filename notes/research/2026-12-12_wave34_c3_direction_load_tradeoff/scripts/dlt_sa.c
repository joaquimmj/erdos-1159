/* Simulated annealing: find f: F_p -> F_p (a permutation, so slope 0 is bijective)
   with f(x) - m x a permutation for every m in a target set D (|D| = k, 0 in D),
   and every non-vertical line meeting the graph of f in <= C points.
   Cost = sum_{m in D} sum_b C(L_m(b),2) + sum_{m not in D} sum_b max(0, L_m(b) - C).
   Usage: dlt_sa p C k mode seed iters
   mode 0: D = {0,1,...,k-1}; mode 1: D = {0} + random; mode 2: D = 0 + first k-1 elements of a
   coset ordering of the squares (structured).  Prints best cost and, on success, f and the full
   bijective-slope count and cap (re-checked from scratch). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int p, C, k;
static int f[1024], inD[1024], L[1024][1024];
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return (unsigned)(rs>>11); }
static double urand(void){ return (rnd() & 0xffffff) / (double)0x1000000; }
static int pen(int m, int l){ /* penalty of load l on a line of slope m */
  if (inD[m]) return l*(l-1)/2; return l > C ? l - C : 0; }
static int full_cost(void){
  int c = 0;
  for (int m=0;m<p;m++){ memset(L[m],0,sizeof(int)*p);
    for (int x=0;x<p;x++){ int b=((f[x]-m*x)%p+p)%p; L[m][b]++; } }
  for (int m=0;m<p;m++) for (int b=0;b<p;b++) c += pen(m,L[m][b]);
  return c;
}
/* delta of cost when swapping f[x1],f[x2] */
static int swap_delta(int x1,int x2,int apply){
  int d=0;
  for (int m=0;m<p;m++){
    int b1=((f[x1]-m*x1)%p+p)%p, b2=((f[x2]-m*x2)%p+p)%p;
    int n1=((f[x2]-m*x1)%p+p)%p, n2=((f[x1]-m*x2)%p+p)%p;
    int *Lm=L[m];
    /* remove old */
    d -= pen(m,Lm[b1]); Lm[b1]--; d += pen(m,Lm[b1]);
    d -= pen(m,Lm[b2]); Lm[b2]--; d += pen(m,Lm[b2]);
    d -= pen(m,Lm[n1]); Lm[n1]++; d += pen(m,Lm[n1]);
    d -= pen(m,Lm[n2]); Lm[n2]++; d += pen(m,Lm[n2]);
    if(!apply){ Lm[n2]--; Lm[n1]--; Lm[b2]++; Lm[b1]++; }
  }
  if(apply){ int t=f[x1]; f[x1]=f[x2]; f[x2]=t; }
  return d;
}
int main(int argc,char**argv){
  p=atoi(argv[1]); C=atoi(argv[2]); k=atoi(argv[3]); int mode=atoi(argv[4]);
  rs=0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[5])*2654435761ULL; long iters=atol(argv[6]);
  for(int i=0;i<20;i++) rnd();
  memset(inD,0,sizeof inD); inD[0]=1;
  if(mode==0){ for(int m=0;m<k;m++) inD[m]=1; }
  else if(mode==1){ int c=1; while(c<k){ int m=1+rnd()%(p-1); if(!inD[m]){inD[m]=1;c++;} } }
  else { /* squares s = g^{2i}, take m = 1 + s?  use m with (m-1)/(m+1) square (LS-type) */
    int c=1; for(int m=2;m<p && c<k;m++){ int t=((m-1)*1)%p; int u=(m+1)%p; if(!u) continue;
      /* test (t/u) square via Euler */ long long a=t, e=(p-1)/2, r=1; long long inv=1, bb=u, ee=p-2; while(ee){ if(ee&1) inv=inv*bb%p; bb=bb*bb%p; ee>>=1;}
      a=a*inv%p; bb=a; while(e){ if(e&1) r=r*bb%p; bb=bb*bb%p; e>>=1;} if(r==1){inD[m]=1;c++;} } }
  for(int x=0;x<p;x++) f[x]=x;
  for(int x=p-1;x>0;x--){ int y=rnd()%(x+1); int t=f[x]; f[x]=f[y]; f[y]=t; }
  int cost=full_cost(), best=cost;
  double T0=2.0, T1=0.05;
  for(long it=0; it<iters && cost>0; it++){
    double T = T0*pow(T1/T0,(double)it/iters);
    int x1=rnd()%p, x2=rnd()%p; if(x1==x2) continue;
    int d=swap_delta(x1,x2,0);
    if(d<=0 || urand()<exp(-d/T)){ swap_delta(x1,x2,1); cost+=d; if(cost<best) best=cost; }
  }
  /* recheck */
  int bij=0, cap=0;
  for(int m=0;m<p;m++){ int cnt[1024]={0}; int ok=1; for(int x=0;x<p;x++){ int b=((f[x]-m*x)%p+p)%p; cnt[b]++; }
    for(int b=0;b<p;b++){ if(cnt[b]!=1) ok=0; if(cnt[b]>cap) cap=cnt[b]; } bij+=ok; }
  printf("p=%d C=%d k=%d mode=%d best=%d final=%d bij=%d cap=%d", p,C,k,mode,best,cost,bij,cap);
  if(cost==0){ printf(" f="); for(int x=0;x<p;x++) printf("%d%s",f[x],x<p-1?",":""); }
  printf("\n");
  return 0;
}
