/* One-function local search: S = graph(f) U phi(graph(f)) U I, phi(x,y) = (x, a*y + b*x + c),
   in PG(2,p), p prime.  Asks: every line load in [1,C].  I = points at infinity (free, incl. R).
   Moves: change f(x) (moves both points of column x), toggle a point at infinity.
   Usage: ./ls1 p C a b c seed nsol maxsteps   -> prints solutions as index lists (as ls.c). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p, C, A, B, Cc;
static int f[64], infm[65], R;
static int L[64][64], Linf;
static unsigned long long rs;
static inline unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static inline int md(int a){ a %= p; return a < 0 ? a + p : a; }
static inline int lc(int l){ return (l > C ? l - C : 0) + (l == 0); }
static inline int g(int x, int y){ return md(A * y + B * x + Cc); }
static int colsz(int x){ return g(x, f[x]) == f[x] ? 1 : 2; }
static void addcol(int x, int y, int s){
  int y2 = g(x, y);
  for (int m = 0; m < p; m++){ L[m][md(y - m * x)] += s; if (y2 != y) L[m][md(y2 - m * x)] += s; }
}
static int cost_total(void){
  int c = 0;
  for (int m = 0; m < p; m++) for (int b = 0; b < p; b++) c += lc(L[m][b]);
  for (int x = 0; x < p; x++) c += lc(colsz(x) + R);
  return c + lc(Linf);
}
/* delta for changing f(x) from f[x] to y (exact, using a scratch application) */
static int delta_f(int x, int y){
  int old = f[x], d = 0;
  int o2 = g(x, old), n2 = g(x, y);
  for (int m = 0; m < p; m++){
    int mx = m * x;
    int b[4] = { md(old - mx), md(o2 - mx), md(y - mx), md(n2 - mx) };
    int s[4] = { -1, (o2 != old) ? -1 : 0, 1, (n2 != y) ? 1 : 0 };
    /* aggregate per distinct b */
    int ub[4], us[4], nu = 0;
    for (int k = 0; k < 4; k++){ if (!s[k]) continue; int j; for (j = 0; j < nu; j++) if (ub[j] == b[k]) break; if (j == nu){ ub[nu] = b[k]; us[nu] = 0; nu++; } us[j] += s[k]; }
    for (int j = 0; j < nu; j++) if (us[j]) d += lc(L[m][ub[j]] + us[j]) - lc(L[m][ub[j]]);
  }
  int v0 = (o2 == old ? 1 : 2) + R, v1 = (n2 == y ? 1 : 2) + R;
  return d + lc(v1) - lc(v0);
}
static int delta_inf(int m){
  int s = infm[m] ? -1 : 1, d = 0;
  if (m < p) for (int b = 0; b < p; b++) d += lc(L[m][b] + s) - lc(L[m][b]);
  else for (int x = 0; x < p; x++) d += lc(colsz(x) + R + s) - lc(colsz(x) + R);
  return d + lc(Linf + s) - lc(Linf);
}
static void toggle_inf(int m){
  infm[m] ^= 1; int s = infm[m] ? 1 : -1;
  if (m < p) for (int b = 0; b < p; b++) L[m][b] += s; else R ^= 1;
  Linf += s;
}
int main(int argc, char **argv){
  p = atoi(argv[1]); C = atoi(argv[2]); A = atoi(argv[3]); B = atoi(argv[4]); Cc = atoi(argv[5]);
  rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[6]) * 2654435761ULL;
  int nsol = atoi(argv[7]); long maxsteps = atol(argv[8]);
  for (int i = 0; i < 20; i++) rnd();
  int found = 0, tries = 0;
  while (found < nsol){
    tries++;
    memset(L, 0, sizeof L); memset(infm, 0, sizeof infm); Linf = 0; R = 0;
    for (int x = 0; x < p; x++){ f[x] = rnd() % p; addcol(x, f[x], 1); }
    int cost = cost_total(); long step;
    for (step = 0; step < maxsteps && cost > 0; step++){
      int vm = -1, vb = -1, nv = 0;
      for (int m = 0; m < p; m++) for (int b = 0; b < p; b++) if (lc(L[m][b])){ nv++; if (rnd() % nv == 0){ vm = m; vb = b; } }
      int bd = 1 << 30, nb = 0, bx[512], by[512];
      if (vm < 0){ /* line at infinity or vertical violated */
        for (int m = 0; m <= p; m++){ int d = delta_inf(m); if (d < bd){ bd = d; nb = 0; } if (d == bd && nb < 512){ bx[nb] = -1; by[nb] = m; nb++; } }
      } else {
        int noise = rnd() % 100 < 10;
        for (int x = 0; x < p; x++){
          int yl = md(vm * x + vb);
          int on = (f[x] == yl) || (g(x, f[x]) == yl);
          if (L[vm][vb] > C && !on) continue;
          for (int y = 0; y < p; y++){
            if (y == f[x]) continue;
            int d = noise ? (int)(rnd() % 3) - 1 : delta_f(x, y);
            if (d < bd){ bd = d; nb = 0; }
            if (d == bd && nb < 512){ bx[nb] = x; by[nb] = y; nb++; }
          }
        }
        int d = delta_inf(vm);
        if (d < bd){ bd = d; nb = 0; }
        if (d == bd && nb < 512){ bx[nb] = -1; by[nb] = vm; nb++; }
      }
      if (!nb) continue;
      int k = rnd() % nb;
      if (bx[k] < 0){ cost += delta_inf(by[k]); toggle_inf(by[k]); }
      else { int x = bx[k]; cost += delta_f(x, by[k]); addcol(x, f[x], -1); f[x] = by[k]; addcol(x, f[x], 1); }
    }
    if (getenv("DBG")) fprintf(stderr, "try %d end cost %d steps %ld Linf %d\n", tries, cost, step, Linf);
    if (cost == 0){
      if (cost_total()){ fprintf(stderr, "mismatch\n"); return 1; }
      printf("[");
      int first = 1;
      for (int x = 0; x < p; x++){
        int y1 = f[x], y2 = g(x, y1);
        if (y2 < y1){ int t = y1; y1 = y2; y2 = t; }
        printf(first ? "%d" : ",%d", x * p + y1); first = 0;
        if (y2 != y1) printf(",%d", x * p + y2);
      }
      for (int m = 0; m < p; m++) if (infm[m]) printf(",%d", p * p + m);
      if (R) printf(",%d", p * p + p);
      printf("]\n"); fflush(stdout); found++;
    }
  }
  return 0;
}
