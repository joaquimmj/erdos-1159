// tl.c -- hard-cap minimum of missed (load-0) lines in PG(2,q), q = p or q in {4,8,9,16,25,27,32,49,81,...} (p^r, table field)
// over point sets S with every line load <= K, for three set classes:
//   mode R  : unconstrained; start = random greedy capped fill
//   mode C  : S restricted to a union Gamma of k graphs y = f_i(x) (f_i random of given degree, or monomial c*x^d);
//             start = Gamma greedily thinned to loads <= K (+ greedy add-back), then local search inside Gamma
//   mode CF : unconstrained local search started from the thinned Gamma
// Local search = hard-cap weighted tabu search (same move as wave-28 hk.c, written independently here):
//   pick a random uncovered (coverable) line L, a candidate point P on L (allowed points only), add P and,
//   for every line through P at load K, remove the point of S on it whose removal uncovers least weight.
// usage: tl q K seconds seed mode [curvespec] [outfile]
//   curvespec: comma list of degrees, e.g. 3,3,3,3 (random general graphs) or m3,m3 (random monomials c x^3)
// prints START (after greedy/thinning) and RESULT (best of the search, re-verified from scratch).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int q,K,N,R,pch,rdeg; static int *lp,*pl; static int *ADD,*MUL,*NEG,*INV;
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd64(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd64()>>11)*(1.0/9007199254740992.0); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
#define A(x,y) ADD[(long)(x)*q+(y)]
#define M(x,y) MUL[(long)(x)*q+(y)]
// field: elements 0..q-1 = base-p digit vectors of polynomials mod an irreducible of degree r
static int irr[8]; // monic irreducible coefficients c0..c_{r-1}: x^r = -(c0 + c1 x + ...)
static void field(int qq){
  q=qq; int pp=0; for(int d=2;d<=q;d++) if(q%d==0){pp=d;break;} pch=pp; int r=0,t=1; while(t<q){t*=pp;r++;} rdeg=r;
  if(t!=q){ fprintf(stderr,"q not a prime power\n"); exit(1); }
  if(r>1){ // find an irreducible monic of degree r by brute force (no roots suffices for r<=3; general: test via exhaustive factor check)
    int found=0; int nc=1; for(int i=0;i<r;i++) nc*=pp;
    for(int code=0;code<nc&&!found;code++){ int c[8]; int x=code; for(int i=0;i<r;i++){c[i]=x%pp;x/=pp;}
      // irreducible iff no monic factor of degree 1..r/2: brute force division
      int ok=1;
      for(int dg=1;dg<=r/2&&ok;dg++){ int nf=1; for(int i=0;i<dg;i++) nf*=pp;
        for(int fc=0;fc<nf&&ok;fc++){ int f[8]; int y=fc; for(int i=0;i<dg;i++){f[i]=y%pp;y/=pp;} f[dg]=1;
          int g[9]; for(int i=0;i<r;i++) g[i]=c[i]; g[r]=1;
          for(int i=r;i>=dg;i--){ int co=g[i]; if(!co) continue; for(int j=0;j<=dg;j++) g[i-dg+j]=((g[i-dg+j]-co*f[j])%pp+pp)%pp; }
          int z=1; for(int i=0;i<dg;i++) if(g[i]) z=0; if(z) ok=0; } }
      if(ok){ for(int i=0;i<r;i++) irr[i]=c[i]; found=1; } }
  }
  ADD=malloc(sizeof(int)*(long)q*q); MUL=malloc(sizeof(int)*(long)q*q); NEG=malloc(sizeof(int)*q); INV=malloc(sizeof(int)*q);
  for(int a=0;a<q;a++) for(int b=0;b<q;b++){
    if(r==1){ ADD[(long)a*q+b]=(a+b)%q; MUL[(long)a*q+b]=(int)((long)a*b%q); continue; }
    int da[8],db[8],x=a,y=b; for(int i=0;i<r;i++){da[i]=x%pp;x/=pp;db[i]=y%pp;y/=pp;}
    int s=0,pw=1; for(int i=0;i<r;i++){ s+=((da[i]+db[i])%pp)*pw; pw*=pp; } ADD[(long)a*q+b]=s;
    int pr[16]={0}; for(int i=0;i<r;i++) for(int j=0;j<r;j++) pr[i+j]=(pr[i+j]+da[i]*db[j])%pp;
    for(int i=2*r-2;i>=r;i--){ int co=pr[i]; if(!co) continue; pr[i]=0; for(int j=0;j<r;j++) pr[i-r+j]=((pr[i-r+j]-co*irr[j])%pp+pp)%pp; }
    s=0; pw=1; for(int i=0;i<r;i++){ s+=pr[i]*pw; pw*=pp; } MUL[(long)a*q+b]=s; }
  for(int a=0;a<q;a++){ NEG[a]=-1; INV[a]=-1; for(int b=0;b<q;b++){ if(A(a,b)==0) NEG[a]=b; if(M(a,b)==1) INV[a]=b; } }
  for(int a=1;a<q;a++) if(INV[a]<0){ fprintf(stderr,"field build failed\n"); exit(1); }
}
static int pidx(int x,int y,int z){
  if(z){ int i=INV[z]; return M(x,i)*q+M(y,i); }
  if(y){ int i=INV[y]; return q*q+M(x,i); }
  return q*q+q; }
static void coords(int i,int*v){ if(i<q*q){v[0]=i/q;v[1]=i%q;v[2]=1;} else if(i<q*q+q){v[0]=i-q*q;v[1]=1;v[2]=0;} else {v[0]=1;v[1]=0;v[2]=0;} }
static void build(void){
  N=q*q+q+1; R=q+1; lp=malloc(sizeof(int)*(long)N*R); pl=malloc(sizeof(int)*(long)N*R); int *f=calloc(N,sizeof(int));
  for(int L=0;L<N;L++){ int a[3],u[3],v[3]; coords(L,a);
    if(a[2]){ int i=INV[a[2]]; u[0]=1;u[1]=0;u[2]=M(NEG[a[0]],i); v[0]=0;v[1]=1;v[2]=M(NEG[a[1]],i); }
    else if(a[1]){ int i=INV[a[1]]; u[0]=1;u[2]=0;u[1]=M(NEG[a[0]],i); v[0]=0;v[1]=0;v[2]=1; }
    else { u[0]=0;u[1]=1;u[2]=0; v[0]=0;v[1]=0;v[2]=1; }
    int c=0; lp[(long)L*R+c++]=pidx(v[0],v[1],v[2]);
    for(int t=0;t<q;t++) lp[(long)L*R+c++]=pidx(A(u[0],M(t,v[0])),A(u[1],M(t,v[1])),A(u[2],M(t,v[2]))); }
  for(int L=0;L<N;L++) for(int k=0;k<R;k++){ int P=lp[(long)L*R+k]; pl[(long)P*R+f[P]++]=L; }
  for(int P=0;P<N;P++) if(f[P]!=R){ fprintf(stderr,"bad build\n"); exit(2);} free(f); }
static double NOISE=0.3; static int *cnt,*w,*tabu,*upos,*ulist,nu,*fb,dead; static char *inS,*allow,*cov; static long *g,*loss;
static void uadd(int L){ if(!cov[L]) return; upos[L]=nu; ulist[nu++]=L; }
static void udel(int L){ if(!cov[L]) return; int i=upos[L]; int Mx=ulist[--nu]; ulist[i]=Mx; upos[Mx]=i; upos[L]=-1; }
static void setpt(int P,int add){
  inS[P]=add;
  for(int k=0;k<R;k++){ int Mm=pl[(long)P*R+k]; int c=cnt[Mm], c2=c+(add?1:-1); int *qq=lp+(long)Mm*R; long wm=w[Mm];
    if(c==0&&c2==1){ for(int r=0;r<R;r++){int Q=qq[r]; if(Q!=P) g[Q]-=wm;} udel(Mm); }
    if(c==1&&c2==0){ for(int r=0;r<R;r++){int Q=qq[r]; if(Q!=P) g[Q]+=wm;} uadd(Mm); }
    if(c==1&&c2==2){ for(int r=0;r<R;r++){ int X=qq[r]; if(X!=P&&inS[X]){ loss[X]-=wm; break;} } }
    if(c==2&&c2==1){ for(int r=0;r<R;r++){ int X=qq[r]; if(X!=P&&inS[X]){ loss[X]+=wm; break;} } }
    if(c==K-1&&c2==K){ for(int r=0;r<R;r++){int Q=qq[r]; if(Q!=P&&!inS[Q]) fb[Q]++;} }
    if(c==K&&c2==K-1){ for(int r=0;r<R;r++){int Q=qq[r]; if(Q!=P&&!inS[Q]) fb[Q]--;} }
    cnt[Mm]=c2; }
  long s=0; int f=0; for(int k=0;k<R;k++){ int Mm=pl[(long)P*R+k]; if(add){ if(cnt[Mm]==1) s+=w[Mm]; } else { if(cnt[Mm]==0) s+=w[Mm]; if(cnt[Mm]>=K) f++; } }
  if(add){ loss[P]=s; g[P]=0; fb[P]=0; } else { g[P]=s; loss[P]=0; fb[P]=f; }
}
static void recompute(void){ // derived arrays from cnt/inS
  nu=0; for(int L=0;L<N;L++) if(cnt[L]==0) uadd(L);
  for(int P=0;P<N;P++){ long s=0; int f=0; for(int k=0;k<R;k++){ int Mm=pl[(long)P*R+k];
      if(inS[P]){ if(cnt[Mm]==1) s+=w[Mm]; } else { if(cnt[Mm]==0) s+=w[Mm]; if(cnt[Mm]>=K) f++; } }
    if(inS[P]){ loss[P]=s; g[P]=0; fb[P]=0; } else { g[P]=s; loss[P]=0; fb[P]=f; } } }
static void bump(int L){ w[L]++; int *qq=lp+(long)L*R; for(int r=0;r<R;r++) g[qq[r]]++; }
static long evalmove(int P,int *rem,int *nr,long it){
  long del=-g[P]; *nr=0;
  for(int k=0;k<R;k++){ int Mm=pl[(long)P*R+k]; if(cnt[Mm]!=K) continue;
    int *qq=lp+(long)Mm*R; long bl=1L<<60; int bq=-1;
    for(int r=0;r<R;r++){ int Q=qq[r]; if(!inS[Q]) continue; long l=loss[Q]+(tabu[Q]>it?1000000:0); if(l<bl){bl=l;bq=Q;} }
    rem[(*nr)++]=bq; del+=loss[bq]; }
  return del; }
static int evalpoly(int *c,int d,int x){ int y=0; for(int i=d;i>=0;i--) y=A(M(y,x),c[i]); return y; }
int main(int argc,char**argv){
  if(argc<6){ fprintf(stderr,"usage: tl q K seconds seed mode(R|C|CF) [curvespec] [out]\n"); return 1; }
  int qq=atoi(argv[1]); K=atoi(argv[2]); double T=atof(argv[3]); long seed=atol(argv[4]); rs^=seed*2654435761ULL+1; for(int i=0;i<20;i++) rnd64();
  const char*mode=argv[5]; const char*spec=argc>6?argv[6]:"-"; const char*out=argc>7?argv[7]:0;
  field(qq); double tb=now(); build(); double tbuild=now()-tb;
  cnt=calloc(N,sizeof(int)); w=malloc(sizeof(int)*N); tabu=calloc(N,sizeof(int)); upos=malloc(sizeof(int)*N); ulist=malloc(sizeof(int)*N); fb=calloc(N,sizeof(int));
  inS=calloc(N,1); allow=calloc(N,1); cov=calloc(N,1); g=calloc(N,sizeof(long)); loss=calloc(N,sizeof(long)); char *bestS=malloc(N);
  for(int i=0;i<N;i++) w[i]=1;
  int useC = strcmp(mode,"R")!=0; int restrict_ = strcmp(mode,"C")==0; int kc=0, gam=0;
  if(useC){ // union of graphs
    char buf[512]; strncpy(buf,spec,511); buf[511]=0; char *tok=strtok(buf,",");
    while(tok){ int mono=(tok[0]=='m'); int d=atoi(tok+mono); int c[32]={0};
      if(mono){ c[d]=1+rnd64()%(q-1); } else { for(int i=0;i<=d;i++) c[i]=rnd64()%q; if(c[d]==0) c[d]=1+rnd64()%(q-1); }
      printf("curve %d: deg %d %s coeffs", kc, d, mono?"mono":"gen"); for(int i=0;i<=d;i++) printf(" %d",c[i]); printf("\n");
      for(int x=0;x<q;x++){ int P=x*q+evalpoly(c,d,x); if(!inS[P]){ inS[P]=1; gam++; } }
      kc++; tok=strtok(NULL,","); }
    for(int P=0;P<N;P++) if(inS[P]) { allow[P]=1; for(int k=0;k<R;k++) cnt[pl[(long)P*R+k]]++; }
    int mx=0; long h[64]={0}; for(int L=0;L<N;L++){ if(cnt[L]>mx) mx=cnt[L]; h[cnt[L]<63?cnt[L]:63]++; }
    printf("GAMMA k=%d |Gamma|=%d maxload=%d missGamma=%ld (frac %.5f) hist:",kc,gam,mx,h[0],h[0]/(double)N);
    { double t=1; for(int i=0;i<kc;i++) t/=3; printf(" [3^-k=%.5f]",t); }
    for(int i=0;i<=mx&&i<63;i++) printf(" %ld",h[i]); printf("\n");
    // greedy thinning: process overloaded lines in random order; remove the point on the line lying on most
    // overloaded lines, ties by fewest load-1 lines (lines it alone covers)
    int *ov=malloc(sizeof(int)*N); int nov=0; for(int L=0;L<N;L++) if(cnt[L]>K) ov[nov++]=L;
    for(int i=nov-1;i>0;i--){ int j=rnd64()%(i+1); int t=ov[i];ov[i]=ov[j];ov[j]=t; }
    for(int i=0;i<nov;i++){ int L=ov[i]; int *ql=lp+(long)L*R;
      while(cnt[L]>K){ long bs=1L<<60; int bq=-1;
        for(int r=0;r<R;r++){ int Q=ql[r]; if(!inS[Q]) continue; long o=0,l1=0;
          for(int k=0;k<R;k++){ int Mm=pl[(long)Q*R+k]; if(cnt[Mm]>K) o++; if(cnt[Mm]==1) l1++; }
          long sc=-1000*o+l1*10+(long)(rnd64()%10); if(sc<bs){bs=sc;bq=Q;} }
        inS[bq]=0; for(int k=0;k<R;k++) cnt[pl[(long)bq*R+k]]--; } }
    free(ov);
    if(!restrict_) for(int P=0;P<N;P++) allow[P]=1;
  } else for(int P=0;P<N;P++) allow[P]=1;
  for(int L=0;L<N;L++){ int *ql=lp+(long)L*R; for(int r=0;r<R;r++) if(allow[ql[r]]){cov[L]=1;break;} }
  dead=0; for(int L=0;L<N;L++) if(!cov[L]) dead++;
  recompute();
  int thinu=nu+dead;
  // greedy add-back / random greedy fill (allowed points only)
  int *perm=malloc(sizeof(int)*N); for(int i=0;i<N;i++) perm[i]=i; for(int i=N-1;i>0;i--){ int j=rnd64()%(i+1); int t=perm[i];perm[i]=perm[j];perm[j]=t; }
  for(int i=0;i<N;i++){ int P=perm[i]; if(allow[P]&&!inS[P]&&fb[P]==0&&g[P]>0) setpt(P,1); }
  int startu=nu+dead, best=nu; memcpy(bestS,inS,N);
  { int sz=0; for(int P=0;P<N;P++) sz+=inS[P]; printf("START mode=%s q=%d K=%d thinned_u=%d start_u=%d frac=%.5f size=%d dead=%d build=%.1fs\n",mode,q,K,thinu,startu,startu/(double)N,sz,dead,tbuild); }
  double t0=now(), tbest=0; long it=0, wsum=N; int *rem=malloc(sizeof(int)*R), *brem=malloc(sizeof(int)*R);
  double cps[]={1,3,10,30,100,300,1000,3000}; int ncp=0;
  while(nu>0){
    if((it&63)==0){ double t=now()-t0; while(ncp<8&&t>=cps[ncp]){ printf("cp t=%.0f best=%d cur=%d\n",cps[ncp],best+dead,nu+dead); ncp++; } if(t>T) break; }
    it++;
    int L=ulist[rnd64()%nu]; int *ql=lp+(long)L*R;
    int nc=0; long pr[4]; int pc[4];
    for(int r=0;r<R;r++){ int P=ql[r]; if(!allow[P]||tabu[P]>it) continue; long v=-g[P]+(long)fb[P]*2;
      if(nc<4){ pc[nc]=P; pr[nc]=v; nc++; } else { int wi=0; for(int j=1;j<4;j++) if(pr[j]>pr[wi]) wi=j; if(v<pr[wi]||(v==pr[wi]&&(rnd64()&1))){pr[wi]=v;pc[wi]=P;} } }
    if(nc==0) continue;
    long bd=1L<<60; int bp=-1,bnr=0;
    for(int j=0;j<nc;j++){ int nr; long dl=evalmove(pc[j],rem,&nr,it); if(dl<bd||(dl==bd&&(rnd64()&1))){bd=dl;bp=pc[j];bnr=nr;memcpy(brem,rem,sizeof(int)*nr);} }
    if(bd>=0){ bump(L); wsum++; if(bd>0 || urand()>=NOISE) continue; }
    for(int j=0;j<bnr;j++){ int Q=brem[j]; if(inS[Q]){ setpt(Q,0); tabu[Q]=it+10; } }
    setpt(bp,1); tabu[bp]=it+10;
    if(nu<best){ best=nu; memcpy(bestS,inS,N); tbest=now()-t0; }
    if(wsum>4L*N){ for(int i=0;i<N;i++) w[i]=(w[i]+1)/2; wsum=0; for(int i=0;i<N;i++) wsum+=w[i]; recompute(); }
  }
  double tt=now()-t0;
  int *c=calloc(N,sizeof(int)); int sz=0; for(int P=0;P<N;P++) if(bestS[P]){ sz++; if(!allow[P]){fprintf(stderr,"not allowed\n");return 3;} for(int k=0;k<R;k++) c[pl[(long)P*R+k]]++; }
  int un=0,mx=0; long h[64]={0}; for(int Mm=0;Mm<N;Mm++){ if(c[Mm]==0) un++; if(c[Mm]>mx) mx=c[Mm]; h[c[Mm]<63?c[Mm]:63]++; }
  if(un!=best+dead||mx>K){ fprintf(stderr,"VERIFY FAIL un=%d best=%d dead=%d mx=%d\n",un,best,dead,mx); return 3; }
  printf("RESULT mode=%s q=%d K=%d spec=%s seed=%ld T=%.1f it=%ld thinned=%d start=%d best=%d frac=%.6f size=%d mu=%.3f maxload=%d dead=%d deadfrac=%.6f tbest=%.1f hist:",
    mode,q,K,spec,seed,tt,it,thinu,startu,un,un/(double)N,sz,sz*(double)(q+1)/N,mx,dead,dead/(double)N,tbest);
  for(int i=0;i<=mx;i++) printf(" %ld",h[i]); printf("\n");
  if(out){ FILE*f=fopen(out,"w"); for(int i=0;i<N;i++) if(bestS[i]) fprintf(f,"%d\n",i); fclose(f); }
  return 0;
}
