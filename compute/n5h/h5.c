/* n = 5 triple directions, general H (any number d of centres).  Frame: l = line at infinity, triple slopes
   T = {0, 1, m3, m4, m5} (2 <= m3 < m4 < m5 <= 12), e1 == 0 (translation), scalar normalisation of R0.
   H(X,Y) = X^3 + e2(Y) X - e3(Y), deg e2 <= 2, deg e3 <= 3; at each m in T, H(X,m) has 3 distinct roots in GF(13)
   = the intercepts of the three 4-lines y = m x + c.  For each such H: tomography search (DPLL) for A with
   |A cap (y = mx + c)| = 4 if H(c,m) = 0 else 1, for all m in T.
   output: summary counts; each SAT instance printed with all its solutions (ALLSOL). */
#include <stdio.h>
#include <stdlib.h>
#define p 13
static int K = 5, NP = p * p;
static int val[169], need[5][13], c1[5][13], cu[5][13], lineof[169][5];
static int trail[169], tl, conflict; static long nodes, nsol; static int maxsol = 1000;
static int slope[5];
static void setp(int P, int v) { val[P] = v; trail[tl++] = P;
  for (int j = 0; j < K; j++) { int c = lineof[P][j]; cu[j][c]--; if (v) c1[j][c]++;
    if (c1[j][c] > need[j][c] || c1[j][c] + cu[j][c] < need[j][c]) conflict = 1; } }
static void undo(int to) { while (tl > to) { int P = trail[--tl]; int v = val[P]; val[P] = -1;
    for (int j = 0; j < K; j++) { int c = lineof[P][j]; cu[j][c]++; if (v) c1[j][c]--; } } }
static int propagate(void) { int changed = 1;
  while (changed && !conflict) { changed = 0;
    for (int j = 0; j < K && !conflict; j++) for (int c = 0; c < p && !conflict; c++) {
      if (!cu[j][c]) continue; int v = -1;
      if (c1[j][c] == need[j][c]) v = 0; else if (c1[j][c] + cu[j][c] == need[j][c]) v = 1;
      if (v < 0) continue;
      for (int P = 0; P < NP && !conflict; P++) if (val[P] < 0 && lineof[P][j] == c) { setp(P, v); changed = 1; } } }
  return !conflict; }
static FILE *out; static char tag[200];
static void search(void) { nodes++;
  if (!propagate()) return;
  int bj = -1, bc = -1, best = 1 << 30;
  for (int j = 0; j < K; j++) for (int c = 0; c < p; c++) if (cu[j][c] && cu[j][c] < best) { best = cu[j][c]; bj = j; bc = c; }
  if (bj < 0) { nsol++; if (nsol <= maxsol) { fprintf(out, "SOL %s ", tag); for (int P = 0; P < NP; P++) if (val[P] == 1) fprintf(out, "%d,%d;", P / p, P % p); fprintf(out, "\n"); } return; }
  int P = 0; while (!(val[P] < 0 && lineof[P][bj] == bc)) P++;
  for (int v = 1; v >= 0; v--) { int mark = tl; conflict = 0; setp(P, v); if (!conflict) search(); undo(mark); conflict = 0; }
}
static long solve(int R[5][3]) {
  tl = 0; conflict = 0; nodes = 0; nsol = 0;
  for (int j = 0; j < K; j++) for (int c = 0; c < p; c++) { c1[j][c] = 0; cu[j][c] = 0; need[j][c] = 1; }
  for (int j = 0; j < K; j++) for (int i = 0; i < 3; i++) need[j][R[j][i]] = 4;
  for (int P = 0; P < NP; P++) { int a = P / p, b = P % p; val[P] = -1;
    for (int j = 0; j < K; j++) { int c = ((b - slope[j] * a) % p + p) % p; lineof[P][j] = c; cu[j][c]++; } }
  search(); return nsol;
}
static int md(long x) { return (int)(((x % p) + p) % p); }
static int inv(int x) { for (int y = 1; y < p; y++) if (x * y % p == 1) return y; return 0; }
static int nr[13][13], rt[13][13][3];   /* roots of X^3 + a X - b */
int main(int argc, char **argv) {
  out = stdout; if (getenv("MAXSOL")) maxsol = atoi(getenv("MAXSOL"));
  for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) { nr[a][b] = 0;
    for (int x = 0; x < p; x++) if (md(x * x * x + a * x - b) == 0) { if (nr[a][b] < 3) rt[a][b][nr[a][b]] = x; nr[a][b]++; } }
  /* zero-sum 3-subsets */
  int Z[40][3], nz = 0;
  for (int x = 0; x < p; x++) for (int y = x + 1; y < p; y++) for (int z = y + 1; z < p; z++) if ((x + y + z) % p == 0) { Z[nz][0] = x; Z[nz][1] = y; Z[nz][2] = z; nz++; }
  long ncand = 0, nsat = 0, ntot = 0; int m3lo = 2, m3hi = 12;
  if (argc > 2) { m3lo = atoi(argv[1]); m3hi = atoi(argv[2]); }
  for (int m3 = m3lo; m3 <= m3hi; m3++) for (int m4 = m3 + 1; m4 < p; m4++) for (int m5 = m4 + 1; m5 < p; m5++) {
    int ms[3] = {0, 1, m3};
    long cnt = 0, sat = 0;
    for (int i0 = 0; i0 < nz; i0++) {
      /* scalar normalisation: keep R0 only if minimal among its multiples (sorted tuples) */
      int keep = 1;
      for (int al = 2; al < p && keep; al++) { int s[3]; for (int k = 0; k < 3; k++) s[k] = Z[i0][k] * al % p;
        for (int u = 0; u < 3; u++) for (int v = u + 1; v < 3; v++) if (s[v] < s[u]) { int t = s[u]; s[u] = s[v]; s[v] = t; }
        if (s[0] < Z[i0][0] || (s[0] == Z[i0][0] && (s[1] < Z[i0][1] || (s[1] == Z[i0][1] && s[2] < Z[i0][2])))) keep = 0; }
      if (!keep) continue;
      for (int i1 = 0; i1 < nz; i1++) for (int i3 = 0; i3 < nz; i3++) {
        int *Rs[3] = {Z[i0], Z[i1], Z[i3]}; int E2[3], E3[3];
        for (int k = 0; k < 3; k++) { int *r = Rs[k]; E2[k] = md(r[0]*r[1] + r[0]*r[2] + r[1]*r[2]); E3[k] = md(r[0]*r[1]*r[2]); }
        /* Lagrange through ms: value at y */
        int ev2[2], ev3b[2], w[2]; int my[2] = {m4, m5};
        for (int q = 0; q < 2; q++) { int y = my[q]; long s2 = 0, s3 = 0;
          for (int k = 0; k < 3; k++) { long num = 1, den = 1;
            for (int k2 = 0; k2 < 3; k2++) if (k2 != k) { num = num * md(y - ms[k2]) % p; den = den * md(ms[k] - ms[k2]) % p; }
            long L = num * inv((int)den) % p; s2 += L * E2[k]; s3 += L * E3[k]; }
          ev2[q] = md(s2); ev3b[q] = md(s3); w[q] = md((long)y * (y - 1) * (y - m3)); }
        if (nr[ev2[0]][0] < 0) continue;
        for (int t = 0; t < p; t++) {
          int e3a = md(ev3b[0] + t * w[0]), e3b = md(ev3b[1] + t * w[1]);
          if (nr[ev2[0]][e3a] != 3 || nr[ev2[1]][e3b] != 3) continue;
          int R[5][3]; for (int k = 0; k < 3; k++) { R[0][k] = Z[i0][k]; R[1][k] = Z[i1][k]; R[2][k] = Z[i3][k]; R[3][k] = rt[ev2[0]][e3a][k]; R[4][k] = rt[ev2[1]][e3b][k]; }
          slope[0] = 0; slope[1] = 1; slope[2] = m3; slope[3] = m4; slope[4] = m5;
          sprintf(tag, "T=0,1,%d,%d,%d R=%d,%d,%d/%d,%d,%d/%d,%d,%d/%d,%d,%d/%d,%d,%d", m3, m4, m5,
            R[0][0],R[0][1],R[0][2],R[1][0],R[1][1],R[1][2],R[2][0],R[2][1],R[2][2],R[3][0],R[3][1],R[3][2],R[4][0],R[4][1],R[4][2]);
          cnt++; if (getenv("LIST")) { printf("CAND %s\n", tag); continue; } long ns = solve(R); if (ns) { sat++; printf("INST %s nsol %ld\n", tag, ns); }
        }
      }
    }
    ncand += cnt; nsat += sat;
    fprintf(stderr, "T=0,1,%d,%d,%d: %ld H-candidates, %ld with tomography solutions\n", m3, m4, m5, cnt, sat);
  }
  printf("TOTAL %ld H-candidates, %ld with tomography solutions\n", ncand, nsat);
  return 0;
}
