/* Local search for small (1..C)-sets in PG(2,p), p prime.
   Usage: ls_min p C s_start seed seconds [out_prefix]
   Finds a (1..C)-set of size s_start, then repeatedly deletes the cheapest point and repairs,
   reporting each size reached.  Point / line indexing as in plane.py. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int p, C, N;
static int *L2P, *P2L; /* N x (p+1) */
static int *load, *inS, *tabu;
static long it = 0;
static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static int viol(int x){ return x == 0 ? 1 : (x > C ? x - C : 0); }
static int cost_all(void){ int c = 0; for (int l = 0; l < N; l++) c += viol(load[l]); return c; }
static int dadd(int P){ int d = 0; for (int k = 0; k <= p; k++){ int l = P2L[P*(p+1)+k]; d += viol(load[l]+1) - viol(load[l]); } return d; }
static int dremove(int P){ int d = 0; for (int k = 0; k <= p; k++){ int l = P2L[P*(p+1)+k]; d += viol(load[l]-1) - viol(load[l]); } return d; }
static void flip(int P, int on){ inS[P] = on; for (int k = 0; k <= p; k++) load[P2L[P*(p+1)+k]] += on ? 1 : -1; }
static void build(void){
  N = p*p + p + 1; L2P = malloc(sizeof(int)*N*(p+1)); P2L = malloc(sizeof(int)*N*(p+1));
  int *cnt = calloc(N, sizeof(int)); int l = 0;
  for (int m = 0; m < p; m++) for (int b = 0; b < p; b++, l++){
    for (int x = 0; x < p; x++) L2P[l*(p+1)+x] = x*p + (m*x + b) % p;
    L2P[l*(p+1)+p] = p*p + m; }
  for (int c = 0; c < p; c++, l++){ for (int y = 0; y < p; y++) L2P[l*(p+1)+y] = c*p + y; L2P[l*(p+1)+p] = p*p + p; }
  for (int m = 0; m <= p; m++) L2P[l*(p+1)+m] = p*p + m;
  for (l = 0; l < N; l++) for (int k = 0; k <= p; k++){ int P = L2P[l*(p+1)+k]; P2L[P*(p+1)+cnt[P]++] = l; }
  free(cnt);
}
/* repair at fixed size; returns 1 if cost reaches 0 */
static int repair(double tlimit, clock_t t0){
  int cost = cost_all();
  int *bad = malloc(sizeof(int)*N);
  while (cost > 0){
    if ((it & 255) == 0 && (double)(clock()-t0)/CLOCKS_PER_SEC > tlimit){ free(bad); return 0; }
    it++;
    int nb = 0; for (int l = 0; l < N; l++) if (viol(load[l])) bad[nb++] = l;
    int l = bad[rnd() % nb];
    int tt = 7 + rnd() % 10;
    if (load[l] == 0){ /* add a point of l, then remove best point elsewhere */
      int bestQ = -1, bd = 1<<30, nt = 0;
      for (int k = 0; k <= p; k++){ int Q = L2P[l*(p+1)+k]; if (tabu[Q] > it && rnd()%20) continue; int d = dadd(Q);
        if (d < bd){ bd = d; bestQ = Q; nt = 1; } else if (d == bd && rnd() % (++nt) == 0) bestQ = Q; }
      if (bestQ < 0) bestQ = L2P[l*(p+1) + rnd()%(p+1)];
      flip(bestQ, 1); tabu[bestQ] = it + tt;
      int bestP = -1; bd = 1<<30; nt = 0;
      for (int P = 0; P < N; P++) if (inS[P] && P != bestQ){ if (tabu[P] > it) continue; int d = dremove(P);
        if (d < bd){ bd = d; bestP = P; nt = 1; } else if (d == bd && rnd() % (++nt) == 0) bestP = P; }
      if (bestP < 0){ do bestP = rnd()%N; while (!inS[bestP] || bestP == bestQ); }
      flip(bestP, 0); tabu[bestP] = it + tt;
    } else { /* overfull: remove a point of l, then add best point */
      int bestP = -1, bd = 1<<30, nt = 0;
      for (int k = 0; k <= p; k++){ int P = L2P[l*(p+1)+k]; if (!inS[P]) continue; if (tabu[P] > it && rnd()%20) continue; int d = dremove(P);
        if (d < bd){ bd = d; bestP = P; nt = 1; } else if (d == bd && rnd() % (++nt) == 0) bestP = P; }
      if (bestP < 0){ for (int k = 0; k <= p; k++){ int P = L2P[l*(p+1)+k]; if (inS[P]){ bestP = P; break; } } }
      flip(bestP, 0); tabu[bestP] = it + tt;
      int bestQ = -1; bd = 1<<30; nt = 0;
      for (int Q = 0; Q < N; Q++) if (!inS[Q] && Q != bestP){ if (tabu[Q] > it) continue; int d = dadd(Q);
        if (d < bd){ bd = d; bestQ = Q; nt = 1; } else if (d == bd && rnd() % (++nt) == 0) bestQ = Q; }
      if (bestQ < 0){ do bestQ = rnd()%N; while (inS[bestQ] || bestQ == bestP); }
      flip(bestQ, 1); tabu[bestQ] = it + tt;
    }
    cost = cost_all();
  }
  free(bad); return 1;
}
int main(int argc, char **argv){
  p = atoi(argv[1]); C = atoi(argv[2]); int s = atoi(argv[3]); rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[4])*2654435761ULL;
  double T = atof(argv[5]); const char *pre = argc > 6 ? argv[6] : NULL;
  build(); load = calloc(N, sizeof(int)); inS = calloc(N, sizeof(int)); tabu = calloc(N, sizeof(int));
  for (int i = 0; i < s; ){ int P = rnd() % N; if (!inS[P]){ flip(P, 1); i++; } }
  clock_t t0 = clock(); int best = -1;
  while (1){
    if (!repair(T, t0)) break;
    best = s; int mx = 0; for (int l = 0; l < N; l++) if (load[l] > mx) mx = load[l];
    printf("p=%d C=%d size=%d (2p%+d) maxload=%d t=%.1fs it=%ld\n", p, C, s, s-2*p, mx, (double)(clock()-t0)/CLOCKS_PER_SEC, it); fflush(stdout);
    if (pre){ char fn[256]; snprintf(fn, sizeof fn, "%s_p%d_C%d_s%d.txt", pre, p, C, s); FILE *f = fopen(fn, "w");
      for (int P = 0; P < N; P++) if (inS[P]) fprintf(f, "%d\n", P); fclose(f); }
    /* delete cheapest point */
    int bestP = -1, bd = 1<<30; for (int P = 0; P < N; P++) if (inS[P]){ int d = dremove(P); if (d < bd){ bd = d; bestP = P; } }
    flip(bestP, 0); s--;
  }
  printf("RESULT p=%d C=%d best=%d (2p%+d)\n", p, C, best, best < 0 ? 0 : best-2*p);
  return 0;
}
