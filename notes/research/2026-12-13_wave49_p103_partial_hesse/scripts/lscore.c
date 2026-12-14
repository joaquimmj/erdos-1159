/* Local search for a group-invariant "core": choose point orbits so that no line orbit exceeds load K
 * while as few lines as possible are empty.  cost = sum_L size_L * ( [load==0] + WO * max(0, load-K) ).
 * Output: best core with zero overload (fewest empty lines), as "BEST empties ... " and "SOL o1 o2 ...".
 * usage: lscore instance K seed maxsec
 * instance: "nP nL" / nP lines "size" / nL lines "sizeL m o1 w1 ... om wm"                         */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int nP, nL, K; static int *psz, *lsz, *lm, **lo, **lw; static int *pm, **pl, **pw;
static int *load, *x, *tabu; static unsigned long long rs;
static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
#define WO 4
static long cst(int L, int ld){ long c = 0; if (ld == 0) c += 1; if (ld > K) c += (long)WO * (ld - K); return c * lsz[L]; }
int main(int argc, char **argv){
  if (argc < 5){ fprintf(stderr, "usage\n"); return 2; }
  FILE *f = fopen(argv[1], "r"); K = atoi(argv[2]); rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[3]) * 2654435761ULL;
  double maxs = atof(argv[4]);
  if (fscanf(f, "%d %d", &nP, &nL) != 2) return 3;
  psz = malloc(nP * sizeof(int)); for (int i = 0; i < nP; i++) if (fscanf(f, "%d", &psz[i]) != 1) return 3;
  lsz = malloc(nL * sizeof(int)); lm = malloc(nL * sizeof(int)); lo = malloc(nL * sizeof(int*)); lw = malloc(nL * sizeof(int*));
  pm = calloc(nP, sizeof(int));
  for (int L = 0; L < nL; L++){
    if (fscanf(f, "%d %d", &lsz[L], &lm[L]) != 2) return 3;
    lo[L] = malloc(lm[L] * sizeof(int)); lw[L] = malloc(lm[L] * sizeof(int));
    for (int j = 0; j < lm[L]; j++){ if (fscanf(f, "%d %d", &lo[L][j], &lw[L][j]) != 2) return 3; pm[lo[L][j]]++; }
  }
  fclose(f);
  pl = malloc(nP * sizeof(int*)); pw = malloc(nP * sizeof(int*)); int *fill = calloc(nP, sizeof(int));
  for (int o = 0; o < nP; o++){ pl[o] = malloc(pm[o] * sizeof(int)); pw[o] = malloc(pm[o] * sizeof(int)); }
  for (int L = 0; L < nL; L++) for (int j = 0; j < lm[L]; j++){ int o = lo[L][j]; pl[o][fill[o]] = L; pw[o][fill[o]++] = lw[L][j]; }
  load = calloc(nL, sizeof(int)); x = calloc(nP, sizeof(int)); tabu = calloc(nP, sizeof(int));
  /* random init ~ density so that mean load ~ 2 */
  for (int o = 0; o < nP; o++) if (rnd() % 1000 < 25) { x[o] = 1; for (int j = 0; j < pm[o]; j++) load[pl[o][j]] += pw[o][j]; }
  long cost = 0; for (int L = 0; L < nL; L++) cost += cst(L, load[L]);
  long best = -1; int *bx = malloc(nP * sizeof(int)); clock_t t0 = clock(); long it = 0;
  int *viol = malloc(nL * sizeof(int));
  while (1){
    it++;
    if ((it & 255) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > maxs) break;
    /* record best zero-overload state */
    int nv = 0; long over = 0;
    if ((it & 15) == 0 || best < 0) {
      for (int L = 0; L < nL; L++){ if (load[L] > K) over++; }
      if (over == 0){ long e = 0; for (int L = 0; L < nL; L++) if (load[L] == 0) e += lsz[L];
        if (best < 0 || e < best){ best = e; memcpy(bx, x, nP * sizeof(int)); if (e == 0) break; } }
    }
    for (int L = 0; L < nL; L++) if (load[L] == 0 || load[L] > K) viol[nv++] = L;
    if (nv == 0){ best = 0; memcpy(bx, x, nP * sizeof(int)); break; }
    int L = viol[rnd() % nv]; int want = load[L] == 0 ? 1 : 0;
    int bo = -1; long bd = 0;
    for (int j = 0; j < lm[L]; j++){
      int o = lo[L][j]; if (x[o] == want) continue;
      long d = 0;
      for (int k = 0; k < pm[o]; k++){ int M = pl[o][k]; int nl = load[M] + (want ? pw[o][k] : -pw[o][k]); d += cst(M, nl) - cst(M, load[M]); }
      if (tabu[o] > it && !(cost + d < (best < 0 ? 1L<<60 : best))) continue;
      if (bo < 0 || d < bd || (d == bd && rnd() % 2)){ bo = o; bd = d; }
    }
    if (bo < 0 || rnd() % 100 < 8){ int j = rnd() % lm[L]; bo = lo[L][j]; if (x[bo] == want) continue; bd = 0;
      for (int k = 0; k < pm[bo]; k++){ int M = pl[bo][k]; int nl = load[M] + (want ? pw[bo][k] : -pw[bo][k]); bd += cst(M, nl) - cst(M, load[M]); } }
    x[bo] = want; for (int k = 0; k < pm[bo]; k++) load[pl[bo][k]] += want ? pw[bo][k] : -pw[bo][k];
    cost += bd; tabu[bo] = it + 5 + rnd() % 10;
  }
  printf("BEST empties %ld iters %ld\nSOL", best, it);
  if (best >= 0) for (int o = 0; o < nP; o++) if (bx[o]) printf(" %d", o);
  printf("\n"); return 0;
}
