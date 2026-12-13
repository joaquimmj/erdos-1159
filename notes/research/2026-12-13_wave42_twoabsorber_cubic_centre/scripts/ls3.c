// Min-conflicts / tabu local search for (1..C)-blocking sets in PG(2,q), q = p prime or q in {9, 27, 81}.
// Shapes (mode):
//   0  CUBIC : S = graph(x^3) (fixed) U graph(g1) U graph(g2) U I,  g_i(x) in F_q or bottom, I subset of l_inf
//   1  FREE3 : S = graph(f) U graph(g1) U graph(g2) U I, all three free (each value in F_q or bottom)
//   2  UNRES : arbitrary S with |S| <= 3q + C + 1 (no column structure)
//   3  RANDF : like CUBIC but the fixed function is a uniformly random function F_q -> F_q (seeded)
//   4  CUBICB: like CUBIC with f = b x^3 + x (q = 27: additive non-Frobenius cubic); for primes same as CUBIC up to affinity
// Coordinates: affine point (x,y) -> x*q+y; slope point (m) -> q*q+m; V=(0:1:0) -> q*q+q.
// Lines: y = m x + b -> m*q+b; x = c -> q*q+c; l_inf -> q*q+q.
// usage: ls3 q mode C seconds seed [outfile]
// prints one line: q mode C seed solved best_cost best_nviol size time flips
// compile: cc -O2 -o ls3 ls3.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXQ 82
#define MAXN (MAXQ*MAXQ+MAXQ+1)
int q, mode, C, N;
int ADD[MAXQ][MAXQ], MUL[MAXQ][MAXQ], NEG[MAXQ];
int thr[MAXN][MAXQ + 1];       // lines through point
int onl[MAXN][MAXQ + 1];       // points on line
int load[MAXN], mult[MAXN];
int viol[MAXN], vpos[MAXN], nv = 0;
// slots
#define MAXS (4 * MAXQ + MAXQ + 8 + 3 * MAXQ + 16)
int ns, sval[MAXS], scol[MAXS];   // scol: column x (>=0), -2 = toggle slot for infinity point, -3 = free (any point)
int stog[MAXS];                   // for toggle slots: the point
long tabu_until[MAXS];
int colslots[MAXQ][3], ncs[MAXQ];
int ptslot_inf[MAXN];
int fixedf[MAXQ];
static unsigned long long rs;
static inline unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static inline int pen(int c) { return c < 1 ? 1 - c : (c > C ? (c - C) * (c - C + 1) / 2 : 0); }  // overload penalty 1,3,6,.. (prevents full-line collapse)

void build_field(void) {
  int p = q, r = 1;
  if (q == 9 || q == 27 || q == 81) { p = 3; r = (q == 9) ? 2 : (q == 27 ? 3 : 4); }
  if (r == 1) {
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { ADD[a][b] = (a + b) % q; MUL[a][b] = (a * b) % q; }
  } else {
    // GF(3^r) as polynomials mod an irreducible: r=2: x^2+1 ; r=3: x^3+2x+1 (x^3 = x + 2) ; r=4: x^4+x+2 (x^4 = 2x + 1)
    int red[5] = {0};  // x^r = sum red[i] x^i
    if (r == 2) { red[0] = 2; red[1] = 0; }        // x^2 = -1
    if (r == 3) { red[0] = 2; red[1] = 1; red[2] = 0; } // x^3 = x + 2  (x^3 - x - 2 = x^3+2x+1)
    if (r == 4) { red[0] = 1; red[1] = 2; }        // x^4 = 2x + 1 (x^4+x+2)
    int dig[MAXQ][4];
    for (int a = 0; a < q; a++) { int t = a; for (int i = 0; i < r; i++) { dig[a][i] = t % 3; t /= 3; } }
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
      int s = 0, pw = 1;
      for (int i = 0; i < r; i++) { s += ((dig[a][i] + dig[b][i]) % 3) * pw; pw *= 3; }
      ADD[a][b] = s;
      int prod[8] = {0};
      for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) prod[i + j] = (prod[i + j] + dig[a][i] * dig[b][j]) % 3;
      for (int k = 2 * r - 2; k >= r; k--) { int c = prod[k]; prod[k] = 0; for (int i = 0; i < r; i++) prod[k - r + i] = (prod[k - r + i] + c * red[i]) % 3; }
      s = 0; pw = 1;
      for (int i = 0; i < r; i++) { s += prod[i] * pw; pw *= 3; }
      MUL[a][b] = s;
    }
  }
  for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) if (ADD[a][b] == 0) NEG[a] = b;
}

void build_geom(void) {
  N = q * q + q + 1;
  int cntl[MAXN]; memset(cntl, 0, sizeof cntl);
  int cntp[MAXN]; memset(cntp, 0, sizeof cntp);
  for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) {
    int P = x * q + y;
    for (int m = 0; m < q; m++) { int b = ADD[y][NEG[MUL[m][x]]]; int L = m * q + b; thr[P][cntp[P]++] = L; onl[L][cntl[L]++] = P; }
    int L = q * q + x; thr[P][cntp[P]++] = L; onl[L][cntl[L]++] = P;
  }
  for (int m = 0; m < q; m++) {
    int P = q * q + m;
    for (int b = 0; b < q; b++) { int L = m * q + b; thr[P][cntp[P]++] = L; onl[L][cntl[L]++] = P; }
    int L = q * q + q; thr[P][cntp[P]++] = L; onl[L][cntl[L]++] = P;
  }
  int V = q * q + q;
  for (int c = 0; c < q; c++) { int L = q * q + c; thr[V][cntp[V]++] = L; onl[L][cntl[L]++] = V; }
  { int L = q * q + q; thr[V][cntp[V]++] = L; onl[L][cntl[L]++] = V; }
  for (int i = 0; i < N; i++) if (cntp[i] != q + 1 || cntl[i] != q + 1) { fprintf(stderr, "geom error\n"); exit(1); }
}

void setv(int l) {
  int bad = pen(load[l]) > 0;
  if (bad && vpos[l] < 0) { vpos[l] = nv; viol[nv++] = l; }
  if (!bad && vpos[l] >= 0) { int k = vpos[l]; viol[k] = viol[--nv]; vpos[viol[k]] = k; vpos[l] = -1; }
}
long cost = 0; int size = 0;
void addp(int P) {
  if (mult[P]++ > 0) return;
  size++;
  for (int j = 0; j <= q; j++) { int l = thr[P][j]; cost += pen(load[l] + 1) - pen(load[l]); load[l]++; setv(l); }
}
void remp(int P) {
  if (--mult[P] > 0) return;
  size--;
  for (int j = 0; j <= q; j++) { int l = thr[P][j]; cost += pen(load[l] - 1) - pen(load[l]); load[l]--; setv(l); }
}
int dadd(int P) { if (mult[P] > 0) return 0; int d = 0; for (int j = 0; j <= q; j++) { int c = load[thr[P][j]]; d += pen(c + 1) - pen(c); } return d; }
int dremv(int P) { if (mult[P] > 1) return 0; int d = 0; for (int j = 0; j <= q; j++) { int c = load[thr[P][j]]; d += pen(c - 1) - pen(c); } return d; }
void setslot(int s, int v) { if (sval[s] >= 0) remp(sval[s]); sval[s] = v; if (v >= 0) addp(v); }

int main(int argc, char **argv) {
  if (argc < 6) { fprintf(stderr, "usage\n"); return 1; }
  q = atoi(argv[1]); mode = atoi(argv[2]); C = atoi(argv[3]);
  double secs = atof(argv[4]); long seed = atol(argv[5]);
  rs = seed * 2654435761ULL + 88172645463325252ULL; for (int i = 0; i < 10; i++) rnd();
  build_field(); build_geom();
  for (int l = 0; l < N; l++) vpos[l] = -1;
  for (int l = 0; l < N; l++) setv(l);
  cost = N;  // all lines empty: pen(0)=1 each
  int capsize = argc > 9 ? atoi(argv[9]) : 3 * q + C + 1;  // optional size cap override (UNRES only)
  ns = 0;
  if (mode == 2) {
    for (int i = 0; i < capsize; i++) { scol[ns] = -3; sval[ns] = -1; ns++; }
    // random start: random points
    for (int s = 0; s < ns; s++) setslot(s, rnd() % N);
  } else {
    if (mode == 0 || mode == 3 || mode == 4) {
      int bcoef = (q == 27) ? 2 : 1;  // arbitrary
      for (int x = 0; x < q; x++) {
        int x3 = MUL[MUL[x][x]][x];
        if (mode == 0) fixedf[x] = x3;
        else if (mode == 3) fixedf[x] = rnd() % q;
        else fixedf[x] = ADD[MUL[bcoef][x3]][x];
        addp(x * q + fixedf[x]);
      }
    }
    int per = (mode == 1) ? 3 : 2;
    for (int x = 0; x < q; x++) { ncs[x] = 0; for (int k = 0; k < per; k++) { scol[ns] = x; sval[ns] = -1; colslots[x][ncs[x]++] = ns; ns++; } }
    for (int i = 0; i <= q; i++) { int P = q * q + i; scol[ns] = -2; stog[ns] = P; sval[ns] = -1; ptslot_inf[P] = ns; ns++; }
    // random start
    for (int x = 0; x < q; x++) for (int k = 0; k < ncs[x]; k++) setslot(colslots[x][k], x * q + rnd() % q);
    for (int i = 0; i < 3; i++) { int s = ns - 1 - (int)(rnd() % (q + 1)); if (sval[s] < 0) setslot(s, stog[s]); }
  }
  clock_t t0 = clock();
  long it = 0, best = cost; int bestnv = nv, bestsize = size;
  int *bestval = malloc(sizeof(int) * ns); memcpy(bestval, sval, sizeof(int) * ns);
  double noise = argc > 7 ? atof(argv[7]) : 0.05; int tenure = argc > 8 ? atoi(argv[8]) : 10;
  // candidate arrays
  static int cs[4 * MAXQ * MAXQ], cv[4 * MAXQ * MAXQ], cd[4 * MAXQ * MAXQ];
  while (nv > 0) {
    if ((it & 255) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > secs) break;
    it++;
    int l = viol[rnd() % nv];
    int nc = 0;
    if (load[l] < 1) {
      for (int j = 0; j <= q; j++) {
        int P = onl[l][j];
        if (mode == 2) {
          // add P into an empty slot, or swap with the cheapest removal
          int empty = -1;
          for (int s = 0; s < ns; s++) if (sval[s] < 0) { empty = s; break; }
          if (empty >= 0) { cs[nc] = empty; cv[nc] = P; cd[nc] = dadd(P); nc++; }
          else {
            // tentatively add, pick best removal (exact)
            addp(P); long c0 = cost;
            int bs = -1, bd = 1 << 30;
            for (int s = 0; s < ns; s++) { if (tabu_until[s] > it) continue; int d = dremv(sval[s]); if (d < bd || (d == bd && (rnd() & 1))) { bd = d; bs = s; } }
            remp(P);
            if (bs >= 0) { cs[nc] = bs; cv[nc] = P; cd[nc] = (int)(c0 - cost) + bd; nc++; }
          }
        } else if (P >= q * q) {
          int s = ptslot_inf[P]; cs[nc] = s; cv[nc] = P; cd[nc] = dadd(P); nc++;
        } else {
          int x = P / q;
          for (int k = 0; k < ncs[x]; k++) {
            int s = colslots[x][k], old = sval[s];
            if (old >= 0) remp(old);
            long c0 = cost; int d = dadd(P);
            if (old >= 0) addp(old);
            cs[nc] = s; cv[nc] = P; cd[nc] = (int)(c0 - cost) + d; nc++;
          }
        }
      }
    } else {
      // overloaded: move a point held by a slot on l
      for (int s = 0; s < ns; s++) {
        int P = sval[s]; if (P < 0) continue;
        // is P on l?
        int on = 0; for (int j = 0; j <= q; j++) if (thr[P][j] == l) { on = 1; break; }
        if (!on) continue;
        if (scol[s] == -3 || scol[s] == -2) { cs[nc] = s; cv[nc] = -1; cd[nc] = dremv(P); nc++; }
        else {
          int x = scol[s];
          long cb = cost; remp(P); int dr = (int)(cost - cb);
          cs[nc] = s; cv[nc] = -1; cd[nc] = dr; nc++;
          for (int y = 0; y < q; y++) { int R = x * q + y; if (R == P) continue; cs[nc] = s; cv[nc] = R; cd[nc] = dr + dadd(R); nc++; }
          addp(P);
        }
      }
    }
    if (nc == 0) continue;
    int pick = -1;
    if ((rnd() % 1000) < noise * 1000) pick = rnd() % nc;
    else {
      int bd = 1 << 30, ties = 0;
      for (int i = 0; i < nc; i++) {
        int tabu = tabu_until[cs[i]] > it && cost + cd[i] >= best;
        if (tabu) continue;
        if (cd[i] < bd) { bd = cd[i]; pick = i; ties = 1; }
        else if (cd[i] == bd && (rnd() % (++ties)) == 0) pick = i;
      }
      if (pick < 0) pick = rnd() % nc;
    }
    setslot(cs[pick], cv[pick]);
    tabu_until[cs[pick]] = it + tenure + (rnd() % 5);
    if (cost < best) { best = cost; bestnv = nv; bestsize = size; memcpy(bestval, sval, sizeof(int) * ns); }
  }
  double t = (double)(clock() - t0) / CLOCKS_PER_SEC;
  int solved = (best == 0);
  // independent verification of the best state
  for (int s = 0; s < ns; s++) if (sval[s] != bestval[s]) setslot(s, bestval[s]);
  int chk = 0, ld[MAXN]; memset(ld, 0, sizeof ld); int inS[MAXN]; memset(inS, 0, sizeof inS);
  for (int s = 0; s < ns; s++) if (sval[s] >= 0) inS[sval[s]] = 1;
  if (mode == 0 || mode == 3 || mode == 4) for (int x = 0; x < q; x++) inS[x * q + fixedf[x]] = 1;
  int sz = 0; for (int P = 0; P < N; P++) if (inS[P]) { sz++; for (int j = 0; j <= q; j++) ld[thr[P][j]]++; }
  int maxl = 0, minl = 1 << 30; for (int L = 0; L < N; L++) { chk += pen(ld[L]); if (ld[L] > maxl) maxl = ld[L]; if (ld[L] < minl) minl = ld[L]; }
  if (chk != best || sz != bestsize) { fprintf(stderr, "VERIFY MISMATCH chk=%d best=%ld sz=%d\n", chk, best, sz); }
  printf("%d %d %d %ld %d %ld %d %d %.2f %ld %d %d\n", q, mode, C, seed, solved, best, bestnv, sz, t, it, minl, maxl);
  if (argc > 6 && solved) {
    FILE *fo = fopen(argv[6], "a");
    fprintf(fo, "q=%d mode=%d C=%d seed=%ld size=%d pts:", q, mode, C, seed, sz);
    for (int P = 0; P < N; P++) if (inS[P]) fprintf(fo, " %d", P);
    fprintf(fo, "\n"); fclose(fo);
  }
  return 0;
}
