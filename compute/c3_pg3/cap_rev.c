/* Decide whether some point set meets every line in 1..C points (DFS with line counters).
   Usage: ./cap C < incidence.txt   prints SAT + a witness or UNSAT, and node count. */
#include <stdio.h>
#include <stdlib.h>
#define MAXP 400
#define MAXL 12000
#define MAXK 16
int np, nl, C, lp[MAXL][MAXK], lk[MAXL], cnt[MAXL], rem[MAXL], pl[MAXP][200], pd[MAXP], x[MAXP];
long long nodes;
int dfs(int i) {
  nodes++;
  if (i == np) return 1;
  for (int v = 0; v <= 1; v++) {   /* try "in S" first */
    int ok = 1, j;
    for (j = 0; j < pd[i]; j++) { int l = pl[i][j]; rem[l]--; cnt[l] += v;
      if (cnt[l] > C || cnt[l] + rem[l] < 1) ok = 0; }
    x[i] = v;
    if (ok && dfs(i + 1)) return 1;
    for (j = 0; j < pd[i]; j++) { int l = pl[i][j]; rem[l]++; cnt[l] -= v; }
  }
  return 0;
}
int main(int argc, char **argv) {
  C = atoi(argv[1]);
  if (scanf("%d %d", &np, &nl) != 2) return 1;
  char buf[4096];
  fgets(buf, sizeof buf, stdin);
  for (int l = 0; l < nl; l++) {
    fgets(buf, sizeof buf, stdin);
    char *s = buf; int v, off; lk[l] = 0;
    while (sscanf(s, "%d%n", &v, &off) == 1) { lp[l][lk[l]++] = v; s += off; pl[v][pd[v]++] = l; }
    rem[l] = lk[l];
  }
  int r = dfs(0);
  printf("%s C=%d nodes=%lld\n", r ? "SAT" : "UNSAT", C, nodes);
  if (r) { printf("S:"); for (int i = 0; i < np; i++) if (x[i]) printf(" %d", i); printf("\n"); }
  return 0;
}
