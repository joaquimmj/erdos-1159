/* Method 3 (exhaustive, frame-normalised): finds every word w of weight 12..WMAX of a ternary
   [91,k] code with F0..F3 in supp(w) and w(F0)=1 (resp. w(F1)=1 in phase 2: words are later
   deduplicated up to scalar).  Coverage: weight(w) <= WMAX = 2*KMAX+2 implies
   wt(w|I1) <= KMAX or wt(w|I2) <= KMAX or (both >= KMAX+1, hence wt(w|R) = 0).
   Phase 1: messages on I1 with m(F0)=1, m(F3) in {1,2}, <= KMAX-2 further nonzeros.
   Phase 2: messages on I2 with m(F1)=1, m(F2) in {1,2}, <= KMAX-2 further nonzeros.
   Phase 3: all words of the subcode vanishing on R.
   Every word of weight 12..WMAX whose support contains F0..F3 is written (with repetitions).
   Usage: bz2 INFILE OUTFILE WMAX */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 91
typedef struct { uint64_t l0, l1, h0, h1; } V;
static int k, ks, WMAX, KMAX; static V G[2][40], SB[40]; static int I[2][40], FR[4], FP[4];
static long long cnt[N + 1]; static FILE *fo;
static inline uint64_t addlo(uint64_t al, uint64_t ah, uint64_t bl, uint64_t bh) {
  return (al & ~bl & ~bh) | (~al & ~ah & bl) | (ah & bh); }
static inline uint64_t addhi(uint64_t al, uint64_t ah, uint64_t bl, uint64_t bh) {
  return (ah & ~bl & ~bh) | (~al & ~ah & bh) | (al & bl); }
static inline V vadd(V a, V b) { V c;
  c.l0 = addlo(a.l0, a.h0, b.l0, b.h0); c.h0 = addhi(a.l0, a.h0, b.l0, b.h0);
  c.l1 = addlo(a.l1, a.h1, b.l1, b.h1); c.h1 = addhi(a.l1, a.h1, b.l1, b.h1); return c; }
static inline V vneg(V a) { V c = {a.h0, a.h1, a.l0, a.l1}; return c; }
static inline int wt(V a) { return __builtin_popcountll(a.l0 | a.h0) + __builtin_popcountll(a.l1 | a.h1); }
static inline int nz(V a, int i) { return i < 64 ? (int)(((a.l0 | a.h0) >> i) & 1) : (int)(((a.l1 | a.h1) >> (i - 64)) & 1); }
static V fromstr(const char *s) { V v = {0,0,0,0}; for (int i = 0; i < N; i++) { int x = s[i]-'0';
  uint64_t b = 1ULL << (i & 63); if (x == 1) { if (i < 64) v.l0 |= b; else v.l1 |= b; }
  if (x == 2) { if (i < 64) v.h0 |= b; else v.h1 |= b; } } return v; }
static void emit(V a) { for (int i = 0; i < N; i++) { uint64_t b = 1ULL << (i & 63);
  uint64_t lo = i < 64 ? a.l0 : a.l1, hi = i < 64 ? a.h0 : a.h1; fputc(lo & b ? '1' : hi & b ? '2' : '0', fo); } fputc('\n', fo); }
static void record(V a) {
  int w = wt(a); if (w < 12 || w > WMAX) return;
  for (int j = 0; j < 4; j++) if (!nz(a, FR[j])) return;
  cnt[w]++; emit(a);
}
static long long nodes; static int skipA, skipB;
static void dfs(int s, int start, int depth, V acc) {
  for (int i = start; i < k; i++) {
    if (i == skipA || i == skipB) continue;
    V r = G[s][i];
    for (int val = 1; val <= 2; val++) {
      V a = vadd(acc, val == 1 ? r : vneg(r)); nodes++;
      record(a); if (depth + 1 < KMAX - 2) dfs(s, i + 1, depth + 1, a);
    }
  }
}
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); fo = fopen(argv[2], "w"); WMAX = atoi(argv[3]); KMAX = (WMAX - 2) / 2; char buf[256];
  if (WMAX != 2 * KMAX + 2) { printf("WMAX must be even\n"); return 1; }
  if (fscanf(f, "%d %d", &k, &ks) != 2) return 1;
  for (int s = 0; s < 2; s++) for (int i = 0; i < k; i++) if (fscanf(f, "%d", &I[s][i]) != 1) return 1;
  for (int j = 0; j < 4; j++) if (fscanf(f, "%d", &FP[j]) != 1) return 1;
  for (int j = 0; j < 4; j++) if (fscanf(f, "%d", &FR[j]) != 1) return 1;
  for (int s = 0; s < 2; s++) for (int i = 0; i < k; i++) { if (fscanf(f, "%s", buf) != 1) return 1; G[s][i] = fromstr(buf); }
  for (int i = 0; i < ks; i++) { if (fscanf(f, "%s", buf) != 1) return 1; SB[i] = fromstr(buf); }
  for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) {
    uint64_t al = a == 1, ah = a == 2, bl = b == 1, bh = b == 2; int c = (a + b) % 3;
    if ((addlo(al, ah, bl, bh) & 1) != (c == 1) || (addhi(al, ah, bl, bh) & 1) != (c == 2)) { printf("add bug\n"); return 2; } }
  V z = {0,0,0,0};
  for (int ph = 0; ph < 2; ph++) {
    nodes = 0; skipA = FP[2 * ph]; skipB = FP[2 * ph + 1];
    V base = G[ph][skipA];                       /* first forced position: value 1 */
    for (int vb = 1; vb <= 2; vb++) {            /* second forced position: 1 or 2 */
      V b2 = vadd(base, vb == 1 ? G[ph][skipB] : vneg(G[ph][skipB]));
      nodes++; record(b2); dfs(ph, 0, 0, b2);
    }
    printf("phase %d nodes %lld\n", ph + 1, nodes); fflush(stdout);
  }
  { int c[40] = {0}; V acc = z; long long n3 = 0;
    for (;;) { int i = 0;
      while (i < ks && c[i] == 2) { c[i] = 0; acc = vadd(acc, SB[i]); i++; }
      if (i == ks) break;
      c[i]++; acc = vadd(acc, SB[i]); n3++; record(acc); }
    printf("phase 3 words %lld\n", n3); }
  for (int w = 12; w <= WMAX; w++) printf("hits weight %d: %lld\n", w, cnt[w]);
  fclose(fo); return 0;
}
