// Hard-cap local search for e_K(PG(2,p)), p prime: minimise the number of uncovered (external) lines
// over point sets S with max line load <= K. Never leaves the feasible region.
// Move: pick a random uncovered line L; for a point P on L, add P and, for every line M through P with load K,
// remove one point of S on M (the one whose removal uncovers the least weight). Weighted (w_L bumped at local minima), tabu.
// usage: ./hk p K seconds seed [outfile]   (outfile: best set, one point index per line)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int p,K,N,R; static int *lp,*pl;
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd64(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd64()>>11)*(1.0/9007199254740992.0); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static long pw(long b,long e){ long r=1; b%=p; while(e){ if(e&1) r=r*b%p; b=b*b%p; e>>=1;} return r; }
static int pidx(long x,long y,long z){ x%=p;y%=p;z%=p; if(x<0)x+=p; if(y<0)y+=p; if(z<0)z+=p;
  if(z){ long i=pw(z,p-2); return (int)((x*i%p)*p+y*i%p); }
  if(y){ long i=pw(y,p-2); return (int)((long)p*p+x*i%p); }
  return p*p+p; }
static void coords(int i,long*v){ if(i<p*p){v[0]=i/p;v[1]=i%p;v[2]=1;} else if(i<p*p+p){v[0]=i-p*p;v[1]=1;v[2]=0;} else {v[0]=1;v[1]=0;v[2]=0;} }
static void build(void){
  N=p*p+p+1; R=p+1; lp=malloc(sizeof(int)*(long)N*R); pl=malloc(sizeof(int)*(long)N*R); int *f=calloc(N,sizeof(int));
  for(int L=0;L<N;L++){ long a[3],u[3],v[3]; coords(L,a);
    if(a[2]){ long i=pw(a[2],p-2); u[0]=1;u[1]=0;u[2]=(p-a[0])%p*i%p; v[0]=0;v[1]=1;v[2]=(p-a[1])%p*i%p; }
    else if(a[1]){ long i=pw(a[1],p-2); u[0]=1;u[2]=0;u[1]=(p-a[0])%p*i%p; v[0]=0;v[1]=0;v[2]=1; }
    else { u[0]=0;u[1]=1;u[2]=0; v[0]=0;v[1]=0;v[2]=1; }
    int c=0; lp[(long)L*R+c++]=pidx(v[0],v[1],v[2]);
    for(long t=0;t<p;t++) lp[(long)L*R+c++]=pidx(u[0]+t*v[0],u[1]+t*v[1],u[2]+t*v[2]); }
  for(int L=0;L<N;L++) for(int k=0;k<R;k++){ int P=lp[(long)L*R+k]; pl[(long)P*R+f[P]++]=L; }
  for(int P=0;P<N;P++) if(f[P]!=R){ fprintf(stderr,"bad build\n"); exit(2);} free(f); }
static double NOISE=0.5; static int *cnt,*w,*tabu,*upos,*ulist,nu,*fb; static char *inS; static long *g,*loss;
// g[P] (P not in S): weight of uncovered lines through P. loss[Q] (Q in S): weight of lines with load 1 through Q.
// fb[P] (P not in S): number of lines through P with load K.
static void uadd(int L){ upos[L]=nu; ulist[nu++]=L; }
static void udel(int L){ int i=upos[L]; int M=ulist[--nu]; ulist[i]=M; upos[M]=i; upos[L]=-1; }
static int sole(int L){ int *q=lp+(long)L*R; for(int r=0;r<R;r++) if(inS[q[r]]) return q[r]; return -1; }
static void setpt(int P,int add){ // add or remove P, keeping g/loss/fb consistent
  // first take P's own bookkeeping out
  inS[P]=add;
  for(int k=0;k<R;k++){ int M=pl[(long)P*R+k]; int c=cnt[M], c2=c+(add?1:-1); int *q=lp+(long)M*R; long wm=w[M];
    if(c==0&&c2==1){ for(int r=0;r<R;r++){int Q=q[r]; if(Q!=P) g[Q]-=wm;} udel(M); loss[P]+=0; }
    if(c==1&&c2==0){ for(int r=0;r<R;r++){int Q=q[r]; if(Q!=P) g[Q]+=wm;} uadd(M); }
    if(c==1&&c2==2){ int Q=-1; for(int r=0;r<R;r++){ int X=q[r]; if(X!=P&&inS[X]){Q=X;break;} } loss[Q]-=wm; }
    if(c==2&&c2==1){ int Q=-1; for(int r=0;r<R;r++){ int X=q[r]; if(X!=P&&inS[X]){Q=X;break;} } loss[Q]+=wm; }
    if(c==K-1&&c2==K){ for(int r=0;r<R;r++){int Q=q[r]; if(Q!=P&&!inS[Q]) fb[Q]++;} }
    if(c==K&&c2==K-1){ for(int r=0;r<R;r++){int Q=q[r]; if(Q!=P&&!inS[Q]) fb[Q]--;} }
    cnt[M]=c2; }
  // recompute P's own g/loss/fb
  long s=0; int f=0; for(int k=0;k<R;k++){ int M=pl[(long)P*R+k]; if(add){ if(cnt[M]==1) s+=w[M]; } else { if(cnt[M]==0) s+=w[M]; if(cnt[M]==K) f++; } }
  if(add){ loss[P]=s; g[P]=0; fb[P]=0; } else { g[P]=s; loss[P]=0; fb[P]=f; }
}
static void bump(int L){ w[L]++; int *q=lp+(long)L*R; for(int r=0;r<R;r++) g[q[r]]++; }
// exact-ish evaluation of compound move at P: returns delta of weighted uncovered, fills rem[] with points to remove
static long evalmove(int P,int *rem,int *nr,long it){
  long del=-g[P]; *nr=0;
  for(int k=0;k<R;k++){ int M=pl[(long)P*R+k]; if(cnt[M]!=K) continue;
    int *q=lp+(long)M*R; long bl=1L<<60; int bq=-1;
    for(int r=0;r<R;r++){ int Q=q[r]; if(!inS[Q]) continue; long l=loss[Q]+(tabu[Q]>it?1000000:0); if(l<bl){bl=l;bq=Q;} }
    rem[(*nr)++]=bq; del+=loss[bq]; }
  return del; }
int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: hk p K seconds seed [out]\n"); return 1; }
  p=atoi(argv[1]); K=atoi(argv[2]); double T=atof(argv[3]); rs^=atoll(argv[4])*2654435761ULL+1; const char*out=argc>5?argv[5]:0; if(argc>6) NOISE=atof(argv[6]);
  build();
  cnt=calloc(N,sizeof(int)); w=malloc(sizeof(int)*N); tabu=calloc(N,sizeof(int)); upos=malloc(sizeof(int)*N); ulist=malloc(sizeof(int)*N); fb=calloc(N,sizeof(int));
  inS=calloc(N,1); g=calloc(N,sizeof(long)); loss=calloc(N,sizeof(long)); char *bestS=malloc(N);
  nu=0; for(int i=0;i<N;i++){ w[i]=1; uadd(i); }
  for(int P=0;P<N;P++) g[P]=R;
  // random greedy start: random order, add if feasible
  int *perm=malloc(sizeof(int)*N); for(int i=0;i<N;i++) perm[i]=i; for(int i=N-1;i>0;i--){ int j=rnd64()%(i+1); int t=perm[i];perm[i]=perm[j];perm[j]=t; }
  for(int i=0;i<N;i++){ int P=perm[i]; if(fb[P]==0&&g[P]>0) setpt(P,1); }
  int startu=nu, best=nu; memcpy(bestS,inS,N);
  double t0=now(), tbest=0; long it=0, wsum=N; int *rem=malloc(sizeof(int)*R), *brem=malloc(sizeof(int)*R); int *cand=malloc(sizeof(int)*R);
  double cps[]={1,3,10,30,100,300,1000,3000}; int ncp=0;
  while(nu>0){
    if((it&63)==0){ double t=now()-t0; while(ncp<8&&t>=cps[ncp]){ printf("cp t=%.0f best=%d cur=%d wsum=%ld\n",cps[ncp],best,nu,wsum); ncp++; } if(t>T) break; }
    it++;
    int L=ulist[rnd64()%nu]; int *q=lp+(long)L*R;
    // proxy: -g + fb*avg ; keep 4 best by proxy among non-tabu
    int nc=0; long pr[4]; int pc[4];
    for(int r=0;r<R;r++){ int P=q[r]; if(tabu[P]>it) continue; long v=-g[P]+(long)fb[P]*2;
      if(nc<4){ pc[nc]=P; pr[nc]=v; nc++; } else { int wi=0; for(int j=1;j<4;j++) if(pr[j]>pr[wi]) wi=j; if(v<pr[wi]||(v==pr[wi]&&(rnd64()&1))){pr[wi]=v;pc[wi]=P;} } }
    if(nc==0) continue;
    long bd=1L<<60; int bp=-1,bnr=0;
    for(int j=0;j<nc;j++){ int nr; long dl=evalmove(pc[j],rem,&nr,it); if(dl<bd||(dl==bd&&(rnd64()&1))){bd=dl;bp=pc[j];bnr=nr;memcpy(brem,rem,sizeof(int)*nr);} }
    if(bd>=0){ bump(L); wsum++; if(bd>0 || urand()>=NOISE) continue; }
    for(int j=0;j<bnr;j++){ int Q=brem[j]; if(inS[Q]){ setpt(Q,0); tabu[Q]=it+10; } }
    // after removals all lines through bp should have load < K
    setpt(bp,1); tabu[bp]=it+10;
    // free adds: greedily add any point on recently uncovered lines? (cheap: skip)
    if(nu<best){ best=nu; memcpy(bestS,inS,N); tbest=now()-t0; }
    if(wsum>4L*N){ for(int i=0;i<N;i++) w[i]=(w[i]+1)/2; wsum=0; for(int i=0;i<N;i++) wsum+=w[i];
      for(int P=0;P<N;P++){ long s=0; for(int k=0;k<R;k++){int M=pl[(long)P*R+k]; if(inS[P]){ if(cnt[M]==1)s+=w[M]; } else if(cnt[M]==0) s+=w[M]; } if(inS[P]) loss[P]=s; else g[P]=s; } }
  }
  double tt=now()-t0;
  // verify bestS from scratch
  int *c=calloc(N,sizeof(int)); int sz=0; for(int P=0;P<N;P++) if(bestS[P]){ sz++; for(int k=0;k<R;k++) c[pl[(long)P*R+k]]++; }
  int un=0,mx=0; for(int M=0;M<N;M++){ if(c[M]==0) un++; if(c[M]>mx) mx=c[M]; }
  if(un!=best||mx>K){ fprintf(stderr,"VERIFY FAIL un=%d best=%d mx=%d\n",un,best,mx); return 3; }
  // concurrency of uncovered lines: max number through one point; and #points on >=2 uncovered lines
  int mc=0; for(int P=0;P<N;P++){ int s=0; for(int k=0;k<R;k++) if(c[pl[(long)P*R+k]]==0) s++; if(s>mc) mc=s; }
  printf("RESULT p=%d K=%d T=%.1f it=%ld start=%d best=%d size=%d maxload=%d maxconc=%d tbest=%.1f N=%d ratio_p=%.3f ratio_N=%.5f\n",
    p,K,tt,it,startu,best,sz,mx,mc,tbest,N,best/(double)p,best/(double)N);
  if(out){ FILE*f=fopen(out,"w"); for(int i=0;i<N;i++) if(bestS[i]) fprintf(f,"%d\n",i); fclose(f); }
  return 0;
}
