/* Exhaustive search for plane quartics over F_q (q prime) whose F_q-points block every line.
 *
 * Reduction (see README): a cap-4 blocking set has a 4-secant (q >= 5), so after PGL(3,q) any
 * such quartic is f = h_l(x,y) + z*g(x,y,z), h_l = x y (x-y)(x-l y), l a representative of the
 * S3-orbit of the cross-ratio, g a cubic with coeff(x^3 z) = coeff(y^3 z) = 0 (translations
 * x->x+az, y->y+bz) and (u,v) = (coeff x^2yz, coeff xy^2z) in {(0,0),(0,1),(1,t)} (scaling z->cz).
 * All other 6 coefficients of g run over F_q^6.
 *
 * usage: quartic q [lam_index|-1] [chunk nchunks]   (chunks split the (u,v,c1) loop)
 * prints: hits (blocking AND every line <= 4 points), and the best near-misses
 * (fewest lines missed, every line <= 4 points).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int q, NP;
static int P[400][3];
static uint64_t LM[400][8];       /* lines through point i, bitmask over line index */
static uint64_t ALL[8];
static int W;                      /* words */

static int norm3(int *v) {
    for (int i = 0; i < 3; i++) if (v[i] % q) {
        int a = v[i] % q, inv = 1;
        for (int k = 0; k < q - 2; k++) inv = inv * a % q;
        for (int j = 0; j < 3; j++) v[j] = v[j] * inv % q;
        return 1;
    }
    return 0;
}

static long long nhits = 0, ntested = 0;
static int best = 1 << 30, T = 0;
static long long CE = 0, nchk = 0;
static long long missHist[400];

/* full check of the zero set of f given by 15 coeffs over monomials x^i y^j z^k (i+j+k=4) */
static int coef[5][5]; /* coef[i][j], k = 4-i-j */
static int evalf(const int *p) {
    long long s = 0;
    for (int i = 0; i <= 4; i++) for (int j = 0; i + j <= 4; j++) if (coef[i][j]) {
        long long m = coef[i][j];
        for (int a = 0; a < i; a++) m = m * p[0] % q;
        for (int a = 0; a < j; a++) m = m * p[1] % q;
        for (int a = 0; a < 4 - i - j; a++) m = m * p[2] % q;
        s += m;
    }
    return (int)(s % q);
}

/* returns number of lines missed, or -1 if some line has >= 5 points */
static int fullcheck(int print) {
    int inS[400], cnt[400];
    memset(cnt, 0, sizeof cnt);
    int n = 0;
    for (int i = 0; i < NP; i++) { inS[i] = evalf(P[i]) == 0; n += inS[i]; }
    for (int L = 0; L < NP; L++) for (int i = 0; i < NP; i++)
        if (inS[i] && (P[L][0] * P[i][0] + P[L][1] * P[i][1] + P[L][2] * P[i][2]) % q == 0) cnt[L]++;
    int miss = 0, mx = 0;
    for (int L = 0; L < NP; L++) { if (!cnt[L]) miss++; if (cnt[L] > mx) mx = cnt[L]; }
    if (mx > 4) return -1;
    if (print) {
        printf("%s n=%d miss=%d coeffs(x^i y^j z^k):", miss ? "NEAR" : "HIT", n, miss);
        for (int i = 4; i >= 0; i--) for (int j = 4 - i; j >= 0; j--) if (coef[i][j]) printf(" %d*x%dy%dz%d", coef[i][j], i, j, 4 - i - j);
        printf("\n");
        if (miss <= T || !miss) { printf("POINTS"); for (int i = 0; i < NP; i++) if (inS[i]) printf(" %d,%d,%d", P[i][0], P[i][1], P[i][2]); printf("\n"); }
        fflush(stdout);
    }
    return miss;
}

int main(int argc, char **argv) {
    q = atoi(argv[1]);
    int lamsel = argc > 2 ? atoi(argv[2]) : -1;
    int chunk = argc > 4 ? atoi(argv[3]) : 0, nch = argc > 4 ? atoi(argv[4]) : 1;
    if (getenv("CHECK_EVERY")) CE = atoll(getenv("CHECK_EVERY"));
    if (getenv("NEAR_T")) T = atoi(getenv("NEAR_T"));
    NP = 0;
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) for (int c = 0; c < q; c++) {
        int v[3] = {a, b, c};
        if (!norm3(v)) continue;
        if (v[0] == a && v[1] == b && v[2] == c) { memcpy(P[NP], v, sizeof v); NP++; }
    }
    if (NP != q * q + q + 1) { fprintf(stderr, "bad NP\n"); return 1; }
    W = (NP + 63) / 64;
    memset(LM, 0, sizeof LM); memset(ALL, 0, sizeof ALL);
    for (int L = 0; L < NP; L++) { ALL[L >> 6] |= 1ULL << (L & 63);
        for (int i = 0; i < NP; i++) if ((P[L][0] * P[i][0] + P[L][1] * P[i][1] + P[L][2] * P[i][2]) % q == 0) LM[i][L >> 6] |= 1ULL << (L & 63); }
    /* affine points (x,y,1) and the points at infinity (z=0) */
    int naff = 0, aff[400]; uint64_t INF[8] = {0};
    static int ax[400], ay[400]; /* affine coordinates (x,y,1) of aff[k] */
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) {
        int v[3] = {x, y, 1}; norm3(v);
        for (int i = 0; i < NP; i++) if (P[i][0] == v[0] && P[i][1] == v[1] && P[i][2] == v[2]) { ax[naff] = x; ay[naff] = y; aff[naff++] = i; }
    }
    if (naff != q * q) { fprintf(stderr, "bad naff\n"); return 1; }
    /* lambda orbit representatives under the cross-ratio S3 */
    int lamrep[64], nl = 0, seen[64] = {0};
    int inv[64]; for (int a = 1; a < q; a++) for (int b = 1; b < q; b++) if (a * b % q == 1) inv[a] = b;
    for (int l = 2; l < q; l++) if (!seen[l]) {
        int o[6] = {l, inv[l], (1 - l + q) % q, inv[(1 - l + q) % q], l * inv[(l - 1 + q) % q] % q, (l - 1) * inv[l] % q};
        for (int k = 0; k < 6; k++) seen[o[k]] = 1;
        lamrep[nl++] = l;
    }
    fprintf(stderr, "q=%d NP=%d lambda reps:", q, NP); for (int k = 0; k < nl; k++) fprintf(stderr, " %d", lamrep[k]); fprintf(stderr, "\n");
    /* (u,v) list */
    int uv[64][2], nuv = 0;
    uv[nuv][0] = 0; uv[nuv][1] = 0; nuv++; uv[nuv][0] = 0; uv[nuv][1] = 1; nuv++;
    for (int t = 0; t < q; t++) { uv[nuv][0] = 1; uv[nuv][1] = t; nuv++; }
    /* precompute affine monomials: x^2, xy, y^2, x, y; and h, x^2y, xy^2 */
    static int mx2[400], mxy[400], my2[400], mx[400], my[400], mx2y[400], mxy2[400], hx[400];
    for (int k = 0; k < naff; k++) { int x = ax[k], y = ay[k];
        mx2[k] = x * x % q; mxy[k] = x * y % q; my2[k] = y * y % q; mx[k] = x; my[k] = y;
        mx2y[k] = x * x * y % q; mxy2[k] = x * y * y % q; }
    for (int li = 0; li < nl; li++) {
        if (lamsel >= 0 && li != lamsel) continue;
        int l = lamrep[li];
        /* points at infinity of h: (0:1:0),(1:0:0),(1:1:0),(l:1:0) */
        memset(INF, 0, sizeof INF);
        for (int i = 0; i < NP; i++) if (P[i][2] == 0) { int x = P[i][0], y = P[i][1];
            if ((x * y % q) * ((x - y + q) % q) % q * ((x - l * y % q + q) % q) % q == 0) for (int w = 0; w < W; w++) INF[w] |= LM[i][w]; }
        for (int k = 0; k < naff; k++) { int x = mx[k], y = my[k];
            hx[k] = (x * y % q) * ((x - y + q) % q) % q * ((x - l * y % q + q) % q) % q; }
        long long job = 0;
        for (int iuv = 0; iuv < nuv; iuv++) for (int c1 = 0; c1 < q; c1++) {
            if (job++ % nch != chunk) continue;
            int u = uv[iuv][0], v = uv[iuv][1];
            for (int c2 = 0; c2 < q; c2++) for (int c3 = 0; c3 < q; c3++) for (int c4 = 0; c4 < q; c4++) for (int c5 = 0; c5 < q; c5++) {
                /* affine value without the z^4 term: f(x,y,1) = h + u x^2y + v xy^2 + c1 x^2 + c2 xy + c3 y^2 + c4 x + c5 y + c6 */
                uint64_t B[32][8]; memset(B, 0, sizeof(uint64_t) * 8 * q);
                for (int k = 0; k < naff; k++) {
                    int val = (hx[k] + u * mx2y[k] + v * mxy2[k] + c1 * mx2[k] + c2 * mxy[k] + c3 * my2[k] + c4 * mx[k] + c5 * my[k]) % q;
                    uint64_t *b = B[val], *m = LM[aff[k]];
                    for (int w = 0; w < W; w++) b[w] |= m[w];
                }
                for (int c6 = 0; c6 < q; c6++) {
                    uint64_t *b = B[(q - c6) % q];
                    int miss = 0;
                    for (int w = 0; w < W; w++) miss += __builtin_popcountll(ALL[w] & ~(b[w] | INF[w]));
                    ntested++;
                    missHist[miss]++;
                    if (CE && ntested % CE == 0) { /* self-check: bucket miss count == direct evaluation */
                        memset(coef, 0, sizeof coef);
                        coef[3][1] = 1; coef[2][2] = (q - (1 + l) % q) % q; coef[1][3] = l;
                        coef[2][1] = u; coef[1][2] = v; coef[2][0] = c1; coef[1][1] = c2; coef[0][2] = c3;
                        coef[1][0] = c4; coef[0][1] = c5; coef[0][0] = c6;
                        int r = fullcheck(0); nchk++;
                        if (r >= 0 && r != miss) { fprintf(stderr, "SELFCHECK FAIL %d %d\n", r, miss); exit(2); }
                    }
                    if (miss <= best || miss <= T) {
                        memset(coef, 0, sizeof coef);
                        /* h = x^3y - (1+l)x^2y^2 + l xy^3 */
                        coef[3][1] = 1; coef[2][2] = (q - (1 + l) % q) % q; coef[1][3] = l;
                        coef[2][1] = u; coef[1][2] = v; coef[2][0] = c1; coef[1][1] = c2; coef[0][2] = c3;
                        coef[1][0] = c4; coef[0][1] = c5; coef[0][0] = c6;
                        int r = fullcheck(0);
                        if (r >= 0) {
                            if (r == 0) nhits++;
                            if (r < best || (r == 0 && nhits <= 20) || r <= T) { if (r < best) best = r; fullcheck(1); }
                        }
                    }
                }
            }
        }
        fprintf(stderr, "lambda=%d done, tested=%lld hits=%lld best=%d\n", l, ntested, nhits, best);
    }
    printf("SUMMARY q=%d lamsel=%d chunk=%d/%d tested=%lld hits=%lld best_miss_cap4=%d selfchecks=%lld\n", q, lamsel, chunk, nch, ntested, nhits, best, nchk);
    printf("MISSHIST(any cap)"); for (int i = 0; i < 400; i++) if (missHist[i]) printf(" %d:%lld", i, missHist[i]); printf("\n");
    return 0;
}
