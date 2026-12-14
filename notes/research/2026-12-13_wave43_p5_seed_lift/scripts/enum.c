/* Exhaustive enumeration of B0 / Ble2 sets in PG(2,q) (shape of wave 34 c1), cap C.
   R = (0:1:0) not in S. Affine part A = union of columns x = c.
   B0  : every column has exactly 2 points; slope points I free with 1 <= |I| <= C.
   Ble2: every column has >= 2 points, |I| >= 2, eps = sum_col(|col|-2) + (|I|-2) <= 2.
   Every line y = mx + b: 1 <= F_m(b) + i_m <= C.  ell_inf load = |I| in [1,C].
   Symmetry breaking: (0,0),(0,1) in column 0, (1,0) in column 1  (valid: see memo §1).
   Input on stdin: q C shape(0=B0,1=Ble2) then q*q add table then q*q mul table.
   Output: one line per affine set A: "A col0mask col1mask ... | forced_mask free_mask"
   (bit m of forced = slope m must be in I, free = may be in I or not). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q, C, shape, ADD[32][32], MUL[32][32], NEG[32];
static int B[32][32][32];      /* B[m][x][y] = y - m x */
static int cnt[32][32];        /* cnt[m][b] */
static int zero[32];           /* number of empty lines of slope m */
static int mx[32];
static int opts[40000], nopt;
static int colmask[32];
static long long nodes = 0, nsol = 0;
static int popc(int v){return __builtin_popcount(v);}
static void place(int x, int mask, int d){
  for (int y = 0; y < q; y++) if (mask >> y & 1)
    for (int m = 0; m < q; m++){ int b = B[m][x][y];
      if (d > 0){ if (cnt[m][b] == 0) zero[m]--; cnt[m][b]++; }
      else { cnt[m][b]--; if (cnt[m][b] == 0) zero[m]++; } }
}
static void leaf(int used_exc){
  int forced = 0, fr = 0;
  for (int m = 0; m < q; m++){
    int mn = 99, M = 0;
    for (int b = 0; b < q; b++){ if (cnt[m][b] < mn) mn = cnt[m][b]; if (cnt[m][b] > M) M = cnt[m][b]; }
    if (M > C) return;
    if (mn == 0){ if (M >= C) return; forced |= 1 << m; }
    else if (M < C) fr |= 1 << m;
  }
  int nf = popc(forced), nfr = popc(fr);
  int kmin = shape == 0 ? 1 : 2, kmax = shape == 0 ? C : (C < 2 + 2 - used_exc ? C : 2 + 2 - used_exc);
  if (nf > kmax || nf + nfr < kmin) return;
  nsol++;
  printf("A");
  for (int x = 0; x < q; x++) printf(" %d", colmask[x]);
  printf(" | %d %d %d\n", forced, fr, used_exc);
}
static void rec(int x, int used_exc){
  nodes++;
  if (x == q){ leaf(used_exc); return; }
  int rem = q - x;
  int erem = shape == 0 ? 0 : 2 - used_exc;
  int nforced = 0;
  for (int m = 0; m < q; m++){
    int M = 0; for (int b = 0; b < q; b++) if (cnt[m][b] > M) M = cnt[m][b];
    if (M > C) return;
    if (zero[m] > 2 * rem + erem){ if (M >= C) return; nforced++; }
  }
  int kmax = shape == 0 ? C : (C < 4 - used_exc ? C : 4 - used_exc);
  if (nforced > kmax) return;
  for (int i = 0; i < nopt; i++){
    int mask = opts[i], e = popc(mask) - 2;
    if (used_exc + e > 2) continue;
    if (x == 0 && (mask & 3) != 3) continue;
    if (x == 1 && !(mask & 1)) continue;
    /* quick cap check */
    int bad = 0;
    for (int y = 0; y < q && !bad; y++) if (mask >> y & 1)
      for (int m = 0; m < q; m++){ int b = B[m][x][y]; int add = 0;
        for (int y2 = 0; y2 < q; y2++) if ((mask >> y2 & 1) && B[m][x][y2] == b) add++;
        if (cnt[m][b] + add > C){ bad = 1; break; } }
    if (bad) continue;
    colmask[x] = mask; place(x, mask, 1); rec(x + 1, used_exc + e); place(x, mask, -1);
  }
}
int main(int argc, char **argv){
  if (scanf("%d %d %d", &q, &C, &shape) != 3) return 1;
  for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) scanf("%d", &ADD[i][j]);
  for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) scanf("%d", &MUL[i][j]);
  for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) if (ADD[a][b] == 0) NEG[a] = b;
  for (int m = 0; m < q; m++) for (int x = 0; x < q; x++) for (int y = 0; y < q; y++)
    B[m][x][y] = ADD[y][NEG[MUL[m][x]]];
  int maxsz = shape == 0 ? 2 : 4;
  for (int mask = 0; mask < (1 << q); mask++){ int c = popc(mask); if (c >= 2 && c <= maxsz) opts[nopt++] = mask; }
  memset(cnt, 0, sizeof cnt); for (int m = 0; m < q; m++) zero[m] = q;
  rec(0, 0);
  fprintf(stderr, "q=%d C=%d shape=%s nodes=%lld solutions(A)=%lld\n", q, C, shape ? "Ble2" : "B0", nodes, nsol);
  return 0;
}
