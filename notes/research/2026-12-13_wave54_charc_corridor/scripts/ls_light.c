/* ls_light.c -- memory/time-light hard-cap search for (1..K)-sets in PG(2,q) for large q
   (Singer model: point P on line L iff P - L in D mod N).  Only line loads are stored; move values are
   computed on the fly.  Phase 1: greedy capped covering of random uncovered lines.  Phase 2: tabu repair
   (add a point on an uncovered line, remove from each overfull line the point whose removal uncovers
   fewest lines).  Optional forced tangents (kf lines through point 0, point 0 frozen in S).
   usage: ls_light Dfile K seconds seed kf outfile      (writes the final set; verify with verify.py) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int q,K,N,R,*D,*cnt,*upos,*ulist,nu; static char *inS,*allow,*fixd; static long *tabu;
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd64(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static inline int LP(int L,int r){ int x=L+D[r]; return x>=N? x-N: x; }
static inline int PL(int P,int k){ int x=P-D[k]; return x<0? x+N: x; }
static void uadd(int L){ upos[L]=nu; ulist[nu++]=L; }
static void udel(int L){ int i=upos[L]; int M=ulist[--nu]; ulist[i]=M; upos[M]=i; upos[L]=-1; }
static void setpt(int P,int add){ inS[P]=add; for(int k=0;k<R;k++){ int L=PL(P,k); if(add){ if(cnt[L]==0) udel(L); cnt[L]++; } else { cnt[L]--; if(cnt[L]==0) uadd(L); } } }
static int loss(int Q){ int s=0; for(int k=0;k<R;k++) if(cnt[PL(Q,k)]==1) s++; return s; }
int main(int argc,char**argv){
  FILE*fi=fopen(argv[1],"r"); K=atoi(argv[2]); double T=atof(argv[3]); long seed=atol(argv[4]); int kf=atoi(argv[5]); const char*out=argv[6];
  rs^=seed*2654435761ULL+1; for(int i=0;i<20;i++) rnd64();
  if(fscanf(fi,"%d %d %d",&q,&N,&R)!=3) return 1; D=malloc(sizeof(int)*R); for(int j=0;j<R;j++) if(fscanf(fi,"%d",&D[j])!=1) return 1; fclose(fi);
  cnt=calloc(N,sizeof(int)); upos=malloc(sizeof(int)*N); ulist=malloc(sizeof(int)*N); inS=calloc(N,1); allow=malloc(N); fixd=calloc(N,1); tabu=calloc(N,sizeof(long));
  memset(allow,1,N); nu=0; for(int L=0;L<N;L++) uadd(L);
  int *perm=malloc(sizeof(int)*R); for(int j=0;j<R;j++) perm[j]=j; for(int j=R-1;j>0;j--){int r=rnd64()%(j+1),t=perm[j];perm[j]=perm[r];perm[r]=t;}
  if(kf>0){ for(int a=0;a<kf;a++){ int L=PL(0,perm[a]); for(int r=0;r<R;r++){ int P=LP(L,r); if(P!=0) allow[P]=0; } } fixd[0]=1; setpt(0,1); }
  double t0=now(); long it=0; int best=nu; double tbest=0; int SAMP=24; int *rem=malloc(sizeof(int)*R*2);
  /* phase 1: greedy */
  int fails=0;
  while(nu>0 && fails<20*nu+1000){
    int L=ulist[rnd64()%nu]; int bp=-1,bg=-1;
    for(int s=0;s<SAMP;s++){ int P=LP(L,rnd64()%R); if(!allow[P]) continue; int ok=1,g=0; for(int k=0;k<R;k++){int M=cnt[PL(P,k)]; if(M>=K){ok=0;break;} if(M==0) g++;} if(ok&&g>bg){bg=g;bp=P;} }
    if(bp>=0){ setpt(bp,1); fails=0; } else fails++;
  }
  int sz0=0; for(int P=0;P<N;P++) sz0+=inS[P];
  printf("GREEDY q=%d K=%d kf=%d uncovered=%d size=%d t=%.1f\n",q,K,kf,nu,sz0,now()-t0); fflush(stdout);
  best=nu;
  /* phase 2: tabu repair */
  while(nu>0){
    if((it&15)==0 && now()-t0>T) break;
    it++;
    int L=ulist[rnd64()%nu]; long bd=1L<<60; int bp=-1, bnr=0;
    for(int s=0;s<6;s++){ int P=LP(L,rnd64()%R); if(!allow[P]) continue; if(tabu[P]>it && s<5) continue;
      long d=0; int nr=0; int gain=0;
      for(int k=0;k<R;k++){ int M=PL(P,k); if(cnt[M]==0) gain++; if(cnt[M]==K){ int bq=-1,bl=1<<30; for(int r=0;r<R;r++){ int Q=LP(M,r); if(!inS[Q]||fixd[Q]) continue; int l=loss(Q)+(tabu[Q]>it?1000:0); if(l<bl||(l==bl&&(rnd64()&1))){bl=l;bq=Q;} } if(bq<0){d=1L<<50;break;} rem[nr++]=bq; d+=bl; } }
      d-=gain; if(d<bd){ bd=d; bp=P; bnr=nr; memcpy(rem+R,rem,sizeof(int)*nr); } }
    if(bp<0) continue;
    if(bd>=(1L<<49)) continue;
    if(bd>0 && (rnd64()%100)>=30) continue;
    for(int j=0;j<bnr;j++){ int Q=rem[R+j]; if(inS[Q]){ setpt(Q,0); tabu[Q]=it+10+rnd64()%10; } }
    setpt(bp,1); tabu[bp]=it+10+rnd64()%10;
    if(nu<best){ best=nu; tbest=now()-t0; }
  }
  int sz=0; for(int P=0;P<N;P++) sz+=inS[P];
  printf("RESULT q=%d K=%d kf=%d seed=%ld it=%ld uncovered=%d best=%d size=%d t=%.1f tbest=%.1f\n",q,K,kf,seed,it,nu,best,sz,now()-t0,tbest);
  FILE*f=fopen(out,"w"); fprintf(f,"%d %d %d %d\n",q,N,K,kf); for(int P=0;P<N;P++) if(inS[P]) fprintf(f,"%d\n",P); fclose(f);
  return 0;
}
