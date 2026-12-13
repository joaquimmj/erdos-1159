/* Unconstrained breakout/tabu local search for (1..C)-sets in a projective plane.
   Input file: N k, then N lines of k point indices.  Usage: ls file C seed seconds maxsol [smax] [init_density]
   Prints each distinct solution found (sorted indices) on a line starting with "SOL s=".
   After a hit, the search continues from a random kick (removal of 20% of S) to collect more hits. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int N, K, C, *lines, *pl, *plc, *x, *load, *viol, *vpos, nviol, *tabu;
static long long *w; static unsigned long long rs;
static unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }
static int v(int l){ return (l==0) + (l>C ? l-C : 0); }
static void setviol(int L){ int b = v(load[L])>0; if(b && vpos[L]<0){vpos[L]=nviol; viol[nviol++]=L;} else if(!b && vpos[L]>=0){int i=vpos[L], M=viol[--nviol]; viol[i]=M; vpos[M]=i; vpos[L]=-1;} }
static long long delta(int P){ long long d=0; int s = x[P]? -1: 1; for(int j=0;j<K;j++){int L=pl[P*K+j]; d += w[L]*(v(load[L]+s)-v(load[L]));} return d; }
static void flip(int P){ int s = x[P]? -1: 1; x[P]^=1; for(int j=0;j<K;j++){int L=pl[P*K+j]; load[L]+=s; setviol(L);} }
static unsigned long long *seen; static int nseen;
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); C=atoi(argv[2]); rs=0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[3])*2654435761ULL; if(!rs) rs=1;
  double secs=atof(argv[4]); int maxsol=atoi(argv[5]); int smax = argc>6? atoi(argv[6]) : 1<<30; double dens = argc>7? atof(argv[7]) : -1;
  if(fscanf(f,"%d %d",&N,&K)!=2) return 1;
  lines=malloc(sizeof(int)*N*K); pl=malloc(sizeof(int)*N*K); plc=calloc(N,sizeof(int));
  for(int L=0;L<N;L++) for(int j=0;j<K;j++){ if(fscanf(f,"%d",&lines[L*K+j])!=1) return 1; int P=lines[L*K+j]; pl[P*K+plc[P]++]=L; }
  x=calloc(N,sizeof(int)); load=calloc(N,sizeof(int)); viol=malloc(sizeof(int)*N); vpos=malloc(sizeof(int)*N); tabu=calloc(N,sizeof(int)); w=malloc(sizeof(long long)*N);
  seen=malloc(sizeof(unsigned long long)*100000);
  for(int L=0;L<N;L++){w[L]=1; vpos[L]=-1;} nviol=0;
  if(dens<0) dens = 2.0/(K-1);
  for(int P=0;P<N;P++) if((rnd()%1000000)/1e6 < dens) x[P]=1;
  for(int L=0;L<N;L++){ int l=0; for(int j=0;j<K;j++) l+=x[lines[L*K+j]]; load[L]=l; } for(int L=0;L<N;L++) setviol(L);
  clock_t t0=clock(); long long it=0; int nsol=0; int cand[4096];
  while((double)(clock()-t0)/CLOCKS_PER_SEC < secs && nsol<maxsol){
    it++;
    int S=0; /* size tracked lazily */
    if(nviol==0){
      for(int P=0;P<N;P++) S+=x[P];
      if(S<=smax){
        unsigned long long h=1469598103934665603ULL; for(int P=0;P<N;P++) if(x[P]) h=(h^P)*1099511628211ULL;
        int dup=0; for(int i=0;i<nseen;i++) if(seen[i]==h) dup=1;
        if(!dup){ seen[nseen++]=h; nsol++; printf("SOL s=%d it=%lld t=%.1f :",S,it,(double)(clock()-t0)/CLOCKS_PER_SEC); for(int P=0;P<N;P++) if(x[P]) printf(" %d",P); printf("\n"); fflush(stdout);}  
      }
      /* kick: remove ~20% of S, or if too large remove more */
      for(int P=0;P<N;P++) if(x[P] && rnd()%5==0) flip(P);
      continue;
    }
    int L = viol[rnd()%nviol]; int nc=0;
    if(load[L]==0){ for(int j=0;j<K;j++) cand[nc++]=lines[L*K+j]; }
    else { for(int j=0;j<K;j++) if(x[lines[L*K+j]]) cand[nc++]=lines[L*K+j]; }
    long long best=1LL<<60; int bp=-1, ties=0;
    for(int i=0;i<nc;i++){ int P=cand[i]; long long d=delta(P); if(tabu[P]>it && d>=0) continue; if(d<best){best=d;bp=P;ties=1;} else if(d==best){ ties++; if(rnd()%ties==0) bp=P; } }
    if(bp<0) bp=cand[rnd()%nc], best=delta(bp);
    if(best>=0){ for(int i=0;i<nviol;i++) w[viol[i]]++; }
    flip(bp); tabu[bp]=it+5+rnd()%10;
  }
  fprintf(stderr,"done it=%lld nsol=%d t=%.1f nviol=%d\n",it,nsol,(double)(clock()-t0)/CLOCKS_PER_SEC,nviol);
  return 0;
}
