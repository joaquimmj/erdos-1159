// Violation-floor local search on PG(2,p), p prime (non-invariant).
// Penalty of line L with load c: w_L * u(c), u(0)=1, u(c)=OV*(c-K) for c>K, else 0.
// Focused weighted tabu walk: pick a random violated line, flip the best point on it; bump w_L at local minima.
// Tracks: best number of bad lines (uncovered + overloaded), best number of uncovered lines among states with
// max load <= K (an upper bound for e_K), and a greedy hard-cap repair of the best-bad-lines state.
// usage: ./vf p K seconds seed OV [outprefix]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int p,K,N,R; static int *lp,*pl; // lp[L*R+k], pl[P*R+k], R=p+1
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
static int *cnt,*w,*tabu,*vpos,*vlist,nv; static char *inS; static long *d; static int OV;
static inline long u(int c){ return c==0?1:(c>K?(long)OV*(c-K):0); }
static inline long contrib(int c,int in){ return in? u(c-1)-u(c) : u(c+1)-u(c); }
static inline int bad(int c){ return c==0||c>K; }
static void vadd(int L){ vpos[L]=nv; vlist[nv++]=L; }
static void vdel(int L){ int i=vpos[L]; int M=vlist[--nv]; vlist[i]=M; vpos[M]=i; vpos[L]=-1; }
static int nu,no; // uncovered, overloaded counts
static void flip(int P){
  int add=!inS[P];
  for(int k=0;k<R;k++){ int M=pl[(long)P*R+k]; int c=cnt[M], c2=c+(add?1:-1);
    int z = (c>=2&&c<=K-1) && (c2>=2&&c2<=K-1);
    if(!z){ int *q=lp+(long)M*R; long wm=w[M];
      for(int r=0;r<R;r++){ int Q=q[r]; if(Q==P) continue; long o=contrib(c,inS[Q]), n2=contrib(c2,inS[Q]); if(o!=n2) d[Q]+=wm*(n2-o); } }
    if(bad(c)&&!bad(c2)) vdel(M); else if(!bad(c)&&bad(c2)) vadd(M);
    nu += (c2==0)-(c==0); no += (c2>K)-(c>K);
    cnt[M]=c2; }
  inS[P]=add; d[P]=-d[P];
}
static void recompute(void){ for(int P=0;P<N;P++){ long s=0; for(int k=0;k<R;k++){ int M=pl[(long)P*R+k]; s+=(long)w[M]*contrib(cnt[M],inS[P]); } d[P]=s; } }
// greedy hard-cap repair: remove points until max load <= K, then add points that keep load <= K, best-gain first. returns #uncovered.
static int repair(char *S, int *mxout){
  int *c=calloc(N,sizeof(int)); for(int P=0;P<N;P++) if(S[P]) for(int k=0;k<R;k++) c[pl[(long)P*R+k]]++;
  for(;;){ // remove the point on an overloaded line that uncovers fewest lines, prefer points on many overloaded lines
    int L=-1; for(int M=0;M<N;M++) if(c[M]>K){L=M;break;} if(L<0) break;
    int best=-1; long bs=1L<<60;
    for(int r=0;r<R;r++){ int Q=lp[(long)L*R+r]; if(!S[Q]) continue; long s=0; for(int k=0;k<R;k++){int M=pl[(long)Q*R+k]; if(c[M]==1) s+=1000; if(c[M]>K) s-=1;} if(s<bs){bs=s;best=Q;} }
    S[best]=0; for(int k=0;k<R;k++) c[pl[(long)best*R+k]]--; }
  for(;;){ int best=-1,bg=0; for(int P=0;P<N;P++){ if(S[P]) continue; int g=0,ok=1; for(int k=0;k<R;k++){int M=pl[(long)P*R+k]; if(c[M]>=K){ok=0;break;} if(c[M]==0)g++;} if(ok&&g>bg){bg=g;best=P;} }
    if(best<0) break; S[best]=1; for(int k=0;k<R;k++) c[pl[(long)best*R+k]]++; }
  int un=0,mx=0; for(int M=0;M<N;M++){ if(c[M]==0) un++; if(c[M]>mx) mx=c[M]; } *mxout=mx; free(c); return un; }
// diagnostics of a set: uncovered count, max #uncovered lines through one point
static void diag(char *S,int *un,int *ov,int *mxconc,int *sz){ int *c=calloc(N,sizeof(int)); *sz=0;
  for(int P=0;P<N;P++) if(S[P]){ (*sz)++; for(int k=0;k<R;k++) c[pl[(long)P*R+k]]++; }
  *un=0;*ov=0; for(int M=0;M<N;M++){ if(c[M]==0)(*un)++; if(c[M]>K)(*ov)++; }
  *mxconc=0; for(int P=0;P<N;P++){ int s=0; for(int k=0;k<R;k++) if(bad(c[pl[(long)P*R+k]])) s++; if(s>*mxconc)*mxconc=s; } free(c); }
int main(int argc,char**argv){
  if(argc<6){ fprintf(stderr,"usage: vf p K seconds seed OV [out]\n"); return 1; }
  p=atoi(argv[1]); K=atoi(argv[2]); double T=atof(argv[3]); rs^=atoll(argv[4])*2654435761ULL+1; OV=atoi(argv[5]); const char*out=argc>6?argv[6]:0;
  build();
  cnt=calloc(N,sizeof(int)); w=malloc(sizeof(int)*N); tabu=calloc(N,sizeof(int)); vpos=malloc(sizeof(int)*N); vlist=malloc(sizeof(int)*N);
  inS=calloc(N,1); d=calloc(N,sizeof(long)); char *bestS=malloc(N), *bestH=malloc(N);
  for(int i=0;i<N;i++){w[i]=1;vpos[i]=-1;}
  double lam=0.5*(K+1)/1.0; double dens=lam/(p+1);
  for(int P=0;P<N;P++) if(urand()<dens){ inS[P]=1; for(int k=0;k<R;k++) cnt[pl[(long)P*R+k]]++; }
  nv=0;nu=0;no=0; for(int L=0;L<N;L++){ if(bad(cnt[L])) vadd(L); nu+=cnt[L]==0; no+=cnt[L]>K; }
  recompute();
  int best=nv, bestHard=(no==0?nu:N+1); memcpy(bestS,inS,N); if(no==0) memcpy(bestH,inS,N);
  double t0=now(), tbest=0; long it=0, wsum=N; int *cand=malloc(sizeof(int)*R);
  // checkpoints for budget dependence
  double cps[]={1,3,10,30,100,300,1000,3000}; int ncp=0;
  while(nv>0){
    if((it&255)==0){ double t=now()-t0; while(ncp<8&&t>=cps[ncp]){ printf("cp t=%.0f best_bad=%d best_hard_unc=%d\n",cps[ncp],best,bestHard); ncp++; } if(t>T) break; }
    it++;
    int L=vlist[rnd64()%nv]; int c=cnt[L];
    long bd=1L<<60; int nb=0; int *q=lp+(long)L*R;
    for(int r=0;r<R;r++){ int P=q[r]; if(c==0&&inS[P]) continue; if(c>K&&!inS[P]) continue; if(tabu[P]>it) continue;
      if(d[P]<bd){bd=d[P];nb=0;} if(d[P]==bd) cand[nb++]=P; }
    if(nb==0) continue;
    if(bd>=0){ w[L]++; wsum++; long dl=1; for(int r=0;r<R;r++){ int Q=q[r]; d[Q]+=dl*contrib(c,inS[Q]); }
      if(urand()<0.3) continue; }
    int P=cand[rnd64()%nb]; flip(P); tabu[P]=it+7;
    if(nv<best){ best=nv; memcpy(bestS,inS,N); tbest=now()-t0; }
    if(no==0&&nu<bestHard){ bestHard=nu; memcpy(bestH,inS,N); }
    if(wsum>20L*N){ for(int i=0;i<N;i++) w[i]=(w[i]+1)/2; wsum=0; for(int i=0;i<N;i++) wsum+=w[i]; recompute(); }
  }
  double tt=now()-t0;
  // verify best states from scratch and repair
  int un,ov,mc,sz; diag(bestS,&un,&ov,&mc,&sz);
  if(un+ov!=best){ fprintf(stderr,"verify mismatch %d %d\n",un+ov,best); return 3; }
  char *rep=malloc(N); memcpy(rep,bestS,N); int mx; int ur=repair(rep,&mx);
  int un2=-1,ov2,mc2,sz2; if(bestHard<=N){ diag(bestH,&un2,&ov2,&mc2,&sz2); if(ov2!=0||un2!=bestHard){fprintf(stderr,"hard verify mismatch\n");return 3;} }
  int ehard = bestHard; if(ur<ehard) ehard=ur;
  printf("RESULT p=%d K=%d OV=%d T=%.1f it=%ld best_bad=%d (unc=%d over=%d size=%d maxconc=%d tbest=%.1f) best_hard_unc=%d repair_unc=%d(maxload=%d) eK_ub=%d sqrtN=%.1f\n",
    p,K,OV,tt,it,best,un,ov,sz,mc,tbest,bestHard,ur,mx,ehard,__builtin_sqrt((double)N));
  if(out){ char fn[256]; sprintf(fn,"%s_best.txt",out); FILE*f=fopen(fn,"w"); for(int i=0;i<N;i++) if(bestS[i]) fprintf(f,"%d\n",i); fclose(f);
    sprintf(fn,"%s_hard.txt",out); f=fopen(fn,"w"); char *H = (ur<=bestHard)?rep:bestH; for(int i=0;i<N;i++) if(H[i]) fprintf(f,"%d\n",i); fclose(f); }
  return 0;
}
