/* Exact cap of B0-shaped sets from two-parameter two-graph families at a prime p.
   Input (stdin): p mode, then h[0..p-1], w1[0..p-1], w2[0..p-1]  (values mod p).
   For (a,b) in F_p^2 and c0 in F_p^*:  u(x) = a*w1(x) + b*w2(x) for x != 0, u(0) = c0;  require u(x) != 0.
     mode 0:  column x = { h(x), h(x) + u(x) }          ("g = f + u")
     mode 1:  column x = { h(x) - u(x), h(x) + u(x) }   (symmetric pair; needs p odd)
   S = A + I, R = (0:1:0) not in S, I = slopes m whose parallel class has an empty line (forced), or, if none,
   the single slope with the smallest maximal load.  cap = max over all lines (columns have load 2).
   This is the minimal cap of a B0 set with affine part A (adding further slope points never lowers it).
   Output: min cap, number of (a,b,c0) attaining it, histogram of best-over-c0 caps over (a,b). */
#include <stdio.h>
#include <string.h>
static int p, mode, h[512], w1[512], w2[512];
static int cnt[512];
static int cap_of(int *ya, int *yb){
  int cap = 2, k = 0, bestfree = 1 << 30;
  for (int m = 0; m < p; m++){
    memset(cnt, 0, sizeof(int) * p);
    for (int x = 0; x < p; x++){ int mx = (m * x) % p;
      cnt[(ya[x] - mx + p) % p]++; cnt[(yb[x] - mx + p) % p]++; }
    int M = 0, z = 0;
    for (int b = 0; b < p; b++){ if (cnt[b] > M) M = cnt[b]; if (!cnt[b]) z = 1; }
    if (z){ k++; if (M + 1 > cap) cap = M + 1; }
    else { if (M > cap) cap = M; if (M < bestfree) bestfree = M; }
  }
  if (k == 0){ if (bestfree + 1 > cap) cap = bestfree + 1; k = 1; }
  if (k > cap) cap = k;
  return cap;
}
static int C2[512][512];
int main(int argc, char **argv){
  if (scanf("%d %d", &p, &mode) != 2) return 1;
  for (int i = 0; i < p; i++) if (scanf("%d", &h[i]) != 1) return 1;
  for (int i = 0; i < p; i++) if (scanf("%d", &w1[i]) != 1) return 1;
  for (int i = 0; i < p; i++) if (scanf("%d", &w2[i]) != 1) return 1;
  int na = 0, alist[512];
  if (scanf("%d", &na) != 1 || na <= 0){ na = p; for (int i = 0; i < p; i++) alist[i] = i; }
  else for (int i = 0; i < na; i++) if (scanf("%d", &alist[i]) != 1) return 1;
  int hist[600]; memset(hist, 0, sizeof hist);
  int best = 1 << 30; long long nbest = 0; int ba = -1, bb = -1, bc = -1;
  for (int ia = 0; ia < na; ia++) for (int b = 0; b < p; b++){
    int a = alist[ia];
    int ok = 1, u[512];
    for (int x = 1; x < p; x++){ u[x] = (a * w1[x] + b * w2[x]) % p; if (!u[x]){ ok = 0; break; } }
    if (!ok) continue;
    /* counts from columns 1..p-1 */
    int M[512], Z[512];
    for (int m = 0; m < p; m++){
      int *c = C2[m]; memset(c, 0, sizeof(int) * p);
      for (int x = 1; x < p; x++){ int mx = (m * x) % p; int ya, yb;
        if (mode == 0){ ya = h[x]; yb = (h[x] + u[x]) % p; } else { ya = (h[x] - u[x] + p) % p; yb = (h[x] + u[x]) % p; }
        c[(ya - mx + p) % p]++; c[(yb - mx + p) % p]++; }
      M[m] = 0; Z[m] = 0; for (int t = 0; t < p; t++){ if (c[t] > M[m]) M[m] = c[t]; if (!c[t]) Z[m]++; }
    }
    int bestc = 1 << 30;
    for (int c0 = 1; c0 < p; c0++){
      int y1, y2;  /* column 0 points; on x = 0 the line of slope m through (0,y) has intercept y */
      if (mode == 0){ y1 = h[0]; y2 = (h[0] + c0) % p; } else { y1 = (h[0] - c0 + p) % p; y2 = (h[0] + c0) % p; }
      if (y1 == y2) continue;
      int cap = 2, k = 0, bestfree = 1 << 30;
      for (int m = 0; m < p; m++){
        int *c = C2[m]; int Mm = M[m]; int n1 = c[y1] + 1, n2 = c[y2] + 1;
        if (n1 > Mm) Mm = n1; if (n2 > Mm) Mm = n2;
        int z = Z[m] - (c[y1] == 0) - (c[y2] == 0);
        if (z > 0){ k++; if (Mm + 1 > cap) cap = Mm + 1; }
        else { if (Mm > cap) cap = Mm; if (Mm < bestfree) bestfree = Mm; }
      }
      if (k == 0){ if (bestfree + 1 > cap) cap = bestfree + 1; k = 1; }
      if (k > cap) cap = k;
      if (cap < bestc) bestc = cap;
      if (cap < best){ best = cap; nbest = 0; ba = a; bb = b; bc = c0; }
      if (cap == best) nbest++;
    }
    if (bestc < 600) hist[bestc]++;
  }
  printf("mincap %d count %lld example a=%d b=%d c0=%d | hist", best, nbest, ba, bb, bc);
  for (int i = 0; i < 600; i++) if (hist[i]) printf(" %d:%d", i, hist[i]);
  printf("\n");
  return 0;
}
