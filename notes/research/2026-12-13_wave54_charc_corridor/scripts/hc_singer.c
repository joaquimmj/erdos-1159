/* hc_singer.c -- hard-cap weighted tabu search for (1..K)-sets in PG(2,q), lines implicit from a Singer
   difference set D (point P on line L iff P - L in D mod N).  Move as in the wave-38 tl.c / wave-28 hk.c:
   pick a random uncovered line L, a candidate point P on L, add P and for every line through P at load K
   remove the point of S on it whose removal uncovers least weight; breakout weights on stuck lines.
   Forced-tangent option: kf > 0 freezes point 0 in S and freezes kf random lines through 0 as tangents
   (their other points are not allowed).
   usage: hc_singer Dfile K seconds seed kf [outfile|-] [fixfile]
   fixfile (from cubic_prep.py): points frozen in S and points frozen out of S
   RESULT line: best number of uncovered lines (0 = a (1..K)-set was found) and, if found, tangent statistics. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int q,K,N,R,*D; static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd64(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd64()>>11)*(1.0/9007199254740992.0); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static inline int LP(int L,int r){ int x=L+D[r]; return x>=N? x-N: x; }   /* r-th point of line L */
static inline int PL(int P,int k){ int x=P-D[k]; return x<0? x+N: x; }   /* k-th line through P */
static double NOISE=0.3; static int *cnt,*w,*tabu,*upos,*ulist,nu,*fb; static char *inS,*allow,*cov,*fixd; static long *g,*loss;
static void uadd(int L){ if(!cov[L]) return; upos[L]=nu; ulist[nu++]=L; }
static void udel(int L){ if(!cov[L]) return; int i=upos[L]; int Mx=ulist[--nu]; ulist[i]=Mx; upos[Mx]=i; upos[L]=-1; }
static void setpt(int P,int add){
  inS[P]=add;
  for(int k=0;k<R;k++){ int Mm=PL(P,k); int c=cnt[Mm], c2=c+(add?1:-1); long wm=w[Mm];
    if(c==0&&c2==1){ for(int r=0;r<R;r++){int Q=LP(Mm,r); if(Q!=P) g[Q]-=wm;} udel(Mm); }
    if(c==1&&c2==0){ for(int r=0;r<R;r++){int Q=LP(Mm,r); if(Q!=P) g[Q]+=wm;} uadd(Mm); }
    if(c==1&&c2==2){ for(int r=0;r<R;r++){ int X=LP(Mm,r); if(X!=P&&inS[X]){ loss[X]-=wm; break;} } }
    if(c==2&&c2==1){ for(int r=0;r<R;r++){ int X=LP(Mm,r); if(X!=P&&inS[X]){ loss[X]+=wm; break;} } }
    if(c==K-1&&c2==K){ for(int r=0;r<R;r++){int Q=LP(Mm,r); if(Q!=P&&!inS[Q]) fb[Q]++;} }
    if(c==K&&c2==K-1){ for(int r=0;r<R;r++){int Q=LP(Mm,r); if(Q!=P&&!inS[Q]) fb[Q]--;} }
    cnt[Mm]=c2; }
  long s=0; int f=0; for(int k=0;k<R;k++){ int Mm=PL(P,k); if(add){ if(cnt[Mm]==1) s+=w[Mm]; } else { if(cnt[Mm]==0) s+=w[Mm]; if(cnt[Mm]>=K) f++; } }
  if(add){ loss[P]=s; g[P]=0; fb[P]=0; } else { g[P]=s; loss[P]=0; fb[P]=f; }
}
static void recompute(void){
  nu=0; for(int L=0;L<N;L++){ upos[L]=-1; if(cnt[L]==0) uadd(L); }
  for(int P=0;P<N;P++){ long s=0; int f=0; for(int k=0;k<R;k++){ int Mm=PL(P,k);
      if(inS[P]){ if(cnt[Mm]==1) s+=w[Mm]; } else { if(cnt[Mm]==0) s+=w[Mm]; if(cnt[Mm]>=K) f++; } }
    if(inS[P]){ loss[P]=s; g[P]=0; fb[P]=0; } else { g[P]=s; loss[P]=0; fb[P]=f; } } }
static void bump(int L){ w[L]++; for(int r=0;r<R;r++) g[LP(L,r)]++; }
static long evalmove(int P,int *rem,int *nr,long it){
  long del=-g[P]; *nr=0;
  for(int k=0;k<R;k++){ int Mm=PL(P,k); if(cnt[Mm]!=K) continue;
    long bl=1L<<60; int bq=-1;
    for(int r=0;r<R;r++){ int Q=LP(Mm,r); if(!inS[Q]||fixd[Q]) continue; long l=loss[Q]+(tabu[Q]>it?1000000:0); if(l<bl){bl=l;bq=Q;} }
    if(bq<0) return 1L<<50;
    rem[(*nr)++]=bq; del+=loss[bq]; }
  return del; }
int main(int argc,char**argv){
  if(argc<6){ fprintf(stderr,"usage: hc_singer Dfile K seconds seed kf [out]\n"); return 1; }
  FILE*fi=fopen(argv[1],"r"); K=atoi(argv[2]); double T=atof(argv[3]); long seed=atol(argv[4]); int kf=atoi(argv[5]); const char*out=(argc>6&&strcmp(argv[6],"-"))?argv[6]:0; const char*fixf=argc>7?argv[7]:0;
  rs^=seed*2654435761ULL+1; for(int i=0;i<20;i++) rnd64();
  if(fscanf(fi,"%d %d %d",&q,&N,&R)!=3) return 1; D=malloc(sizeof(int)*R); for(int j=0;j<R;j++) if(fscanf(fi,"%d",&D[j])!=1) return 1; fclose(fi);
  cnt=calloc(N,sizeof(int)); w=malloc(sizeof(int)*N); tabu=calloc(N,sizeof(int)); upos=malloc(sizeof(int)*N); ulist=malloc(sizeof(int)*N); fb=calloc(N,sizeof(int));
  inS=calloc(N,1); allow=malloc(N); cov=calloc(N,1); fixd=calloc(N,1); g=calloc(N,sizeof(long)); loss=calloc(N,sizeof(long)); char *bestS=malloc(N);
  for(int i=0;i<N;i++){ w[i]=1; allow[i]=1; }
  int *perm=malloc(sizeof(int)*(N>R?N:R));
  if(kf>0){ for(int j=0;j<R;j++) perm[j]=j; for(int j=R-1;j>0;j--){int r=rnd64()%(j+1),t=perm[j];perm[j]=perm[r];perm[r]=t;}
    for(int a=0;a<kf;a++){ int L=PL(0,perm[a]); for(int r=0;r<R;r++){ int P=LP(L,r); if(P!=0) allow[P]=0; } }
    fixd[0]=1; inS[0]=1; for(int k=0;k<R;k++) cnt[PL(0,k)]++; }
  int nfix=0, *fixlist=0;
  if(fixf){ FILE*ff=fopen(fixf,"r"); int nf2; if(fscanf(ff,"%d %d",&nfix,&nf2)!=2) return 1; fixlist=malloc(sizeof(int)*nfix);
    for(int i=0;i<nfix;i++){ if(fscanf(ff,"%d",&fixlist[i])!=1) return 1; int P=fixlist[i]; if(!inS[P]){ fixd[P]=1; inS[P]=1; for(int k=0;k<R;k++) cnt[PL(P,k)]++; } }
    for(int i=0;i<nf2;i++){ int P; if(fscanf(ff,"%d",&P)!=1) return 1; allow[P]=0; } fclose(ff); }
  for(int L=0;L<N;L++){ for(int r=0;r<R;r++) if(allow[LP(L,r)]||inS[LP(L,r)]){cov[L]=1;break;} }
  recompute();
  for(int i=0;i<N;i++) perm[i]=i; for(int i=N-1;i>0;i--){ int j=rnd64()%(i+1); int t=perm[i];perm[i]=perm[j];perm[j]=t; }
  for(int i=0;i<N;i++){ int P=perm[i]; if(allow[P]&&!inS[P]&&fb[P]==0&&g[P]>0) setpt(P,1); }
  int startu=nu, best=nu; memcpy(bestS,inS,N);
  double t0=now(), tbest=0; long it=0, wsum=N; int *rem=malloc(sizeof(int)*R), *brem=malloc(sizeof(int)*R);
  while(nu>0){
    if((it&63)==0){ if(now()-t0>T) break; }
    it++;
    int L=ulist[rnd64()%nu];
    int nc=0; long pr[4]; int pc[4];
    for(int r=0;r<R;r++){ int P=LP(L,r); if(!allow[P]||tabu[P]>it) continue; long v=-g[P]+(long)fb[P]*2;
      if(nc<4){ pc[nc]=P; pr[nc]=v; nc++; } else { int wi=0; for(int j=1;j<4;j++) if(pr[j]>pr[wi]) wi=j; if(v<pr[wi]||(v==pr[wi]&&(rnd64()&1))){pr[wi]=v;pc[wi]=P;} } }
    if(nc==0) continue;
    long bd=1L<<60; int bp=-1,bnr=0;
    for(int j=0;j<nc;j++){ int nr; long dl=evalmove(pc[j],rem,&nr,it); if(dl<bd||(dl==bd&&(rnd64()&1))){bd=dl;bp=pc[j];bnr=nr;memcpy(brem,rem,sizeof(int)*nr);} }
    if(bd>=(1L<<49)) { bump(L); wsum++; continue; }
    if(bd>=0){ bump(L); wsum++; if(bd>0 || urand()>=NOISE) continue; }
    for(int j=0;j<bnr;j++){ int Q=brem[j]; if(inS[Q]){ setpt(Q,0); tabu[Q]=it+10; } }
    setpt(bp,1); tabu[bp]=it+10;
    if(nu<best){ best=nu; memcpy(bestS,inS,N); tbest=now()-t0; }
    if(wsum>4L*N){ for(int i=0;i<N;i++) w[i]=(w[i]+1)/2; wsum=0; for(int i=0;i<N;i++) wsum+=w[i]; recompute(); }
  }
  double tt=now()-t0;
  int *c=calloc(N,sizeof(int)); int sz=0; for(int P=0;P<N;P++) if(bestS[P]){ sz++; if(!allow[P]&&!fixd[P]){fprintf(stderr,"not allowed\n");return 3;} for(int k=0;k<R;k++) c[PL(P,k)]++; }
  int un=0,mx=0; for(int Mm=0;Mm<N;Mm++){ if(c[Mm]==0) un++; if(c[Mm]>mx) mx=c[Mm]; }
  if(un!=best||mx>K){ fprintf(stderr,"VERIFY FAIL un=%d best=%d mx=%d\n",un,best,mx); return 3; }
  int k0=-1,kmax=0,nbig=0; long ks=0; long tau=0;
  if(un==0){ for(int Mm=0;Mm<N;Mm++) if(c[Mm]==1) tau++;
    for(int P=0;P<N;P++) if(bestS[P]){ int k=0; for(int j=0;j<R;j++) if(c[PL(P,j)]==1) k++; ks+=k; if(k>kmax) kmax=k; if(10*k>=q) nbig++; if(P==0) k0=k; } }
  printf("RESULT q=%d K=%d kf=%d seed=%ld T=%.0f it=%ld start=%d best_uncovered=%d size=%d maxload=%d tbest=%.1f",q,K,kf,seed,tt,it,startu,un,sz,mx,tbest);
  if(un==0) printf(" FOUND tangents=%ld k0=%d kmax=%d kmax/q=%.3f n(k>=q/10)=%d kmean=%.2f",tau,k0,kmax,kmax/(double)q,nbig,ks/(double)sz);
  if(un==0&&nfix){ int ess=0; for(int i=0;i<nfix;i++){ int P=fixlist[i],k=0; for(int j=0;j<R;j++) if(c[PL(P,j)]==1) k++; if(k>0) ess++; } printf(" fixed_essential=%d/%d (%.3fq)",ess,nfix,ess/(double)q); }
  printf("\n");
  if(out&&un==0){ FILE*f=fopen(out,"w"); fprintf(f,"# q=%d N=%d K=%d kf=%d seed=%ld\n",q,N,K,kf,seed); for(int i=0;i<N;i++) if(bestS[i]) fprintf(f,"%d\n",i); fclose(f); }
  return 0;
}
