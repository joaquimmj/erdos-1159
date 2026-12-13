/* ls27b: as ls27.c, but on failure also prints the final set ("NEAR s: ids") and the violated lines with their
   loads ("BAD line:load ...").
   Local search for (1..C)-sets of PG(2,q) given as an incidence file (lines.txt: N lines, each q+1 point ids).
   Fixed size s; swap moves (remove a in S, add b not in S); cost = sum over lines of [x=0] + max(0, x-C).
   Moves: pick a random violated line L; if x_L = 0 choose b on L, else choose a on L (in S); the partner is the
   best of K random candidates (ties random); Metropolis acceptance at temperature T, plus constraint weights
   (breakout): every 'bump' steps the weight of each still-violated line is increased by 1.
   Usage: ls27 lines.txt N q C s seed maxsteps restarts [initfile]
   Output: each solution as a line "SOL s: p1 p2 ...". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int N, Q1, C;
static int *L;      /* N x Q1 points of line j */
static int *PL;     /* N x Q1 lines through point i */
static int *x, *w, *inS, *ins, *pos, ns;
static unsigned long long rs;
static inline unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline int pen(int v) { return (v == 0) + (v > C ? v - C : 0); }

static long cost_total(void) { long c = 0; for (int j = 0; j < N; j++) c += (long)w[j] * pen(x[j]); return c; }

/* delta of toggling point i (add if !inS, remove if inS), given an optional other pending toggle ignored */
static long dtoggle(int i, int sgn) {
  long d = 0;
  for (int k = 0; k < Q1; k++) { int j = PL[i * Q1 + k]; d += (long)w[j] * (pen(x[j] + sgn) - pen(x[j])); }
  return d;
}
static void apply(int i, int sgn) {
  for (int k = 0; k < Q1; k++) x[PL[i * Q1 + k]] += sgn;
  if (sgn > 0) { inS[i] = 1; pos[i] = ns; ins[ns++] = i; }
  else { inS[i] = 0; int p = pos[i]; ins[p] = ins[--ns]; pos[ins[p]] = p; }
}

int main(int argc, char **argv) {
  if (argc < 9) { fprintf(stderr, "usage\n"); return 1; }
  FILE *f = fopen(argv[1], "r"); N = atoi(argv[2]); int q = atoi(argv[3]); Q1 = q + 1; C = atoi(argv[4]);
  int s = atoi(argv[5]); rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[6]) * 2654435761ULL;
  long maxsteps = atol(argv[7]); int restarts = atoi(argv[8]);
  L = malloc(sizeof(int) * N * Q1); PL = malloc(sizeof(int) * N * Q1); int *deg = calloc(N, sizeof(int));
  for (int j = 0; j < N; j++) for (int k = 0; k < Q1; k++) { int p; if (fscanf(f, "%d", &p) != 1) return 2; L[j * Q1 + k] = p; PL[p * Q1 + deg[p]++] = j; }
  fclose(f);
  x = calloc(N, sizeof(int)); w = malloc(sizeof(int) * N); inS = calloc(N, sizeof(int)); ins = malloc(sizeof(int) * N); pos = malloc(sizeof(int) * N);
  int *init = NULL, ninit = 0;
  if (argc > 9) { FILE *g = fopen(argv[9], "r"); init = malloc(sizeof(int) * N); while (fscanf(g, "%d", &init[ninit]) == 1) ninit++; fclose(g); }
  int *viol = malloc(sizeof(int) * N);
  for (int r = 0; r < restarts; r++) {
    memset(x, 0, sizeof(int) * N); memset(inS, 0, sizeof(int) * N); ns = 0;
    for (int j = 0; j < N; j++) w[j] = 1;
    if (init) {
      for (int k = 0; k < ninit; k++) if (!inS[init[k]]) apply(init[k], 1);
      /* perturb: remove/add random points to reach size s with some noise */
      int noise = 4 + (int)(rnd() % 12);
      for (int k = 0; k < noise && ns > 0; k++) apply(ins[rnd() % ns], -1);
    }
    while (ns < s) { int i = rnd() % N; if (!inS[i]) apply(i, 1); }
    while (ns > s) apply(ins[rnd() % ns], -1);
    double T = 0.6; long step;
    for (step = 0; step < maxsteps; step++) {
      int nv = 0; for (int j = 0; j < N; j++) if (pen(x[j])) viol[nv++] = j;
      if (nv == 0) {
        printf("SOL %d:", ns); for (int k = 0; k < ns; k++) printf(" %d", ins[k]); printf("\n"); fflush(stdout); break;
      }
      int j = viol[rnd() % nv];
      int a, b;
      long best = 1L << 60; int ba = -1, bb = -1;
      if (x[j] == 0) {
        for (int t = 0; t < 6; t++) {
          b = L[j * Q1 + rnd() % Q1];
          long db = dtoggle(b, 1);
          for (int u = 0; u < 4; u++) {
            a = ins[rnd() % ns];
            long d = db + dtoggle(a, -1);
            /* correction for lines through both a and b */
            for (int k = 0; k < Q1; k++) { int jj = PL[a * Q1 + k]; for (int m = 0; m < Q1; m++) if (PL[b * Q1 + m] == jj) {
                d += (long)w[jj] * (pen(x[jj]) - pen(x[jj] + 1) - pen(x[jj] - 1) + pen(x[jj])); } }
            if (d < best || (d == best && (rnd() & 1))) { best = d; ba = a; bb = b; }
          }
        }
      } else {
        for (int t = 0; t < 6; t++) {
          int c; do { c = L[j * Q1 + rnd() % Q1]; } while (!inS[c]);
          a = c; long da = dtoggle(a, -1);
          for (int u = 0; u < 4; u++) {
            do { b = rnd() % N; } while (inS[b]);
            long d = da + dtoggle(b, 1);
            for (int k = 0; k < Q1; k++) { int jj = PL[a * Q1 + k]; for (int m = 0; m < Q1; m++) if (PL[b * Q1 + m] == jj) {
                d += (long)w[jj] * (pen(x[jj]) - pen(x[jj] + 1) - pen(x[jj] - 1) + pen(x[jj])); } }
            if (d < best || (d == best && (rnd() & 1))) { best = d; ba = a; bb = b; }
          }
        }
      }
      if (best <= 0 || (double)(rnd() % 1000000) / 1e6 < exp(-best / T)) { apply(ba, -1); apply(bb, 1); }
      if (step % 2000 == 1999) { for (int k = 0; k < nv; k++) w[viol[k]]++; }
    }
    if (step >= maxsteps) {
      int nv = 0; for (int j = 0; j < N; j++) if (pen(x[j])) nv++;
      printf("FAIL restart %d violated %d\n", r, nv);
      printf("NEAR %d:", ns); for (int k = 0; k < ns; k++) printf(" %d", ins[k]); printf("\n");
      printf("BAD"); for (int j = 0; j < N; j++) if (pen(x[j])) printf(" %d:%d", j, x[j]); printf("\n"); fflush(stdout);
    }
  }
  return 0;
}
