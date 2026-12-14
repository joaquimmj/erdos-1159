// kenum: exhaustive enumeration of unions of exactly k orbits (rows of A) whose line-class loads all lie in [1, Cmax].
// usage: kenum instance.bin k Cmax lo hi fix0 [maxsec]
//   instance.bin: int32 norb, int32 m, then int32 size[norb], then int8 A[norb][m]
//   (A[o][j] = number of points of orbit o on a line of line class j)
//   lo..hi: window for the total number of points of the union; fix0 = 1 forces orbit 0 into the union
//   (translation normalisation for cosets of a Singer subgroup, f = 0).
// output: "CNT cap n" for each cap value <= Cmax with n solutions (exact count of k-subsets), "BEST cap o1 o2 ..",
//         "STAT combos_checked prefixes_pruned complete(0/1)".
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int norb, m, K, Cmax, fix0; static long lo, hi; static int *sz; static signed char *A;
static long cnt[64]; static int best = 99; static int bestset[16]; static int cur[16];
static long checked = 0, pruned = 0; static double t0, maxsec = 1e18; static int timedout = 0;
static int *zpos; static int nz; static int printsol = 0; static long nprinted = 0;
static double now(){ struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9*ts.tv_nsec; }

static void last(int start, int *B, long size){
  // collect zero positions of B
  nz = 0; for (int j = 0; j < m; j++) if (B[j] == 0) zpos[nz++] = j;
  for (int o = start; o < norb; o++){
    long s = size + sz[o]; if (s < lo || s > hi) continue;
    checked++;
    const signed char *a = A + (long)o*m; int ok = 1;
    for (int t = 0; t < nz; t++){ int v = a[zpos[t]]; if (v < 1 || v > Cmax){ ok = 0; break; } }
    if (!ok) continue;
    int mx = 0;
    for (int j = 0; j < m; j++){ int v = B[j] + a[j]; if (v > Cmax){ ok = 0; break; } if (v > mx) mx = v; }
    if (!ok) continue;
    cnt[mx]++;
    cur[K-1] = o;
    if (printsol && nprinted < 200000){ long s2 = 0; for (int j = 0; j < m; j++){ long v = B[j] + a[j]; s2 += v*v; }
      printf("SOLN %d %ld", mx, s2); for (int i = 0; i < K; i++) printf(" %d", cur[i]); printf("\n"); nprinted++; }
    if (mx < best){ best = mx; memcpy(bestset, cur, sizeof(int)*K); }
  }
}

static void rec(int depth, int start, int *B, long size){
  if (timedout) return;
  if ((checked & 0xFFFF) == 0 && now() - t0 > maxsec){ timedout = 1; return; }
  if (depth == K-1){ last(start, B, size); return; }
  int *B2 = malloc(sizeof(int)*m);
  int lim = norb - (K - 1 - depth);
  for (int o = start; o < lim; o++){
    if (depth == 0 && fix0 && o > 0) break;
    long s = size + sz[o]; if (s > hi) continue;
    const signed char *a = A + (long)o*m; int ok = 1;
    for (int j = 0; j < m; j++){ int v = B[j] + a[j]; if (v > Cmax){ ok = 0; break; } B2[j] = v; }
    if (!ok){ pruned++; continue; }
    cur[depth] = o;
    rec(depth+1, o+1, B2, s);
    if (timedout) break;
  }
  free(B2);
}

int main(int argc, char **argv){
  if (argc < 7){ fprintf(stderr, "usage\n"); return 1; }
  FILE *f = fopen(argv[1], "rb"); K = atoi(argv[2]); Cmax = atoi(argv[3]); lo = atol(argv[4]); hi = atol(argv[5]);
  fix0 = atoi(argv[6]); if (argc > 7) maxsec = atof(argv[7]);
  if (fread(&norb, 4, 1, f) != 1 || fread(&m, 4, 1, f) != 1) return 2;
  sz = malloc(sizeof(int)*norb); A = malloc((long)norb*m);
  if (fread(sz, 4, norb, f) != (size_t)norb) return 3;
  if (fread(A, 1, (long)norb*m, f) != (size_t)((long)norb*m)) return 4;
  fclose(f);
  zpos = malloc(sizeof(int)*m); printsol = getenv("KENUM_PRINT") != NULL;
  int *B = calloc(m, sizeof(int)); t0 = now();
  if (K >= 1) rec(0, 0, B, 0);
  for (int c = 1; c <= Cmax; c++) if (cnt[c]) printf("CNT %d %ld\n", c, cnt[c]);
  if (best < 99){ printf("BEST %d", best); for (int i = 0; i < K; i++) printf(" %d", bestset[i]); printf("\n"); }
  printf("STAT %ld %ld %d %.1f\n", checked, pruned, timedout ? 0 : 1, now() - t0);
  return 0;
}
