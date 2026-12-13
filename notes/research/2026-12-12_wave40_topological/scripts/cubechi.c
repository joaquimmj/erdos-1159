/* For a family F of subsets of an n-set (n <= 27), given as uint64 masks (file argv[1], n = argv[2]):
   chi of the cubical complex K = union of cubes [A,B], A,B in F (F convex), via
   chi = sum_{B in F} (-1)^{|B|} g(B),  g(B) = sum_{A subset B, A in F} (-1)^{|A|}  (zeta transform),
   and b0 = number of components of K (union-find over the edges A -- A+x inside F). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int32_t *g; static int32_t *id; static int *par;
int find(int x){ while(par[x]!=x){ par[x]=par[par[x]]; x=par[x];} return x; }
int main(int argc, char **argv){
  int n = atoi(argv[2]); size_t N = (size_t)1 << n;
  FILE *f = fopen(argv[1], "rb"); fseek(f, 0, SEEK_END); long cnt = ftell(f) / 8; fseek(f, 0, SEEK_SET);
  uint64_t *S = malloc(cnt * 8); if (fread(S, 8, cnt, f) != (size_t)cnt) return 1; fclose(f);
  g = calloc(N, 4); id = malloc(N * 4); par = malloc(cnt * sizeof(int));
  for (size_t i = 0; i < N; i++) id[i] = -1;
  for (long i = 0; i < cnt; i++) { id[S[i]] = i; g[S[i]] = (__builtin_popcountll(S[i]) & 1) ? -1 : 1; par[i] = i; }
  for (int b = 0; b < n; b++) for (size_t x = 0; x < N; x++) if (x >> b & 1) g[x] += g[x ^ ((size_t)1 << b)];
  long long chi = 0;
  for (long i = 0; i < cnt; i++) chi += ((__builtin_popcountll(S[i]) & 1) ? -1 : 1) * (long long)g[S[i]];
  long comps = cnt;
  for (long i = 0; i < cnt; i++) for (int b = 0; b < n; b++) if (!(S[i] >> b & 1)) {
    int j = id[S[i] | ((uint64_t)1 << b)];
    if (j >= 0) { int a = find(i), c = find(j); if (a != c) { par[a] = c; comps--; } }
  }
  printf("%lld %ld\n", chi, comps);
  return 0;
}
