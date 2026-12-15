/* Local search for a point set meeting every line in 1..C points.
   Cost = sum over lines of max(0, 1-cnt) + max(0, cnt-C). Flip the point with best delta among points on a
   random violated line (with noise). Usage: ./ls C seed maxflips < incidence.txt */
#include <stdio.h>
#include <stdlib.h>
#define MAXP 1000
#define MAXL 40000
#define MAXK 16
int np, nl, C, lp[MAXL][MAXK], lk[MAXL], cnt[MAXL], pl[MAXP][400], pd[MAXP], x[MAXP];
static int viol(int c) { return (c < 1 ? 1 - c : 0) + (c > C ? c - C : 0); }
int delta(int i) { int d = 0, s = x[i] ? -1 : 1;
  for (int j = 0; j < pd[i]; j++) { int l = pl[i][j]; d += viol(cnt[l] + s) - viol(cnt[l]); } return d; }
int main(int argc, char **argv) {
  C = atoi(argv[1]); srand(atoi(argv[2])); long long maxf = atoll(argv[3]);
  if (scanf("%d %d", &np, &nl) != 2) return 1;
  for (int l = 0; l < nl; l++) { int k = 0, v; char ch;
    while (scanf("%d%c", &v, &ch) == 2) { lp[l][k++] = v; pl[v][pd[v]++] = l; if (ch == '\n') break; } lk[l] = k; }
  double prob = 2.0 * (double)np / ((double)nl * lk[0]) * 1.0; /* ~ density giving mean load ~2 */
  prob = 2.0 / lk[0];
  for (int i = 0; i < np; i++) x[i] = (rand() / (double)RAND_MAX) < prob;
  for (int l = 0; l < nl; l++) { cnt[l] = 0; for (int k = 0; k < lk[l]; k++) cnt[l] += x[lp[l][k]]; }
  int cost = 0; for (int l = 0; l < nl; l++) cost += viol(cnt[l]);
  int best = cost;
  for (long long f = 0; f < maxf && cost > 0; f++) {
    int l; do l = rand() % nl; while (!viol(cnt[l]));
    int bi = -1, bd = 1 << 30;
    if (rand() % 100 < 10) bi = lp[l][rand() % lk[l]];
    else for (int k = 0; k < lk[l]; k++) { int i = lp[l][k];
      if ((cnt[l] < 1) != (x[i] == 0)) continue;  /* flip must help this line */
      int d = delta(i); if (d < bd || (d == bd && rand() % 2)) { bd = d; bi = i; } }
    if (bi < 0) continue;
    int s = x[bi] ? -1 : 1; x[bi] ^= 1;
    for (int j = 0; j < pd[bi]; j++) { int ll = pl[bi][j]; cost -= viol(cnt[ll]); cnt[ll] += s; cost += viol(cnt[ll]); }
    if (cost < best) best = cost;
  }
  printf("%s C=%d best=%d\n", cost == 0 ? "SAT" : "NOTFOUND", C, best);
  if (cost == 0) { printf("S:"); for (int i = 0; i < np; i++) if (x[i]) printf(" %d", i); printf("\n"); }
  return 0;
}
