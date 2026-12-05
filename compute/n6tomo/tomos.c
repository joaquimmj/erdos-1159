/* Independent exact search for the tomography instances of tomo.py (same instance names, own enumeration).
   usage: tomos p K [first last]  -> one line per instance: name SAT|UNSAT nodes (and the set A when SAT)
   Instance: Q in A; for every direction d in T and every line L of direction d: |A cap L| = 4 if L contains a
   centre, else 1.  DPLL with exact cardinality propagation on the K*p lines; branching on a point of the most
   constrained line.  No external library. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int p, K, NP;
static int val[400], need[30][32], c1[30][32], cu[30][32], lineof[400][30];
static int dir[30][2], Q[3][2];
static int trail[400], tl; static long nodes;
static int conflict;
static void setp(int P, int v) {
  val[P] = v; trail[tl++] = P;
  for (int j = 0; j < K; j++) { int c = lineof[P][j]; cu[j][c]--; if (v) c1[j][c]++;
    if (c1[j][c] > need[j][c] || c1[j][c] + cu[j][c] < need[j][c]) conflict = 1; }
}
static void undo(int to) {
  while (tl > to) { int P = trail[--tl]; int v = val[P]; val[P] = -1;
    for (int j = 0; j < K; j++) { int c = lineof[P][j]; cu[j][c]++; if (v) c1[j][c]--; } }
}
static int propagate(void) {
  int changed = 1;
  while (changed && !conflict) { changed = 0;
    for (int j = 0; j < K && !conflict; j++) for (int c = 0; c < p && !conflict; c++) {
      if (!cu[j][c]) continue;
      int v = -1;
      if (c1[j][c] == need[j][c]) v = 0; else if (c1[j][c] + cu[j][c] == need[j][c]) v = 1;
      if (v < 0) continue;
      for (int P = 0; P < NP && !conflict; P++) if (val[P] < 0 && lineof[P][j] == c) { setp(P, v); changed = 1; }
    } }
  return !conflict;
}
static int search(void) {
  nodes++;
  if (!propagate()) return 0;
  int bj = -1, bc = -1, best = 1 << 30;
  for (int j = 0; j < K; j++) for (int c = 0; c < p; c++) if (cu[j][c] && cu[j][c] < best) { best = cu[j][c]; bj = j; bc = c; }
  if (bj < 0) return 1;   /* all points on T-lines decided: every point lies on one line per direction */
  int P = 0; while (!(val[P] < 0 && lineof[P][bj] == bc)) P++;
  for (int v = 1; v >= 0; v--) { int mark = tl; conflict = 0; setp(P, v);
    if (!conflict && search()) return 1; undo(mark); conflict = 0; }
  return 0;
}
static int solve(void) {
  NP = p * p; tl = 0; conflict = 0; nodes = 0;
  for (int j = 0; j < K; j++) for (int c = 0; c < p; c++) { c1[j][c] = 0; cu[j][c] = 0; need[j][c] = 1; }
  for (int P = 0; P < NP; P++) { int a = P / p, b = P % p; val[P] = -1;
    for (int j = 0; j < K; j++) { int c = ((dir[j][0] * b - dir[j][1] * a) % p + p) % p; lineof[P][j] = c; cu[j][c]++; } }
  for (int i = 0; i < 3; i++) { int P = Q[i][0] * p + Q[i][1]; for (int j = 0; j < K; j++) need[j][lineof[P][j]] = 4; }
  for (int i = 0; i < 3; i++) setp(Q[i][0] * p + Q[i][1], 1);
  if (conflict) return 0;
  return search();
}
static int D[40][2], ND;
static int comb[30];
static long idx; static long first = 0, last = 1L << 60;
static void run(const char *name, int fixed, int *cand, int nc, int r) {
  /* lexicographic r-subsets of cand[0..nc) */
  for (int i = 0; i < r; i++) comb[i] = i;
  long i = 0;
  while (1) {
    if (idx >= first && idx <= last) {
      for (int t = 0; t < r; t++) { dir[fixed + t][0] = D[cand[comb[t]]][0]; dir[fixed + t][1] = D[cand[comb[t]]][1]; }
      int s = solve();
      printf("%s:%ld %s %ld", name, i, s ? "SAT" : "UNSAT", nodes);
      if (s) { printf(" A="); for (int P = 0; P < NP; P++) if (val[P] == 1) printf("%d,%d;", P / p, P % p); }
      printf("\n"); fflush(stdout);
    }
    idx++; i++;
    int t = r - 1; while (t >= 0 && comb[t] == nc - r + t) t--;
    if (t < 0) break;
    comb[t]++; for (int u = t + 1; u < r; u++) comb[u] = comb[u - 1] + 1;
  }
}
int main(int argc, char **argv) {
  p = atoi(argv[1]); K = atoi(argv[2]); if (argc > 4) { first = atol(argv[3]); last = atol(argv[4]); }
  ND = 0; for (int m = 0; m < p; m++) { D[ND][0] = 1; D[ND][1] = m; ND++; } D[ND][0] = 0; D[ND][1] = 1; ND++;
  int cand[40], nc;
  /* non-collinear: Q = (0,0),(1,0),(0,1); excluded directions (1,0),(0,1),(1,p-1) */
  nc = 0; for (int i = 0; i < ND; i++) if (!((D[i][0] == 1 && (D[i][1] == 0 || D[i][1] == p - 1)) || D[i][0] == 0)) cand[nc++] = i;
  Q[0][0] = 0; Q[0][1] = 0; Q[1][0] = 1; Q[1][1] = 0; Q[2][0] = 0; Q[2][1] = 1;
  run("nc", 0, cand, nc, K);
  /* collinear: Q = (0,0),(1,0),(t,0); T contains (0,1),(1,1) */
  nc = 0; for (int i = 0; i < ND; i++) if (!((D[i][0] == 1 && (D[i][1] == 0 || D[i][1] == 1)) || D[i][0] == 0)) cand[nc++] = i;
  for (int t = 2; t < p; t++) {
    Q[2][0] = t; Q[2][1] = 0; dir[0][0] = 0; dir[0][1] = 1; dir[1][0] = 1; dir[1][1] = 1;
    char nm[32]; sprintf(nm, "col:%d", t); run(nm, 2, cand, nc, K - 2);
  }
  return 0;
}
