/* vc.c: simulated annealing for the cap-4 violation cost
     cost(S) = sum_L g(|S cap L|),  g(y) = [y != 1 mod 3] + (y-1)(y-4)/2,
   over all point sets S of a projective plane given as a line->points file (gen_plane.py).
   Moves: single-point flips (add/remove). Restarts with geometric cooling.
   Usage: ./vc plane.txt seconds seed outprefix [T0 T1 sweeps_per_restart]
   Writes the best set found (point indices) to outprefix.set and a log line per restart. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

static int q, N, K1;           /* K1 = q+1 */
static int *lp;                /* lines: N*(q+1) */
static int *pl;                /* point -> lines through it: N*(q+1) */
static int *x, *y, *bestx;
static long long G[1024];      /* g values */

static unsigned long long rs;
static inline unsigned long long rng(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double urand(void){ return (rng() >> 11) * (1.0/9007199254740992.0); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec + 1e-9*t.tv_nsec; }

static long long gfun(int v){ long long a = ((v%3)!=1); return a + (long long)(v-1)*(v-4)/2; }

static long long fullcost(int *xx, int *yy){
  long long c = 0;
  for (int L=0; L<N; L++){ int s=0; for (int j=0;j<K1;j++) s += xx[lp[L*K1+j]]; if (yy) yy[L]=s; c += G[s]; }
  return c;
}

int main(int argc, char **argv){
  if (argc < 5){ fprintf(stderr,"usage\n"); return 1; }
  FILE *f = fopen(argv[1],"r"); double secs = atof(argv[2]); rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[3])*2654435761ULL; if(!rs) rs=1;
  const char *out = argv[4];
  double T0 = argc>5? atof(argv[5]) : 2.0, T1 = argc>6? atof(argv[6]) : 0.15; double sweeps = argc>7? atof(argv[7]) : 2000;
  if (fscanf(f,"%d %d",&q,&N)!=2) return 1; K1=q+1;
  lp = malloc(sizeof(int)*N*K1); pl = malloc(sizeof(int)*N*K1); int *deg = calloc(N,sizeof(int));
  for (int L=0; L<N; L++) for (int j=0;j<K1;j++){ int P; if(fscanf(f,"%d",&P)!=1) return 1; lp[L*K1+j]=P; pl[P*K1+deg[P]++]=L; }
  fclose(f);
  for (int P=0;P<N;P++) if (deg[P]!=K1){ fprintf(stderr,"bad degree\n"); return 1; }
  /* sanity: two lines meet in exactly one point (sample) */
  { int *mark = calloc(N,sizeof(int)); for (int L=0; L<N; L+= (N/50)+1){ for(int j=0;j<K1;j++) mark[lp[L*K1+j]]=L+1; for(int M=0;M<N;M++){ if(M==L) continue; int c=0; for(int j=0;j<K1;j++) c += mark[lp[M*K1+j]]==L+1; if(c!=1){fprintf(stderr,"not a plane\n");return 1;} } } free(mark); }
  for (int v=0; v<1024; v++) G[v]=gfun(v);
  x = calloc(N,sizeof(int)); y = calloc(N,sizeof(int)); bestx = calloc(N,sizeof(int));
  long long best = -1; double t0 = now(); int restart = 0;
  long long steps_per_restart = (long long)(sweeps * N);
  char logn[512]; snprintf(logn,sizeof logn,"%s.log",out); FILE *lg = fopen(logn,"w");
  fprintf(lg,"# q=%d N=%d T0=%g T1=%g sweeps=%g seed=%s\n", q,N,T0,T1,sweeps,argv[3]);
  while (now()-t0 < secs){
    /* random start of density ~ 2.2/q */
    double dens = 2.2/(double)q;
    for (int P=0;P<N;P++) x[P] = urand() < dens;
    long long c = fullcost(x,y), rbest = c;
    double lT0 = log(T0), lT1 = log(T1);
    for (long long it=0; it<steps_per_restart; it++){
      double T = exp(lT0 + (lT1-lT0)*(double)it/steps_per_restart);
      int P = rng() % N; int dlt = x[P] ? -1 : 1; long long d = 0;
      int *ls = pl + P*K1;
      for (int j=0;j<K1;j++){ int v = y[ls[j]]; d += G[v+dlt]-G[v]; }
      if (d <= 0 || urand() < exp(-(double)d/T)){
        x[P] ^= 1; for (int j=0;j<K1;j++) y[ls[j]] += dlt; c += d;
        if (c < rbest) rbest = c;
        if (best < 0 || c < best){ best = c; memcpy(bestx,x,sizeof(int)*N); }
      }
      if ((it & 0xFFFFF)==0 && now()-t0 > secs) break;
    }
    int s=0; for(int P=0;P<N;P++) s+=x[P];
    fprintf(lg,"restart %d end_cost %lld restart_best %lld global_best %lld s_end %d t %.1f\n",restart,c,rbest,best,s,now()-t0); fflush(lg);
    restart++;
    if (best == 0) break;
  }
  /* re-verify best from scratch */
  long long chk = fullcost(bestx,y); int s=0; for(int P=0;P<N;P++) s+=bestx[P];
  int hist[64]={0}; for(int L=0;L<N;L++){ int v=y[L]; if(v>63)v=63; hist[v]++; }
  fprintf(lg,"BEST cost %lld recheck %lld size %d restarts %d\n",best,chk,s,restart);
  fprintf(lg,"loads:"); for(int v=0;v<64;v++) if(hist[v]) fprintf(lg," t%d=%d",v,hist[v]); fprintf(lg,"\n"); fclose(lg);
  char sn[512]; snprintf(sn,sizeof sn,"%s.set",out); FILE *so=fopen(sn,"w");
  fprintf(so,"# q=%d cost=%lld size=%d\n",q,chk,s); for(int P=0;P<N;P++) if(bestx[P]) fprintf(so,"%d\n",P); fclose(so);
  printf("q=%d best=%lld size=%d restarts=%d\n",q,chk,s,restart);
  return 0;
}
