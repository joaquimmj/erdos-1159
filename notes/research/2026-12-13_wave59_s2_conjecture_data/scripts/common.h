/* shared GF(q) table reader for W59-S2-data C programs */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int q, *ADD, *MUL, *INV, *LOG, *EXP, *NEG;
static int n, (*S)[3];
#define A(a,b) ADD[(a)*q+(b)]
#define M(a,b) MUL[(a)*q+(b)]
static void read_input(const char *path) {
    FILE *f = fopen(path, "r"); if (!f) { perror(path); exit(1); }
    if (fscanf(f, "%d", &q) != 1) exit(2);
    ADD = malloc(sizeof(int)*q*q); MUL = malloc(sizeof(int)*q*q);
    INV = malloc(sizeof(int)*q); LOG = malloc(sizeof(int)*q); EXP = malloc(sizeof(int)*q); NEG = malloc(sizeof(int)*q);
    for (int i = 0; i < q*q; i++) if (fscanf(f, "%d", &ADD[i]) != 1) exit(2);
    for (int i = 0; i < q*q; i++) if (fscanf(f, "%d", &MUL[i]) != 1) exit(2);
    for (int i = 0; i < q; i++) if (fscanf(f, "%d", &INV[i]) != 1) exit(2);
    for (int i = 0; i < q; i++) if (fscanf(f, "%d", &LOG[i]) != 1) exit(2);
    for (int i = 0; i < q-1; i++) if (fscanf(f, "%d", &EXP[i]) != 1) exit(2);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) if (A(a,b) == 0) NEG[a] = b;
    if (fscanf(f, "%d", &n) != 1) exit(2);
    S = malloc(sizeof(int[3]) * (n > 0 ? n : 1));
    for (int i = 0; i < n; i++) if (fscanf(f, "%d %d %d", &S[i][0], &S[i][1], &S[i][2]) != 3) exit(2);
    fclose(f);
}
static inline int SUB(int a, int b) { return A(a, NEG[b]); }
/* normalise: first nonzero coordinate = 1; returns code (x*q+y)*q+z, or -1 for zero vector */
static inline int ncode(int x, int y, int z) {
    int c;
    if (x) { c = INV[x]; return (q + M(c,y))*q + M(c,z); }  /* x=1 */
    if (y) { c = INV[y]; return (0*q + 1)*q + M(c,z); }
    if (z) return 1;
    return -1;
}
/* note: code for x=1 is (1*q + y)*q + z */
static inline int code_of(const int *v) { return ncode(v[0], v[1], v[2]); }
static uint64_t rng_state = 88172645463325252ULL;
static inline uint64_t rnd(void) { rng_state ^= rng_state << 13; rng_state ^= rng_state >> 7; rng_state ^= rng_state << 17; return rng_state; }
