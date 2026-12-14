/* relax_sa: one-line M'-relaxation of a centre (1..4)-set (W55).
   Find A' in AG(2,p), |A'| = 2p+1 (so e = p+1, w = 1 with V = vertical point), such that for the slopes
   m = 0..nM-1 every line y = m x + c has 1..4 points of A' and exactly v0 of them have 4 points
   (constant defect degree d0 = p+1-3*v0 on M').  Lines of other slopes and vertical lines are free.
   Simulated annealing over size-preserving swaps.
   usage: relax_sa p nM v0 seconds seed outfile        exit 0 iff cost 0 (file written only then). */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <math.h>
static int p, nM, v0; static int *cnt, *v4, *inA, *Alist, *pos;
static unsigned long long rs;
static inline unsigned long long rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return rs; }
static inline double urand(void){ return (rnd() >> 11) * (1.0/9007199254740992.0); }
static inline int pen(int c){ return c < 1 ? 1 : (c > 4 ? c - 4 : 0); }
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9*t.tv_nsec; }
static int LAM = 1;
static long cost_dir(int m){ long s = 0; for(int c = 0; c < p; c++) s += pen(cnt[m*p + c]); return s + LAM*labs(v4[m] - v0); }
/* delta of adding (dl=+1) or removing (dl=-1) point (x,y) on every M' line through it */
static long delta(int x, int y, int dl){
  long d = 0;
  for(int m = 0; m < nM; m++){ int c = ((y - m*x) % p + p) % p; int o = cnt[m*p + c], n = o + dl;
    d += pen(n) - pen(o);
    int dv = (n == 4) - (o == 4);
    if(dv) d += LAM*(labs(v4[m] + dv - v0) - labs(v4[m] - v0)); }
  return d;
}
static void apply(int x, int y, int dl){
  for(int m = 0; m < nM; m++){ int c = ((y - m*x) % p + p) % p; int o = cnt[m*p + c], n = o + dl;
    cnt[m*p + c] = n; v4[m] += (n == 4) - (o == 4); }
}
int main(int argc, char **argv){
  if(argc < 7){ fprintf(stderr, "usage: relax_sa p nM v0 seconds seed outfile\n"); return 1; }
  p = atoi(argv[1]); nM = atoi(argv[2]); v0 = atoi(argv[3]); if(v0 < 0) LAM = 0;  /* v0 < 0: no class constraint */ double secs = atof(argv[4]);
  rs = strtoull(argv[5], 0, 10)*2654435761ULL + 99991;
  int N = p*p, s = 2*p + 1;
  cnt = calloc(nM*p, sizeof(int)); v4 = calloc(nM, sizeof(int)); inA = calloc(N, sizeof(int));
  Alist = malloc(sizeof(int)*s); pos = malloc(sizeof(int)*N);
  for(int k = 0; k < s; ){ int i = rnd() % N; if(!inA[i]){ inA[i] = 1; pos[i] = k; Alist[k++] = i; apply(i/p, i%p, +1); } }
  long cost = 0; for(int m = 0; m < nM; m++) cost += cost_dir(m);
  long best = cost; double t0 = now(), T = 2.0; long it = 0;
  while(cost > 0){
    if((it & 4095) == 0){ double el = now() - t0; if(el > secs) break; T = 2.0 * pow(0.02/2.0, fmod(el, 20.0)/20.0); }
    it++;
    int k = rnd() % s; int i = Alist[k]; int j; do { j = rnd() % N; } while(inA[j]);
    long d1 = delta(i/p, i%p, -1); apply(i/p, i%p, -1);
    long d2 = delta(j/p, j%p, +1);
    long d = d1 + d2;
    if(d <= 0 || urand() < exp(-d / T)){ apply(j/p, j%p, +1); inA[i] = 0; inA[j] = 1; Alist[k] = j; pos[j] = k; cost += d; if(cost < best) best = cost; }
    else apply(i/p, i%p, +1);
  }
  fprintf(stderr, "p=%d nM=%d v0=%d cost=%ld best=%ld iters=%ld secs=%.1f\n", p, nM, v0, cost, best, it, now() - t0);
  printf("%ld %ld %.1f\n", cost, it, now() - t0);
  if(cost == 0){ FILE *g = fopen(argv[6], "w");
    fprintf(g, "# relax_sa p=%d nM=%d v0=%d: affine points (x y 1) of A' plus V = (0 1 0)\n0 1 0\n", p, nM, v0);
    for(int i = 0; i < N; i++) if(inA[i]) fprintf(g, "%d %d 1\n", i/p, i%p); fclose(g); }
  return cost == 0 ? 0 : 3;
}
