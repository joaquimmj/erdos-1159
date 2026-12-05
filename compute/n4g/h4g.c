/* Independent exact search for Theorem T4 (no SAT solver, no shared code with enum4.py / cnf4.py).
   Frame of compute/n5h/h5.c with n = 4: l = line at infinity, V = (0,1,0) in S (the vertical direction), the other
   point Q of S on l is the slope point of some q not in T. Triple slopes T = {0, 1, m3, m4}, 2 <= m3 < m4 <= 12
   (all 55 sets, no orbit reduction), e1 = 0, root set at slope 0 minimal among its scalar multiples,
   H = X^3 + e2(Y) X - e3(Y) (deg e2 <= 2, deg e3 <= 3) with 3 distinct roots at every m in T.
   For each H: DPLL on the 169 affine points with exact line counts (4 at roots, 1 elsewhere) in the 4 triple
   directions, |A cap line| <= 3 on vertical lines (V in S) and <= 4 on the other slopes.  |A| = 22 follows from the
   triple directions.  At each leaf, every q not in T is tested: S = A + V + Q_q is a cap-4 set iff the slope-q
   lines have <= 3 points of A and the other non-triple slopes have no empty line.  Each success is printed (SOL)
   and would be a 24-point cap-4 set with 4 triple points on the 2-secant l.  usage: h4 [m3lo m3hi] */
#include <stdio.h>
#include <stdlib.h>
#define p 13
#define K 14  /* directions: 0..12 slopes, 13 vertical */
static int val[169], lo[K][13], hi[K][13], c1[K][13], cu[K][13], lineof[169][K];
static int trail[169], tl, conflict; static long nodes, nsol, nleaf, nsol_cap;
static int istriple[K], nocap, quiet; static long leafE[14], okNL[5];
static void setp(int P, int v) { val[P] = v; trail[tl++] = P;
  for (int j = 0; j < K; j++) { int c = lineof[P][j]; cu[j][c]--; if (v) c1[j][c]++;
    if (c1[j][c] > hi[j][c] || c1[j][c] + cu[j][c] < lo[j][c]) conflict = 1; } }
static void undo(int to) { while (tl > to) { int P = trail[--tl]; int v = val[P]; val[P] = -1;
    for (int j = 0; j < K; j++) { int c = lineof[P][j]; cu[j][c]++; if (v) c1[j][c]--; } } }
static int propagate(void) { int changed = 1;
  while (changed && !conflict) { changed = 0;
    for (int j = 0; j < K && !conflict; j++) for (int c = 0; c < p && !conflict; c++) {
      if (!cu[j][c]) continue; int v = -1;
      if (c1[j][c] == hi[j][c]) v = 0; else if (c1[j][c] + cu[j][c] == lo[j][c]) v = 1;
      if (v < 0) continue;
      for (int P = 0; P < 169 && !conflict; P++) if (val[P] < 0 && lineof[P][j] == c) { setp(P, v); changed = 1; } } }
  return !conflict; }
static char tag[200];
static void search(void) { nodes++;
  if (!propagate()) return;
  int bj = -1, bc = -1, best = 1 << 30;
  for (int j = 0; j < K; j++) if (istriple[j]) for (int c = 0; c < p; c++) if (cu[j][c] && cu[j][c] < best) { best = cu[j][c]; bj = j; bc = c; }
  if (bj < 0) { nsol++; if (nocap) { if (quiet) return; }
    /* leaf: A fixed.  S = A + V + Q is a cap-4 set iff the slope-q lines have <= 3 points of A and every other
       non-triple slope has no empty line (vertical lines are already in [0,3]). */
    /* generalised leaf test (scratch): S = A + V + Qset, |Qset| = NL-1 non-triple slopes; a non-triple slope with an
       empty line must be in Qset, one with a 4-line must not (it would give a 5-secant). Counted for NL = 2, 3, 4. */
    int nE = 0, nB = 0, clash = 0;
    for (int q = 0; q < p; q++) { if (istriple[q]) continue; int e = 0, b = 0;
      for (int c = 0; c < p; c++) { if (c1[q][c] == 0) e = 1; if (c1[q][c] >= 4) b = 1; }
      nE += e; nB += b; if (e && b) clash = 1; }
    nleaf++; leafE[nE < 13 ? nE : 13]++;
    for (int NL = 2; NL <= 4; NL++) if (!clash && nE <= NL - 1 && NL - 1 <= (p - 4) - nB) {
      okNL[NL]++; printf("SOL NL=%d %s nE=%d nB=%d ", NL, tag, nE, nB); for (int P = 0; P < 169; P++) if (val[P] == 1) printf("%d,%d;", P / p, P % p); printf("\n"); }
    return; }
  int P = 0; while (!(val[P] < 0 && lineof[P][bj] == bc)) P++;
  for (int v = 1; v >= 0; v--) { int mark = tl; conflict = 0; setp(P, v); if (!conflict) search(); undo(mark); conflict = 0; }
}
static long solve(int *slope, int R[4][3], int q) {
  tl = 0; conflict = 0; nsol = 0;
  for (int j = 0; j < K; j++) { istriple[j] = 0; for (int c = 0; c < p; c++) { c1[j][c] = 0; cu[j][c] = 0;
      if (nocap) { lo[j][c] = 0; hi[j][c] = 13; }   /* test mode: pure 4-direction tomography */
      else if (j == 13) { lo[j][c] = 0; hi[j][c] = 3; } else { lo[j][c] = 0; hi[j][c] = 4; } } }  /* q-free: slope lines in [0,4]; q checked at the leaves */
  for (int k = 0; k < 4; k++) { int j = slope[k]; istriple[j] = 1;
    for (int c = 0; c < p; c++) lo[j][c] = hi[j][c] = 1;
    for (int i = 0; i < 3; i++) lo[j][R[k][i]] = hi[j][R[k][i]] = 4; }
  for (int P = 0; P < 169; P++) { int a = P / p, b = P % p; val[P] = -1;
    for (int j = 0; j < 13; j++) { int c = ((b - j * a) % p + p) % p; lineof[P][j] = c; cu[j][c]++; }
    lineof[P][13] = a; cu[13][a]++; }
  search(); return nsol;
}
static int md(long x) { return (int)(((x % p) + p) % p); }
static int inv(int x) { for (int y = 1; y < p; y++) if (x * y % p == 1) return y; return 0; }
static int nr[13][13], rt[13][13][3];
int main(int argc, char **argv) {
  nocap = getenv("NOCAP") != NULL; quiet = 1;
  for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) { nr[a][b] = 0;
    for (int x = 0; x < p; x++) if (md(x * x * x + a * x - b) == 0) { if (nr[a][b] < 3) rt[a][b][nr[a][b]] = x; nr[a][b]++; } }
  int Z[40][3], nz = 0;
  for (int x = 0; x < p; x++) for (int y = x + 1; y < p; y++) for (int z = y + 1; z < p; z++) if ((x + y + z) % p == 0) { Z[nz][0] = x; Z[nz][1] = y; Z[nz][2] = z; nz++; }
  long ncand = 0, nsearch = 0, nsatt = 0, totnodes = 0; int m3lo = 2, m3hi = 12;
  if (argc > 2) { m3lo = atoi(argv[1]); m3hi = atoi(argv[2]); }
  for (int m3 = m3lo; m3 <= m3hi; m3++) for (int m4 = m3 + 1; m4 < p; m4++) {
    int ms[3] = {0, 1, m3}; long cnt = 0, sat = 0;
    for (int i0 = 0; i0 < nz; i0++) {
      int keep = 1;
      for (int al = 2; al < p && keep; al++) { int s[3]; for (int k = 0; k < 3; k++) s[k] = Z[i0][k] * al % p;
        for (int u = 0; u < 3; u++) for (int v = u + 1; v < 3; v++) if (s[v] < s[u]) { int t = s[u]; s[u] = s[v]; s[v] = t; }
        if (s[0] < Z[i0][0] || (s[0] == Z[i0][0] && (s[1] < Z[i0][1] || (s[1] == Z[i0][1] && s[2] < Z[i0][2])))) keep = 0; }
      if (!keep) continue;
      for (int i1 = 0; i1 < nz; i1++) for (int i3 = 0; i3 < nz; i3++) {
        int *Rs[3] = {Z[i0], Z[i1], Z[i3]}; int E2[3], E3[3];
        for (int k = 0; k < 3; k++) { int *r = Rs[k]; E2[k] = md(r[0]*r[1] + r[0]*r[2] + r[1]*r[2]); E3[k] = md(r[0]*r[1]*r[2]); }
        int y = m4; long s2 = 0, s3 = 0;
        for (int k = 0; k < 3; k++) { long num = 1, den = 1;
          for (int k2 = 0; k2 < 3; k2++) if (k2 != k) { num = num * md(y - ms[k2]) % p; den = den * md(ms[k] - ms[k2]) % p; }
          long L = num * inv((int)den) % p; s2 += L * E2[k]; s3 += L * E3[k]; }
        int ev2 = md(s2), ev3 = md(s3), w = md((long)y * (y - 1) * (y - m3));
        for (int t = 0; t < p; t++) {
          int e3a = md(ev3 + t * w);
          if (nr[ev2][e3a] != 3) continue;
          int R[4][3]; for (int k = 0; k < 3; k++) { R[0][k] = Z[i0][k]; R[1][k] = Z[i1][k]; R[2][k] = Z[i3][k]; R[3][k] = rt[ev2][e3a][k]; }
          int slope[4] = {0, 1, m3, m4}; cnt++;
          if (nocap) { sprintf(tag, "T=0,1,%d,%d R=%d,%d,%d/%d,%d,%d/%d,%d,%d/%d,%d,%d", m3, m4,
              R[0][0],R[0][1],R[0][2],R[1][0],R[1][1],R[1][2],R[2][0],R[2][1],R[2][2],R[3][0],R[3][1],R[3][2]);
            if (getenv("NOCAPMAX") && cnt > atoi(getenv("NOCAPMAX"))) continue;
            nodes = 0; long ns = solve(slope, R, -1); printf("TOMO %s %ld\n", tag, ns); continue; }
          { sprintf(tag, "T=0,1,%d,%d R=%d,%d,%d/%d,%d,%d/%d,%d,%d/%d,%d,%d", m3, m4,
              R[0][0],R[0][1],R[0][2],R[1][0],R[1][1],R[1][2],R[2][0],R[2][1],R[2][2],R[3][0],R[3][1],R[3][2]);
            if (getenv("LIST")) { printf("CAND %s\n", tag); continue; }
            if (getenv("LIMIT") && cnt > atoi(getenv("LIMIT"))) continue;
            nodes = 0; long c0 = nsol_cap; solve(slope, R, -1); totnodes += nodes; nsearch++; if (nsol_cap > c0) { sat++; nsatt += nsol_cap - c0; } }
        }
      }
    }
    ncand += cnt;
    fprintf(stderr, "T=0,1,%d,%d: %ld H-candidates, %ld with cap-4 completions, leaves so far %ld\n", m3, m4, cnt, sat, nleaf);
  }
  printf("LEAVES by #non-triple slopes with an empty line:"); for (int i = 0; i < 14; i++) if (leafE[i]) printf(" %d:%ld", i, leafE[i]); printf("\n");
  printf("EXTENDABLE NL=2: %ld NL=3: %ld NL=4: %ld\n", okNL[2], okNL[3], okNL[4]);
  printf("TOTAL %ld H-candidates, %ld searches, %ld nodes, %ld leaves (A with 4 exact X-rays, vertical <= 3, slope lines <= 4), %ld cap-4 sets\n", ncand, nsearch, totnodes, nleaf, nsatt);
  return 0;
}
