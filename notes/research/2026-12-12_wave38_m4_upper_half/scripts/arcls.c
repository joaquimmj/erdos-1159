/* Local search (simulated annealing on swap moves) for point sets in a projective plane.
   Input: incidence file from plane.py.
   mode max : find large (k,4)-arcs (no 5 collinear). Cost = sum_L max(0, x_L-4). When cost 0, grow by one point.
   mode t0  : fixed size s; cost = sum_L [x_L=0] + W*max(0,x_L-4); report min #external lines among cap-4 states.
   Usage: arcls plane.txt max  seconds seed [k0]
          arcls plane.txt t0 s seconds seed W
   Prints best value and the best set (point indices). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

static int q, N, K1;            /* K1 = q+1 */
static int *lp;                 /* lp[L*K1+i] point i of line L */
static int *pl;                 /* pl[P*K1+i] line i through P */
static int *x;                  /* loads */
static char *in;                /* membership */
static int *S, *posS, *T, *posT; static int ns, nt;
static int *bad, *posBad, nbad; /* bad lines */
static int g[1024];
static int stamp_v = 1, *stamp;
static unsigned long long rs;
static inline unsigned long long rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return rs; }
static inline double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }
static int isbad(int L){ return g[x[L]]>0; }
static void setbad(int L){ int b=isbad(L); if(b && posBad[L]<0){posBad[L]=nbad;bad[nbad++]=L;} else if(!b && posBad[L]>=0){int i=posBad[L]; int M=bad[--nbad]; bad[i]=M; posBad[M]=i; posBad[L]=-1;} }
static void addpt(int P){ in[P]=1; int i=posT[P]; int Q=T[--nt]; T[i]=Q; posT[Q]=i; posT[P]=-1; posS[P]=ns; S[ns++]=P;
  for(int j=0;j<K1;j++){int L=pl[P*K1+j]; x[L]++; setbad(L);} }
static void delpt(int P){ in[P]=0; int i=posS[P]; int Q=S[--ns]; S[i]=Q; posS[Q]=i; posS[P]=-1; posT[P]=nt; T[nt++]=P;
  for(int j=0;j<K1;j++){int L=pl[P*K1+j]; x[L]--; setbad(L);} }
static long totcost(void){ long c=0; for(int L=0;L<N;L++) c+=g[x[L]]; return c; }
static int delta_swap(int u, int v){ /* remove u add v */
  stamp_v++; int d=0;
  for(int j=0;j<K1;j++){int L=pl[v*K1+j]; stamp[L]=stamp_v;}
  for(int j=0;j<K1;j++){int L=pl[u*K1+j]; if(stamp[L]==stamp_v){stamp[L]=-stamp_v; continue;} d+=g[x[L]-1]-g[x[L]];}
  for(int j=0;j<K1;j++){int L=pl[v*K1+j]; if(stamp[L]==-stamp_v) continue; d+=g[x[L]+1]-g[x[L]];}
  return d; }
static int delta_add(int v){ int d=0; for(int j=0;j<K1;j++){int L=pl[v*K1+j]; d+=g[x[L]+1]-g[x[L]];} return d; }

static void read_plane(const char *fn){
  FILE *f=fopen(fn,"r"); if(!f){perror("plane");exit(1);} if(fscanf(f,"%d %d",&q,&N)!=2) exit(1); K1=q+1;
  lp=malloc(sizeof(int)*N*K1); pl=malloc(sizeof(int)*N*K1); int *cnt=calloc(N,sizeof(int));
  for(int L=0;L<N;L++) for(int i=0;i<K1;i++){int P; if(fscanf(f,"%d",&P)!=1) exit(1); lp[L*K1+i]=P; pl[P*K1+cnt[P]++]=L;}
  fclose(f); free(cnt);
  x=calloc(N,sizeof(int)); in=calloc(N,1); S=malloc(sizeof(int)*N); posS=malloc(sizeof(int)*N); T=malloc(sizeof(int)*N); posT=malloc(sizeof(int)*N);
  bad=malloc(sizeof(int)*N); posBad=malloc(sizeof(int)*N); stamp=calloc(N,sizeof(int));
  ns=0; nt=N; for(int P=0;P<N;P++){T[P]=P;posT[P]=P;posS[P]=-1;} nbad=0; for(int L=0;L<N;L++) posBad[L]=-1;
}
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }

/* one annealing phase at fixed size; returns final cost; keeps best-in-phase state copy in bestS when cost==target */
static long anneal(long cost, double tlimit, double T0, long *bestcost, int *bestS, int *bestns, int track_t0){
  double t_start=now(); double temp=T0; long it=0;
  while(1){
    if((it&1023)==0){ double el=now()-t_start; if(el>tlimit) break; temp=T0*(1.0-el/tlimit)+0.05; }
    it++;
    int u,v;
    if(nbad>0 && (rnd()&1)){ int L=bad[rnd()%nbad];
      if(x[L]==0){ v=lp[L*K1+rnd()%K1]; u=S[rnd()%ns]; }
      else { /* excess: remove a point of S on L */ int c=0,P; do{P=lp[L*K1+rnd()%K1];}while(!in[P] && ++c<1000); u=P; v=T[rnd()%nt]; if(!in[u]) continue; }
    } else { u=S[rnd()%ns]; v=T[rnd()%nt]; }
    if(in[v]||!in[u]) continue;
    int d=delta_swap(u,v);
    if(d<=0 || urand()<exp(-d/temp)){ delpt(u); addpt(v); cost+=d;
      if(cost<*bestcost){ int ok=1; if(track_t0){ for(int i=0;i<nbad;i++) if(x[bad[i]]>4){ok=0;break;} }
        if(ok){*bestcost=cost; memcpy(bestS,S,sizeof(int)*ns); *bestns=ns; if(cost==0) break;} }
    }
  }
  return cost;
}

int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage\n");return 1;}
  read_plane(argv[1]);
  int *bestS=malloc(sizeof(int)*N); int bestns=0;
  if(!strcmp(argv[2],"max")){
    double secs=atof(argv[3]); rs=0x9E3779B97F4A7C15ULL^(unsigned long long)atoll(argv[4])*2654435761ULL; for(int i=0;i<20;i++) rnd();
    int k0 = argc>5? atoi(argv[5]) : 2*q;
    for(int i=0;i<=q+1;i++) g[i]= i>4? i-4:0;
    for(int i=0;i<k0;i++){ addpt(T[rnd()%nt]); }
    long cost=totcost(); int bestk=0; double t0=now();
    while(now()-t0<secs){
      long bc=cost; int dummy;
      double rem=secs-(now()-t0); double per = rem<20? rem: 20;
      cost=anneal(cost, per, 1.0, &bc, bestS, &dummy, 0);
      if(cost==0){ if(ns>bestk){bestk=ns; memcpy(bestS,S,sizeof(int)*ns); bestns=ns;
          fprintf(stderr,"q=%d found k=%d at %.1fs\n",q,ns,now()-t0);}
        /* grow: add best point */
        int bv=-1,bd=1<<30; for(int r=0;r<200;r++){int v=T[rnd()%nt]; int d=delta_add(v); if(d<bd){bd=d;bv=v;}}
        addpt(bv); cost+=bd; }
    }
    printf("q %d maxk %d\n", q, bestk); printf("set");
    for(int i=0;i<bestns;i++) printf(" %d",bestS[i]); printf("\n");
  } else {
    int s=atoi(argv[3]); double secs=atof(argv[4]); rs=0x9E3779B97F4A7C15ULL^(unsigned long long)atoll(argv[5])*2654435761ULL; for(int i=0;i<20;i++) rnd();
    int W=atoi(argv[6]);
    g[0]=1; for(int i=1;i<=4;i++) g[i]=0; for(int i=5;i<=q+1;i++) g[i]=W*(i-4);
    for(int i=0;i<s;i++) addpt(T[rnd()%nt]);
    long cost=totcost(); long bc=1L<<40;
    double t0=now();
    while(now()-t0<secs){ double rem=secs-(now()-t0); double per= rem<15? rem:15;
      cost=anneal(cost, per, 1.5, &bc, bestS, &bestns, 1); if(bc==0) break; }
    printf("q %d s %d mint0 %ld\n", q, s, bc); printf("set");
    for(int i=0;i<bestns;i++) printf(" %d",bestS[i]); printf("\n");
  }
  return 0;
}
