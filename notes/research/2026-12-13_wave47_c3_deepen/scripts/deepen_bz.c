/* Method 2 (exhaustive): counts ALL words of weight <= WMAX (=18) of a ternary [91,36] code given
   by two disjoint information sets I1, I2 (systematic generators) and a basis of the subcode
   vanishing on the remainder R (19 positions, rank 19).  Brouwer-Zimmermann coverage:
   a word of weight <= 18 has weight <= 8 on I1, or <= 8 on I2, or weight >= 9 on both,
   hence weight 0 on R.  Phase 1: messages on I1 of weight <= 8.  Phase 2: messages on I2 of
   weight <= 8, counted only if the word has weight >= 9 on I1.  Phase 3: all words of the
   subcode vanishing on R, counted only if weight >= 9 on I1 and on I2.  Words are counted
   individually (both scalar multiples).  All words of weight exactly 18 are written out.
   Bitsliced F_3 arithmetic on 91 coordinates (two uint64 pairs). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 91
#define WMAX 18
#define KMAX 8
typedef struct { uint64_t l0, l1, h0, h1; } V;  /* lo = [x==1], hi = [x==2]; bits 0..63 in *0, 64..90 in *1 */
static int k, ks; static V G[2][40], SB[40]; static int I[2][40];
static V MI1, MI2;  /* masks of I1, I2 */
static long long cnt[WMAX + 1]; static FILE *fo;
static inline uint64_t addlo(uint64_t al, uint64_t ah, uint64_t bl, uint64_t bh) {
  return (al & ~bl & ~bh) | (~al & ~ah & bl) | (ah & bh); }
static inline uint64_t addhi(uint64_t al, uint64_t ah, uint64_t bl, uint64_t bh) {
  return (ah & ~bl & ~bh) | (~al & ~ah & bh) | (al & bl); }
static inline V vadd(V a, V b) { V c;
  c.l0 = addlo(a.l0, a.h0, b.l0, b.h0); c.h0 = addhi(a.l0, a.h0, b.l0, b.h0);
  c.l1 = addlo(a.l1, a.h1, b.l1, b.h1); c.h1 = addhi(a.l1, a.h1, b.l1, b.h1); return c; }
static inline V vneg(V a) { V c = {a.h0, a.h1, a.l0, a.l1}; return c; }
static inline int wt(V a) { return __builtin_popcountll(a.l0 | a.h0) + __builtin_popcountll(a.l1 | a.h1); }
static inline int wtm(V a, V m) { return __builtin_popcountll((a.l0 | a.h0) & m.l0) + __builtin_popcountll((a.l1 | a.h1) & m.l1); }
static V fromstr(const char *s) { V v = {0,0,0,0}; for (int i = 0; i < N; i++) { int x = s[i]-'0';
  uint64_t b = 1ULL << (i & 63); if (x == 1) { if (i < 64) v.l0 |= b; else v.l1 |= b; }
  if (x == 2) { if (i < 64) v.h0 |= b; else v.h1 |= b; } } return v; }
static void emit(V a) { for (int i = 0; i < N; i++) { uint64_t b = 1ULL << (i & 63);
  uint64_t lo = i < 64 ? a.l0 : a.l1, hi = i < 64 ? a.h0 : a.h1; fputc(lo & b ? '1' : hi & b ? '2' : '0', fo); } fputc('\n', fo); }
static int phase;
static void record(V a) {
  int w = wt(a); if (w == 0 || w > WMAX) return;
  if (phase >= 2 && wtm(a, MI1) <= KMAX) return;
  if (phase == 3 && wtm(a, MI2) <= KMAX) return;
  cnt[w]++; if (w == WMAX) emit(a);
}
static long long nodes;
static void dfs(int s, int start, int depth, V acc) {
  for (int i = start; i < k; i++) {
    V r = G[s][i];
    for (int val = 1; val <= 2; val++) {
      V a = vadd(acc, val == 1 ? r : vneg(r)); nodes++;
      record(a); if (depth + 1 < KMAX) dfs(s, i + 1, depth + 1, a);
    }
  }
}
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); fo = fopen(argv[2], "w"); char buf[256];
  if (fscanf(f, "%d %d", &k, &ks) != 2) return 1;
  for (int s = 0; s < 2; s++) for (int i = 0; i < k; i++) if (fscanf(f, "%d", &I[s][i]) != 1) return 1;
  for (int s = 0; s < 2; s++) for (int i = 0; i < k; i++) { if (fscanf(f, "%s", buf) != 1) return 1; G[s][i] = fromstr(buf); }
  for (int i = 0; i < ks; i++) { if (fscanf(f, "%s", buf) != 1) return 1; SB[i] = fromstr(buf); }
  memset(&MI1, 0, sizeof MI1); memset(&MI2, 0, sizeof MI2);
  for (int i = 0; i < k; i++) { int c = I[0][i]; if (c < 64) MI1.l0 |= 1ULL << c; else MI1.l1 |= 1ULL << (c - 64);
                                 c = I[1][i]; if (c < 64) MI2.l0 |= 1ULL << c; else MI2.l1 |= 1ULL << (c - 64); }
  /* self-test of F_3 addition */
  for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) {
    uint64_t al = a == 1, ah = a == 2, bl = b == 1, bh = b == 2; int c = (a + b) % 3;
    if ((addlo(al, ah, bl, bh) & 1) != (c == 1) || (addhi(al, ah, bl, bh) & 1) != (c == 2)) { printf("add bug\n"); return 2; } }
  V z = {0,0,0,0};
  for (phase = 1; phase <= 2; phase++) { nodes = 0; dfs(phase - 1, 0, 0, z);
    printf("phase %d nodes %lld\n", phase, nodes); fflush(stdout); }
  /* phase 3: all 3^ks words of the subcode vanishing on R (odometer over coefficients) */
  phase = 3; { int c[40] = {0}; V acc = z; long long n3 = 0;
    for (;;) { int i = 0;
      while (i < ks && c[i] == 2) { c[i] = 0; acc = vadd(acc, SB[i]); i++; }  /* 2 -> 0 adds +1*row */
      if (i == ks) break;
      c[i]++; acc = vadd(acc, SB[i]); n3++; record(acc); }
    printf("phase 3 words %lld\n", n3); }
  for (int w = 1; w <= WMAX; w++) if (cnt[w]) printf("A_%d = %lld\n", w, cnt[w]);
  printf("words of weight < %d: %lld\n", WMAX, 0LL + ({ long long t = 0; for (int w = 1; w < WMAX; w++) t += cnt[w]; t; }));
  fclose(fo); return 0;
}
