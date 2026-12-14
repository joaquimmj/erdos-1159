/* Local search for two-graph cap-C blocking sets in PG(2,p), p prime.
   Shape: every affine vertical line x=c has 1 or 2 points of S; points at infinity free.
   Cost = sum over lines of max(0, load-C) + [load==0].  Min-conflicts with noise and tabu.
   Each solution is printed as a list of point indices:
     affine (x,y) -> x*p+y, (1:m:0) -> p*p+m, (0:1:0) -> p*p+p.
   Usage: ./ls p C seed nsol maxsteps_per_try   (each try starts from a fresh random set) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int p, C;
static int NOISE = 100;
static int a1[64], a2[64];          /* column contents; a2 = -1 if absent */
static int infm[64], R;             /* points at infinity */
static int L[64][64];               /* L[m][b] = load of y = m x + b (incl. (1:m:0)) */
static int Linf;
static unsigned long long rs;
static inline unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static inline int md(int a){ a %= p; return a < 0 ? a + p : a; }
static inline int lc(int l){ return (l > C ? l - C : 0) + (l == 0); }

static void addpt(int x, int y, int s){ for (int m = 0; m < p; m++) L[m][md(y - m * x)] += s; }

static int cost_total(void){
  int c = 0;
  for (int m = 0; m < p; m++) for (int b = 0; b < p; b++) c += lc(L[m][b]);
  for (int x = 0; x < p; x++){ int v = 1 + (a2[x] >= 0) + R; c += lc(v); }
  c += lc(Linf);
  return c;
}
/* delta of moving affine point (x,y)->(x,y2); y2 = -1 means removal, y = -1 means addition */
static int delta_move(int x, int y, int y2){
  int d = 0;
  for (int m = 0; m < p; m++){
    int mx = m * x;
    if (y >= 0 && y2 >= 0){
      int b = md(y - mx), b2 = md(y2 - mx);
      d += lc(L[m][b] - 1) - lc(L[m][b]) + lc(L[m][b2] + 1) - lc(L[m][b2]);
    } else if (y >= 0){ int b = md(y - mx); d += lc(L[m][b] - 1) - lc(L[m][b]); }
    else { int b2 = md(y2 - mx); d += lc(L[m][b2] + 1) - lc(L[m][b2]); }
  }
  /* vertical line load change on add/remove */
  if (y < 0 || y2 < 0){
    int v = 1 + (a2[x] >= 0) + R, v2 = v + (y < 0 ? 1 : -1);
    d += lc(v2) - lc(v);
  }
  return d;
}
static int delta_inf(int m){
  int s = infm[m] ? -1 : 1, d = 0;
  for (int b = 0; b < p; b++) d += lc(L[m][b] + s) - lc(L[m][b]);
  d += lc(Linf + s) - lc(Linf);
  return d;
}

int main(int argc, char **argv){
  p = atoi(argv[1]); C = atoi(argv[2]); rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[3]) * 2654435761ULL;
  int nsol = atoi(argv[4]); long maxsteps = atol(argv[5]);
  if (argc > 6) NOISE = atoi(argv[6]);
  for (int i = 0; i < 20; i++) rnd();
  int found = 0;
  while (found < nsol){
    memset(L, 0, sizeof L); Linf = 0; R = 0;
    for (int x = 0; x < p; x++){
      a1[x] = rnd() % p; a2[x] = -1;
      if (rnd() % 2){ do a2[x] = rnd() % p; while (a2[x] == a1[x]); }
      addpt(x, a1[x], 1); if (a2[x] >= 0) addpt(x, a2[x], 1);
    }
    for (int m = 0; m < p; m++){ infm[m] = 0; }
    int cost = cost_total();
    long step;
    for (step = 0; step < maxsteps && cost > 0; step++){
      if (getenv("DBG") && step % 20000 == 0) fprintf(stderr, "step %ld cost %d\n", step, cost);
      /* pick a random violated line */
      int vm = -1, vb = -1, nv = 0;
      for (int m = 0; m < p; m++) for (int b = 0; b < p; b++) if (lc(L[m][b])){ nv++; if (rnd() % nv == 0){ vm = m; vb = b; } }
      if (vm < 0 && !lc(Linf)){ int ct = cost_total(); if (getenv("DBG")) fprintf(stderr, "drift cost %d true %d\n", cost, ct); cost = ct; continue; }
      if (vm < 0){ /* only the line at infinity is violated: best toggle among (1:m:0) and R */
        int bd = 1 << 30, bm = -1;
        for (int m = 0; m <= p; m++){
          int d;
          if (m < p) d = delta_inf(m);
          else { int s = R ? -1 : 1; d = lc(Linf + s) - lc(Linf); for (int x = 0; x < p; x++){ int v = 1 + (a2[x] >= 0) + R; d += lc(v + s) - lc(v); } }
          if (d < bd || (d == bd && rnd() % 2)){ bd = d; bm = m; }
        }
        if (bm < p){ cost += delta_inf(bm); infm[bm] ^= 1; int s = infm[bm] ? 1 : -1; for (int b = 0; b < p; b++) L[bm][b] += s; Linf += s; }
        else { cost += bd; R ^= 1; Linf += R ? 1 : -1; }
        continue;
      }
      int over = L[vm][vb] > C;
      /* candidate moves: (type,x,which,y2) ; type 0 move/remove/add affine, 1 toggle inf */
      int bestd = 1 << 30, nb = 0, bx[256], bw[256], by[256], bt[256];
      int nall = 0, rx = 0, rw = 0, ry = 0, rt = 0, rd = 0;
      int noise = (rnd() % 1000) < NOISE;
      for (int x = 0; x < p; x++){
        int yl = md(vm * x + vb);
        if (over){
          int w = (a1[x] == yl) ? 1 : (a2[x] == yl ? 2 : 0);
          if (!w) continue;
          for (int k = 0; k < 3; k++){
            int y2 = (k == 0) ? -1 : (int)(rnd() % p);
            if (y2 == a1[x] || y2 == a2[x]) continue;
            if (y2 == -1 && a2[x] < 0) continue; /* cannot empty column */
            int d = delta_move(x, yl, y2);
            nall++; if (rnd() % nall == 0){ rt = 0; rx = x; rw = w; ry = y2; rd = d; }
            if (d < bestd){ bestd = d; nb = 0; }
            if (d == bestd && nb < 256){ bt[nb] = 0; bx[nb] = x; bw[nb] = w; by[nb] = y2; nb++; }
          }
        } else {
          /* add yl to column x, or move a1/a2 to yl */
          for (int w = 0; w < 3; w++){
            int y;
            if (w == 0){ if (a2[x] >= 0) continue; y = -1; }
            else if (w == 1) y = a1[x]; else { if (a2[x] < 0) continue; y = a2[x]; }
            int d = delta_move(x, y, yl);
            nall++; if (rnd() % nall == 0){ rt = 0; rx = x; rw = w; ry = yl; rd = d; }
            if (d < bestd){ bestd = d; nb = 0; }
            if (d == bestd && nb < 256){ bt[nb] = 0; bx[nb] = x; bw[nb] = w; by[nb] = yl; nb++; }
          }
        }
      }
      { int d = delta_inf(vm); if (over ? infm[vm] : !infm[vm]){ if (d < bestd){ bestd = d; nb = 0; } if (d == bestd && nb < 256){ bt[nb] = 1; bx[nb] = vm; nb++; } } }
      if (nb == 0) continue;
      int k = rnd() % nb;
      if (noise && nall && bestd >= 0){ k = 0; bt[0] = rt; bx[0] = rx; bw[0] = rw; by[0] = ry; (void)rd; }
      if (bt[k] == 1){
        int m = bx[k]; cost += delta_inf(m); infm[m] ^= 1; int s = infm[m] ? 1 : -1;
        for (int b = 0; b < p; b++) L[m][b] += s; Linf += s;
      } else {
        int x = bx[k], w = bw[k], y2 = by[k];
        if (over){
          int y = (w == 1) ? a1[x] : a2[x];
          cost += delta_move(x, y, y2);
          addpt(x, y, -1);
          if (y2 >= 0){ addpt(x, y2, 1); if (w == 1) a1[x] = y2; else a2[x] = y2; }
          else { if (w == 1){ a1[x] = a2[x]; } a2[x] = -1; }
        } else {
          int y = (w == 0) ? -1 : (w == 1 ? a1[x] : a2[x]);
          cost += delta_move(x, y, y2);
          if (y >= 0) addpt(x, y, -1);
          addpt(x, y2, 1);
          if (w == 0) a2[x] = y2; else if (w == 1) a1[x] = y2; else a2[x] = y2;
        }
      }
    }
    if (getenv("DBG")){ fprintf(stderr, "try end cost %d true %d steps %ld Linf %d R %d viol:", cost, cost_total(), step, Linf, R);
      for (int m = 0; m < p; m++) for (int b = 0; b < p; b++) if (lc(L[m][b])) fprintf(stderr, " (%d,%d):%d", m, b, L[m][b]); fprintf(stderr, "\n"); }
    if (cost == 0){
      if (cost_total() != 0){ fprintf(stderr, "cost mismatch\n"); return 1; }
      printf("[");
      int first = 1;
      for (int x = 0; x < p; x++){
        int ys[2] = {a1[x], a2[x]};
        if (ys[1] >= 0 && ys[1] < ys[0]){ int t = ys[0]; ys[0] = ys[1]; ys[1] = t; }
        for (int j = 0; j < 2; j++) if (ys[j] >= 0){ printf(first ? "%d" : ",%d", x * p + ys[j]); first = 0; }
      }
      for (int m = 0; m < p; m++) if (infm[m]) printf(",%d", p * p + m);
      if (R) printf(",%d", p * p + p);
      printf("]\n"); fflush(stdout);
      found++;
    }
  }
  return 0;
}
