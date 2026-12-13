/* enum3.c -- (enum2.c with an arbitrary list of fixed columns)
   Input: q C shape nfix x_1 mask_1 ... x_nfix mask_nfix, then tables.
   enum2.c -- exhaustive enumeration of B0 / Ble2 sets in PG(2,q), cap C (W34-c1 shapes).
   R = (0:1:0) not in S, ell_inf = {Z = 0}; affine part A = union of columns x = c.
   B0  : every column has exactly 2 affine points; slope set I free with 1 <= |I| <= C.
   Ble2: every column has >= 2 points, |I| >= 2, eps = sum_col(|col| - 2) + (|I| - 2) <= 2, |I| <= C.
   Every non-vertical line y = m x + b: 1 <= F_m(b) + [m in I] <= C.
   Fixed columns: column 0 = col0mask, column 1 = col1mask (bit y = point (x, y)); see memo §1 for validity.
   Dynamic ordering: next column = unassigned column with fewest options (fail-first).
   Pruning: (a) no line above C; (b) slope coverage: if the empty lines of slope m cannot all be hit by the
   available points of the unassigned columns, m is forced into I; a forced slope with a full line, or more
   forced slopes than allowed, kills the node.
   (enum2 input line was: q C shape col0mask col1mask; enum3 takes the nfix list above.)
   Output: "A c0 c1 ... c_{q-1} | forced free used_exc" per affine set A that has at least one valid I. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q, C, shape, ADD[16][16], MUL[16][16], NEG[16];
static int B[16][16][16];   /* B[m][x][y] = y - m x */
static int cnt[16][16], zero[16];
static int colmask[16], assigned[16];
static long long nodes = 0, nsol = 0;
static int popc(int v) { return __builtin_popcount(v); }
static void place(int x, int mask, int d) {
  for (int y = 0; y < q; y++) if (mask >> y & 1)
    for (int m = 0; m < q; m++) { int b = B[m][x][y];
      if (d > 0) { if (cnt[m][b] == 0) zero[m]--; cnt[m][b]++; }
      else { cnt[m][b]--; if (cnt[m][b] == 0) zero[m]++; } }
}
static int kmax_of(int used) { int k = shape == 0 ? C : 4 - used; return k < C ? k : C; }
static void leaf(int used) {
  int forced = 0, fr = 0;
  for (int m = 0; m < q; m++) {
    int mn = 99, M = 0;
    for (int b = 0; b < q; b++) { if (cnt[m][b] < mn) mn = cnt[m][b]; if (cnt[m][b] > M) M = cnt[m][b]; }
    if (M > C) return;
    if (mn == 0) { if (M >= C) return; forced |= 1 << m; }
    else if (M < C) fr |= 1 << m;
  }
  int nf = popc(forced), nfr = popc(fr), kmin = shape == 0 ? 1 : 2, kmax = kmax_of(used);
  if (nf > kmax || nf + nfr < kmin) return;
  nsol++;
  printf("A");
  for (int x = 0; x < q; x++) printf(" %d", colmask[x]);
  printf(" | %d %d %d\n", forced, fr, used);
}
static void rec(int nass, int used) {
  nodes++;
  if (nass == q) { leaf(used); return; }
  int avail[16], best = -1, bestc = 1 << 30, fmask = 0, maxsz = shape == 0 ? 2 : 2 + (2 - used);
  /* fixpoint: forced slopes (coverage failure) get cap C - 1 on their lines, shrinking avail */
  for (int it = 0; it < 4; it++) {
    for (int x = 0; x < q; x++) if (!assigned[x]) {
      int a = 0;
      for (int y = 0; y < q; y++) { int ok = 1;
        for (int m = 0; m < q; m++) { int c = cnt[m][B[m][x][y]];
          if (c >= C || (c >= C - 1 && (fmask >> m & 1))) { ok = 0; break; } }
        if (ok) a |= 1 << y; }
      avail[x] = a;
      if (popc(a) < 2) return;
    }
    int nf = fmask;
    for (int m = 0; m < q; m++) {
      if (zero[m] == 0 || (nf >> m & 1)) continue;
      int capsum = 0;
      for (int x = 0; x < q; x++) if (!assigned[x]) {
        int c = 0;
        for (int y = 0; y < q; y++) if ((avail[x] >> y & 1) && cnt[m][B[m][x][y]] == 0) c++;
        capsum += c < maxsz ? c : maxsz;
      }
      if (capsum < zero[m]) {
        int M = 0; for (int b = 0; b < q; b++) if (cnt[m][b] > M) M = cnt[m][b];
        if (M >= C) return;
        nf |= 1 << m;
      }
    }
    if (popc(nf) > kmax_of(used)) return;
    if (nf == fmask) break;
    fmask = nf;
  }
  for (int x = 0; x < q; x++) if (!assigned[x]) {
    int n = popc(avail[x]);
    if (n < bestc) { bestc = n; best = x; }
  }
  int x = best, a = avail[x];
  assigned[x] = 1;
  for (int mask = a; mask; mask = (mask - 1) & a) {
    int c = popc(mask);
    if (c < 2 || c > maxsz) continue;
    colmask[x] = mask; place(x, mask, 1); rec(nass + 1, used + c - 2); place(x, mask, -1);
  }
  assigned[x] = 0;
}
int main(void) {
  int nfix, fx[16], fm[16];
  if (scanf("%d %d %d %d", &q, &C, &shape, &nfix) != 4) return 1;
  for (int i = 0; i < nfix; i++) if (scanf("%d %d", &fx[i], &fm[i]) != 2) return 1;
  for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (scanf("%d", &ADD[i][j]) != 1) return 1;
  for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (scanf("%d", &MUL[i][j]) != 1) return 1;
  for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) if (ADD[a][b] == 0) NEG[a] = b;
  for (int m = 0; m < q; m++) for (int x = 0; x < q; x++) for (int y = 0; y < q; y++)
    B[m][x][y] = ADD[y][NEG[MUL[m][x]]];
  memset(cnt, 0, sizeof cnt); for (int m = 0; m < q; m++) zero[m] = q;
  int used = 0;
  for (int i = 0; i < nfix; i++) {
    colmask[fx[i]] = fm[i]; assigned[fx[i]] = 1; place(fx[i], fm[i], 1); used += popc(fm[i]) - 2; }
  for (int m = 0; m < q; m++) for (int b = 0; b < q; b++) if (cnt[m][b] > C) { printf("# fixed columns overload a line\n"); return 0; }
  if (used > (shape == 0 ? 0 : 2)) { printf("# eps exceeded\n"); return 0; }
  rec(nfix, used);
  fprintf(stderr, "q=%d C=%d shape=%s nfix=%d nodes=%lld affine_sets=%lld\n", q, C, shape ? "Ble2" : "B0",
          nfix, nodes, nsol);
  return 0;
}
