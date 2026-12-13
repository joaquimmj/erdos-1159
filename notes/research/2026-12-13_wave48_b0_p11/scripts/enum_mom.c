/* enum_mom.c -- exhaustive enumeration of B0 sets (W34-c1 shape) in PG(2,q), cap C, with a
   second-moment ("pair budget") pruning rule.  Independent re-implementation; the search
   skeleton follows enum3.c of W45 (fail-first column order, slope coverage, forced slopes).

   Setting: R = (0:1:0) not in S, ell_inf = {Z = 0}.  Affine part A has exactly 2 points on every
   column x = c; I = S cap ell_inf is a set of slopes with 1 <= |I| <= C.  Every non-vertical line
   y = m x + b has load a(m,b) + [m in I] in [1, C], where a(m,b) = |A cap line|.

   Pair budget (double counting, exact): sum_{m,b} a(m,b)(a(m,b)-1) = |A|(|A|-1) - 2q = 4q(q-1),
   because an ordered pair of distinct A-points lies on exactly one line, and the 2q ordered pairs
   inside columns are on vertical lines.  For a slope m with m notin I the q values a(m,b) lie in
   [1, C] and sum to 2q; for m in I they lie in [0, C-1] and sum to 2q.  At a node, cnt(m,b) <=
   a(m,b) at every leaf below, so max sum a(a-1) under these box constraints (exact DP, table
   indexed by the histogram of cnt(m,.)) is an upper bound per slope; the node is pruned when the
   best choice of in/out status (with 1 <= |I| <= C and forced slopes in I) cannot reach 4q(q-1).

   Input (stdin): q C nfix  x_1 mask_1 ... ; then q*q add table, q*q mul table.
   Output: "A c_0 ... c_{q-1} | forced free" per affine set with >= 1 valid I; stderr: counters. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q, C, ADD[16][16], MUL[16][16], NEG[16];
static int B[16][16][16];
static int cnt[16][16], zero[16];
static int colmask[16], assigned[16];
static long long nodes = 0, nsol = 0, nmodels = 0, pruned_mom = 0;
static int popc(int v) { return __builtin_popcount(v); }
#define NEGINF (-1000000)
/* UBT[io][key]: key = histogram (h0..hC) of cnt values in base (q+1); io=0 out, io=1 in */
static int *UBT[2];
static int KEYB;
static int TARGET;

static int dp_best(const int *lo, int n, int hi, int N) {
  /* max sum a(a-1), lo[i] <= a_i <= hi, sum a_i = N; NEGINF if infeasible */
  static int dp[2][64];
  for (int s = 0; s <= N; s++) dp[0][s] = NEGINF;
  dp[0][0] = 0;
  int cur = 0;
  for (int i = 0; i < n; i++) {
    int nx = cur ^ 1;
    for (int s = 0; s <= N; s++) dp[nx][s] = NEGINF;
    for (int s = 0; s <= N; s++) if (dp[cur][s] > NEGINF)
      for (int a = lo[i]; a <= hi; a++) if (s + a <= N) {
        int v = dp[cur][s] + a * (a - 1);
        if (v > dp[nx][s + a]) dp[nx][s + a] = v;
      }
    cur = nx;
  }
  return dp[cur][N];
}

static void build_tables(void) {
  KEYB = q + 1;
  int sz = 1; for (int i = 0; i <= C; i++) sz *= KEYB;
  UBT[0] = malloc(sizeof(int) * sz); UBT[1] = malloc(sizeof(int) * sz);
  for (int k = 0; k < sz; k++) { UBT[0][k] = NEGINF; UBT[1][k] = NEGINF; }
  int h[8];
  for (int k = 0; k < sz; k++) {
    int t = k, tot = 0;
    for (int i = 0; i <= C; i++) { h[i] = t % KEYB; t /= KEYB; tot += h[i]; }
    if (tot != q) continue;
    int lo[16], n = 0;
    for (int v = 0; v <= C; v++) for (int j = 0; j < h[v]; j++) lo[n++] = v;
    int loo[16]; for (int i = 0; i < n; i++) loo[i] = lo[i] < 1 ? 1 : lo[i];
    UBT[0][k] = dp_best(loo, n, C, 2 * q);
    int ok = 1; for (int i = 0; i < n; i++) if (lo[i] > C - 1) ok = 0;
    UBT[1][k] = ok ? dp_best(lo, n, C - 1, 2 * q) : NEGINF;
  }
}

static void place(int x, int mask, int d) {
  for (int y = 0; y < q; y++) if (mask >> y & 1)
    for (int m = 0; m < q; m++) { int b = B[m][x][y];
      if (d > 0) { if (cnt[m][b] == 0) zero[m]--; cnt[m][b]++; }
      else { cnt[m][b]--; if (cnt[m][b] == 0) zero[m]++; } }
}

/* moment check: forced = slopes that must be in I. returns 1 if feasible */
static int moment_ok(int forced) {
  int uo[16], ui[16], base = 0, nin = 0, gains[16], ng = 0;
  for (int m = 0; m < q; m++) {
    int h[8] = {0}, k = 0, mul = 1;
    for (int b = 0; b < q; b++) { int c = cnt[m][b]; if (c > C) return 0; h[c]++; }
    for (int i = 0; i <= C; i++) { k += h[i] * mul; mul *= KEYB; }
    uo[m] = (forced >> m & 1) ? NEGINF : UBT[0][k];
    ui[m] = UBT[1][k];
    if (uo[m] == NEGINF && ui[m] == NEGINF) return 0;
    if (uo[m] == NEGINF) { base += ui[m]; nin++; }
    else { base += uo[m]; if (ui[m] > NEGINF) gains[ng++] = ui[m] - uo[m]; }
  }
  if (nin > C) return 0;
  /* sort gains descending; take positive gains while nin < C; ensure nin >= 1 */
  for (int i = 0; i < ng; i++) for (int j = i + 1; j < ng; j++) if (gains[j] > gains[i]) { int t = gains[i]; gains[i] = gains[j]; gains[j] = t; }
  int i = 0;
  while (i < ng && nin < C && (gains[i] > 0 || nin == 0)) { base += gains[i]; nin++; i++; }
  if (nin == 0) return 0;
  return base >= TARGET;
}

static void leaf(void) {
  int forced = 0, fr = 0;
  for (int m = 0; m < q; m++) {
    int mn = 99, M = 0;
    for (int b = 0; b < q; b++) { if (cnt[m][b] < mn) mn = cnt[m][b]; if (cnt[m][b] > M) M = cnt[m][b]; }
    if (M > C) return;
    if (mn == 0) { if (M >= C) return; forced |= 1 << m; }
    else if (M < C) fr |= 1 << m;
  }
  int nf = popc(forced), nfr = popc(fr);
  if (nf > C || nf + nfr < 1) return;
  /* number of valid I: forced subset of I subset of forced|fr, 1 <= |I| <= C */
  long long cntI = 0;
  for (int j = 0; j <= nfr; j++) {
    int k = nf + j; if (k < 1 || k > C) continue;
    long long c = 1; for (int t = 0; t < j; t++) c = c * (nfr - t) / (t + 1);
    cntI += c;
  }
  nsol++; nmodels += cntI;
  printf("A");
  for (int x = 0; x < q; x++) printf(" %d", colmask[x]);
  printf(" | %d %d\n", forced, fr);
}

static void rec(int nass) {
  nodes++;
  if (nass == q) { leaf(); return; }
  int avail[16], best = -1, bestc = 1 << 30, fmask = 0;
  for (int it = 0; it < 6; it++) {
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
        capsum += c < 2 ? c : 2;
      }
      if (capsum < zero[m]) {
        int M = 0; for (int b = 0; b < q; b++) if (cnt[m][b] > M) M = cnt[m][b];
        if (M >= C) return;
        nf |= 1 << m;
      }
    }
    if (popc(nf) > C) return;
    if (nf == fmask) break;
    fmask = nf;
  }
  if (!moment_ok(fmask)) { pruned_mom++; return; }
  for (int x = 0; x < q; x++) if (!assigned[x]) {
    int n = popc(avail[x]);
    if (n < bestc) { bestc = n; best = x; }
  }
  int x = best, a = avail[x];
  assigned[x] = 1;
  for (int y1 = 0; y1 < q; y1++) if (a >> y1 & 1)
    for (int y2 = y1 + 1; y2 < q; y2++) if (a >> y2 & 1) {
      int mask = (1 << y1) | (1 << y2);
      colmask[x] = mask; place(x, mask, 1); rec(nass + 1); place(x, mask, -1);
    }
  assigned[x] = 0;
}

int main(int argc, char **argv) {
  int nfix, fx[16], fm[16];
  int use_mom = argc > 1 ? atoi(argv[1]) : 1;
  if (scanf("%d %d %d", &q, &C, &nfix) != 3) return 1;
  for (int i = 0; i < nfix; i++) if (scanf("%d %d", &fx[i], &fm[i]) != 2) return 1;
  for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (scanf("%d", &ADD[i][j]) != 1) return 1;
  for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (scanf("%d", &MUL[i][j]) != 1) return 1;
  for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) if (ADD[a][b] == 0) NEG[a] = b;
  for (int m = 0; m < q; m++) for (int x = 0; x < q; x++) for (int y = 0; y < q; y++)
    B[m][x][y] = ADD[y][NEG[MUL[m][x]]];
  TARGET = use_mom ? 4 * q * (q - 1) : NEGINF;
  build_tables();
  memset(cnt, 0, sizeof cnt); for (int m = 0; m < q; m++) zero[m] = q;
  for (int i = 0; i < nfix; i++) {
    if (popc(fm[i]) != 2) { printf("# fixed column must have 2 points\n"); return 1; }
    colmask[fx[i]] = fm[i]; assigned[fx[i]] = 1; place(fx[i], fm[i], 1); }
  for (int m = 0; m < q; m++) for (int b = 0; b < q; b++) if (cnt[m][b] > C) { printf("# fixed columns overload a line\n"); goto done; }
  rec(nfix);
done:
  fprintf(stderr, "q=%d C=%d nfix=%d mom=%d nodes=%lld pruned_mom=%lld affine_sets=%lld models=%lld\n", q, C, nfix,
          use_mom, nodes, pruned_mom, nsol, nmodels);
  return 0;
}
