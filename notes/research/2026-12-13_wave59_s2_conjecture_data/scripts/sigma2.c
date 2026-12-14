/* sigma.c — approximate automorphisms of a point set S in PG(2,q).
 * For collineations g in PGL(3,q) (linear part only), ov(g) = |S ∩ g^{-1}S|.
 * Method: for a base 4-tuple B of S in general position, every g with B ⊂ S ∩ g^{-1}S is
 * found by enumerating all ordered general-position 4-tuples T of S (g(B) = T).
 * Deterministic part: S is split greedily into disjoint general-position 4-tuples B_1..B_b; every g
 * with |S \ g^{-1}S| < b is found (it leaves some B_i inside S ∩ g^{-1}S).  Random part: R extra
 * random bases (probabilistic detection of smaller overlaps).
 * Output: n, b, certified threshold, max overlap over g != 1 found, number of distinct g != 1 with
 * ov = n (automorphisms, exact), number found with ov >= n/2, histogram of top overlaps.
 * usage: sigma input.txt R seed
 */
#include "common.h"
static int *idx;   /* code -> index in S or -1 */
static int det3(const int m[3][3]) {
    int t1 = M(m[0][0], SUB(M(m[1][1], m[2][2]), M(m[1][2], m[2][1])));
    int t2 = M(m[0][1], SUB(M(m[1][0], m[2][2]), M(m[1][2], m[2][0])));
    int t3 = M(m[0][2], SUB(M(m[1][0], m[2][1]), M(m[1][1], m[2][0])));
    return A(SUB(t1, t2), t3);
}
/* inverse up to scalar: adjugate (det != 0 assumed) */
static void adj3(const int m[3][3], int r[3][3]) {
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
        int a = (j+1)%3, b = (j+2)%3, c = (i+1)%3, d = (i+2)%3;
        r[i][j] = SUB(M(m[a][c], m[b][d]), M(m[a][d], m[b][c]));
    }
}
static void mv(const int m[3][3], const int *v, int *o) {
    for (int i = 0; i < 3; i++) o[i] = A(A(M(m[i][0], v[0]), M(m[i][1], v[1])), M(m[i][2], v[2]));
}
static void mm(const int a[3][3], const int b[3][3], int r[3][3]) {
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++)
        r[i][j] = A(A(M(a[i][0], b[0][j]), M(a[i][1], b[1][j])), M(a[i][2], b[2][j]));
}
/* frame matrix: columns lam_i * P_i with P4 = sum lam_i P_i; returns 0 if not general position */
static int frame(const int *P1, const int *P2, const int *P3, const int *P4, int F[3][3]) {
    int m[3][3], ad[3][3], lam[3];
    for (int i = 0; i < 3; i++) { m[i][0] = P1[i]; m[i][1] = P2[i]; m[i][2] = P3[i]; }
    int d = det3(m); if (!d) return 0;
    adj3(m, ad); mv(ad, P4, lam);
    if (!lam[0] || !lam[1] || !lam[2]) return 0;
    for (int i = 0; i < 3; i++) { F[i][0] = M(lam[0], P1[i]); F[i][1] = M(lam[1], P2[i]); F[i][2] = M(lam[2], P3[i]); }
    return 1;
}
#define HCAP (1<<22)
static uint64_t *hkey; static int *hval; static int hcount = 0;
static uint64_t gkey(int g[3][3]) {
    /* normalise first nonzero entry to 1 */
    int c = 0; for (int i = 0; i < 9 && !c; i++) if (g[i/3][i%3]) c = INV[g[i/3][i%3]];
    uint64_t k = 0; for (int i = 0; i < 9; i++) k = k * (uint64_t)q + (uint64_t)M(c, g[i/3][i%3]);
    return k + 1;
}
static void hput(uint64_t k, int ov) {
    uint64_t h = (k * 0x9E3779B97F4A7C15ULL) >> 42; 
    while (hkey[h]) { if (hkey[h] == k) return; h = (h + 1) & (HCAP - 1); }
    if (hcount > HCAP/2) return;
    hkey[h] = k; hval[h] = ov; hcount++;
}
int main(int argc, char **argv) {
    read_input(argv[1]);
    int R = argc > 2 ? atoi(argv[2]) : 20; rng_state ^= (argc > 3 ? atoll(argv[3]) : 1) * 2654435761ULL;
    int thr = argc > 4 ? atoi(argv[4]) : (n + 1) / 2;   /* record g with ov >= thr */
    idx = malloc(sizeof(int) * q * q * q); for (int i = 0; i < q*q*q; i++) idx[i] = -1;
    for (int i = 0; i < n; i++) idx[code_of(S[i])] = i;
    hkey = calloc(HCAP, sizeof(uint64_t)); hval = calloc(HCAP, sizeof(int));
    /* greedy disjoint general-position blocks */
    int *perm = malloc(sizeof(int) * n), *used = calloc(n, sizeof(int));
    for (int i = 0; i < n; i++) perm[i] = i;
    for (int i = n - 1; i > 0; i--) { int j = rnd() % (i + 1); int t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
    int nb = 0, (*bases)[4] = malloc(sizeof(int[4]) * (n / 4 + R + 1));
    for (int a = 0; a < n; a++) { if (used[perm[a]]) continue;
      for (int b = a+1; b < n; b++) { if (used[perm[b]]) continue;
        for (int c = b+1; c < n; c++) { if (used[perm[c]]) continue;
          for (int d = c+1; d < n; d++) { if (used[perm[d]]) continue;
            int Fm[3][3];
            if (frame(S[perm[a]], S[perm[b]], S[perm[c]], S[perm[d]], Fm)) {
                bases[nb][0] = perm[a]; bases[nb][1] = perm[b]; bases[nb][2] = perm[c]; bases[nb][3] = perm[d];
                used[perm[a]] = used[perm[b]] = used[perm[c]] = used[perm[d]] = 1; nb++; goto nexta; }
          } } }
      nexta:;
    }
    int ndet = nb;
    for (int r = 0; r < R; r++) {
        int Fm[3][3], t[4];
        do { for (int k = 0; k < 4; k++) t[k] = rnd() % n; }
        while (t[0]==t[1]||t[0]==t[2]||t[0]==t[3]||t[1]==t[2]||t[1]==t[3]||t[2]==t[3]||!frame(S[t[0]],S[t[1]],S[t[2]],S[t[3]],Fm));
        memcpy(bases[nb++], t, sizeof t);
    }
    /* precompute frames of ordered target triples: adjugate of [T1 T2 T3] */
    int maxov = 0; long nauto = 0;
    int hist[4096]; memset(hist, 0, sizeof hist);
    for (int bi = 0; bi < nb; bi++) {
        int *B = bases[bi], FB[3][3], FBi[3][3];
        frame(S[B[0]], S[B[1]], S[B[2]], S[B[3]], FB); adj3(FB, FBi);
        for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) { if (b == a) continue;
          for (int c = 0; c < n; c++) { if (c == a || c == b) continue;
            int m[3][3], ad[3][3];
            for (int i = 0; i < 3; i++) { m[i][0] = S[a][i]; m[i][1] = S[b][i]; m[i][2] = S[c][i]; }
            if (!det3(m)) continue;
            adj3(m, ad);
            for (int d = 0; d < n; d++) { if (d == a || d == b || d == c) continue;
                int lam[3]; mv(ad, S[d], lam);
                if (!lam[0] || !lam[1] || !lam[2]) continue;
                int FT[3][3], g[3][3];
                for (int i = 0; i < 3; i++) { FT[i][0] = M(lam[0], S[a][i]); FT[i][1] = M(lam[1], S[b][i]); FT[i][2] = M(lam[2], S[c][i]); }
                mm(FT, FBi, g);
                /* identity check (scalar matrix) */
                if (!g[0][1] && !g[0][2] && !g[1][0] && !g[1][2] && !g[2][0] && !g[2][1] && g[0][0] == g[1][1] && g[1][1] == g[2][2]) continue;
                int ov = 4, miss = 0, budget = n - thr;
                for (int k = 0; k < n; k++) {
                    if (k == B[0] || k == B[1] || k == B[2] || k == B[3]) continue;
                    int o[3]; mv(g, S[k], o);
                    if (idx[code_of(o)] >= 0) ov++; else if (++miss > budget) break;
                }
                if (miss > budget) continue;
                hput(gkey(g), ov);
            } } }
    }
    for (int h = 0; h < HCAP; h++) if (hkey[h]) { int ov = hval[h]; if (ov > maxov) maxov = ov; if (ov == n) nauto++; hist[ov]++; }
    /* element orders of the nonidentity automorphisms (decoded from the hash keys) */
    { int ordh[100000]; memset(ordh, 0, sizeof ordh); int maxo = 0;
      for (int h = 0; h < HCAP; h++) if (hkey[h] && hval[h] == n) {
        uint64_t k = hkey[h] - 1; int g[3][3], x[3][3], y[3][3];
        for (int i = 8; i >= 0; i--) { g[i/3][i%3] = (int)(k % (uint64_t)q); k /= (uint64_t)q; }
        memcpy(x, g, sizeof g); int o = 1;
        while (o < 99999) { int sc = !x[0][1] && !x[0][2] && !x[1][0] && !x[1][2] && !x[2][0] && !x[2][1] && x[0][0] == x[1][1] && x[1][1] == x[2][2];
          if (sc) break; mm(x, g, y); memcpy(x, y, sizeof y); o++; }
        ordh[o]++; if (o > maxo) maxo = o; }
      printf("aut_orders"); for (int o = 1; o <= maxo; o++) if (ordh[o]) printf(" %d:%d", o, ordh[o]); printf("\n"); }
    printf("n %d q %d det_bases %d rand_bases %d certified_no_g_with_ov_gt %d (frac %.4f) thr %d\n",
           n, q, ndet, R, n - ndet, (double)(n - ndet) / n, thr);
    printf("found_ge_thr %d maxov %d maxfrac %.4f automorphisms_nonid %ld\n", hcount, maxov, (double)maxov / n, nauto);
    printf("hist");
    for (int k = n; k >= thr; k--) if (hist[k]) printf(" %d:%d", k, hist[k]);
    printf("\n");
    return 0;
}
