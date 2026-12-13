/* Enumerate all point sets S of an incidence structure with 1 <= |S cap L| <= C
   for every line L.  Input (stdin): n m C, then m lines "k p1 ... pk".
   Output: binary file argv[1] of uint64 masks (n <= 64); count on stdout. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int n, m, C, deg[64], inc[64][64], lastpt[4096], cnt[4096], rem[4096];
int ln[4096][64], lk[4096];
FILE *out; long long total = 0;
void dfs(int i, uint64_t S) {
  if (i == n) { fwrite(&S, 8, 1, out); total++; return; }
  /* option 0: exclude point i */
  int ok = 1;
  for (int t = 0; t < deg[i]; t++) { int L = inc[i][t]; rem[L]--; if (rem[L] == 0 && cnt[L] == 0) ok = 0; }
  if (ok) dfs(i + 1, S);
  for (int t = 0; t < deg[i]; t++) rem[inc[i][t]]++;
  /* option 1: include */
  ok = 1;
  for (int t = 0; t < deg[i]; t++) { int L = inc[i][t]; rem[L]--; cnt[L]++; if (cnt[L] > C) ok = 0; }
  if (ok) dfs(i + 1, S | (1ULL << i));
  for (int t = 0; t < deg[i]; t++) { int L = inc[i][t]; rem[L]++; cnt[L]--; }
}
int main(int argc, char **argv) {
  if (scanf("%d %d %d", &n, &m, &C) != 3) return 1;
  for (int L = 0; L < m; L++) {
    scanf("%d", &lk[L]);
    for (int j = 0; j < lk[L]; j++) { int x; scanf("%d", &x); ln[L][j] = x; inc[x][deg[x]++] = L; }
    rem[L] = lk[L]; cnt[L] = 0;
  }
  out = fopen(argv[1], "wb");
  dfs(0, 0);
  fclose(out);
  printf("%lld\n", total);
  return 0;
}
