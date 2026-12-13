/* curvemax.c -- richest plane curves of degree d through a point set S of PG(2,q).
 *
 * Method: pencils.  Pick k = N_d - 2 points of S (N_d = (d+1)(d+2)/2).  If they impose
 * independent conditions, the degree-d curves through them form a pencil {t f - g}.
 * Every other point of S lies on exactly one member (or on all: base point), so one pass
 * over S gives |S ∩ E| for all q+1 members E of the pencil.
 *
 * For each examined member we also compute m*(E) = #points of S on E that are NOT on a
 * line component of E (line components detected through pairs of S-points of E).
 *
 * Subset selection modes:
 *   0 all   : every k-subset of S                    (exact over curves whose S-points contain
 *                                                     k points imposing independent conditions)
 *   1 pig g : random partition of S into g parts, every k-subset inside a part
 *             (certifies: no such curve with >= (k-1)g+1 points of S, see memo)
 *   2 rand T: T uniformly random k-subsets
 *
 * Input (stdin): q ; add table (q*q) ; mul table (q*q) ; s ; s triples ; d mode param seed
 * Output: one line of key=value pairs, plus the best curve's S-points.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int q, s, d, N, K;
static int *ADD, *MUL, *NEG, *INV;
static int (*PT)[3];
static int *MONO;           /* s x N */
static int (*EXP)[3];       /* N exponent triples */

#define A(x, y) ADD[(x) * q + (y)]
#define M(x, y) MUL[(x) * q + (y)]

static uint64_t rs = 88172645463325252ULL;
static uint64_t xr(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

static int fpow(int x, int e) { int r = 1; while (e--) r = M(r, x); return r; }

static void monos(const int *P, int *out) {
    for (int i = 0; i < N; i++)
        out[i] = M(M(fpow(P[0], EXP[i][0]), fpow(P[1], EXP[i][1])), fpow(P[2], EXP[i][2]));
}

static int evalm(const int *h, const int *mono) {
    int v = 0;
    for (int i = 0; i < N; i++) if (h[i]) v = A(v, M(h[i], mono[i]));
    return v;
}

static int det3(const int *a, const int *b, const int *c) {
    int t1 = A(M(b[1], c[2]), NEG[M(b[2], c[1])]);
    int t2 = A(M(b[0], c[2]), NEG[M(b[2], c[0])]);
    int t3 = A(M(b[0], c[1]), NEG[M(b[1], c[0])]);
    return A(A(M(a[0], t1), NEG[M(a[1], t2)]), M(a[2], t3));
}

/* nullspace of k x N matrix; returns 1 and fills f,g if dim == 2 */
static int pencil(const int *idx, int *f, int *g) {
    static int Mx[16][16];
    int piv[16];
    for (int r = 0; r < K; r++) memcpy(Mx[r], MONO + idx[r] * N, N * sizeof(int));
    int rank = 0;
    int pivcol[16];
    for (int c = 0; c < N && rank < K; c++) {
        int pr = -1;
        for (int r = rank; r < K; r++) if (Mx[r][c]) { pr = r; break; }
        if (pr < 0) continue;
        if (pr != rank) { int tmp[16]; memcpy(tmp, Mx[pr], sizeof(tmp)); memcpy(Mx[pr], Mx[rank], sizeof(tmp)); memcpy(Mx[rank], tmp, sizeof(tmp)); }
        int iv = INV[Mx[rank][c]];
        for (int j = 0; j < N; j++) Mx[rank][j] = M(Mx[rank][j], iv);
        for (int r = 0; r < K; r++) if (r != rank && Mx[r][c]) {
            int fac = NEG[Mx[r][c]];
            for (int j = 0; j < N; j++) Mx[r][j] = A(Mx[r][j], M(fac, Mx[rank][j]));
        }
        pivcol[rank] = c; rank++;
    }
    if (rank != N - 2) return 0;
    int isp[16] = {0};
    for (int r = 0; r < rank; r++) isp[pivcol[r]] = 1;
    int fr[2], nf = 0;
    for (int c = 0; c < N; c++) if (!isp[c]) fr[nf++] = c;
    (void)piv;
    int *B[2] = {f, g};
    for (int b = 0; b < 2; b++) {
        memset(B[b], 0, N * sizeof(int));
        B[b][fr[b]] = 1;
        for (int r = 0; r < rank; r++) B[b][pivcol[r]] = NEG[Mx[r][fr[b]]];
    }
    return 1;
}

/* m*: points of the list not on a line component of h */
static int mstar(const int *h, const int *lst, int m) {
    static char rem[100000];
    memset(rem, 0, m);
    int pt[3], mono[16];
    for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) {
        if (rem[i] && rem[j]) continue;
        const int *a = PT[lst[i]], *b = PT[lst[j]];
        int ok = 1;
        for (int lam = 1; lam <= d - 1 + 1 && ok; lam++) {   /* a, b already zeros; need d-1 more */
            if (lam > d - 1) break;
            for (int c = 0; c < 3; c++) pt[c] = A(a[c], M(lam, b[c]));
            /* lam as field element: use element index lam (nonzero for lam < q); fine for d<=4 < q */
            monos(pt, mono);
            if (evalm(h, mono)) ok = 0;
        }
        if (!ok) continue;
        for (int t = 0; t < m; t++) if (!rem[t] && det3(a, b, PT[lst[t]]) == 0) rem[t] = 1;
    }
    int c = 0;
    for (int i = 0; i < m; i++) if (!rem[i]) c++;
    return c;
}

static long npen = 0, nskip = 0;
static int bestM = 0, bestS = 0, bestH[16];
static int *hist, *fv, *gv, *lst;
static long topdist[2000];

static void process(const int *idx) {
    int f[16], g[16];
    if (!pencil(idx, f, g)) { nskip++; return; }
    npen++;
    memset(hist, 0, (q + 1) * sizeof(int));
    int base = 0;
    for (int i = 0; i < s; i++) {
        int a = evalm(f, MONO + i * N), b = evalm(g, MONO + i * N);
        fv[i] = a; gv[i] = b;
        if (!a && !b) base++;
        else if (!a) hist[q]++;
        else hist[M(b, INV[a])]++;
    }
    int top = 0;
    for (int t = 0; t <= q; t++) if (hist[t] > top) top = hist[t];
    if (base + top > bestM) bestM = base + top;
    if (base + top < 2000) topdist[base + top]++;
    if (base + top <= bestS) return;
    for (int t = 0; t <= q; t++) {
        if (base + hist[t] <= bestS) continue;
        int h[16];
        if (t == q) memcpy(h, f, sizeof(h));
        else for (int i = 0; i < N; i++) h[i] = A(M(t, f[i]), NEG[g[i]]);
        int m = 0;
        for (int i = 0; i < s; i++) {
            int a = fv[i], b = gv[i];
            int on = (!a && !b) || (t == q ? !a : (a && M(b, INV[a]) == t));
            if (on) lst[m++] = i;
        }
        int ms = mstar(h, lst, m);
        if (ms > bestS) { bestS = ms; memcpy(bestH, h, sizeof(bestH)); }
    }
}

static int idxbuf[16];
static void combos(const int *arr, int n, int start, int depth) {
    if (depth == K) { process(idxbuf); return; }
    for (int i = start; i <= n - (K - depth); i++) { idxbuf[depth] = arr[i]; combos(arr, n, i + 1, depth + 1); }
}

int main(void) {
    if (scanf("%d", &q) != 1) return 1;
    ADD = malloc(sizeof(int) * q * q); MUL = malloc(sizeof(int) * q * q);
    for (int i = 0; i < q * q; i++) if (scanf("%d", &ADD[i]) != 1) return 1;
    for (int i = 0; i < q * q; i++) if (scanf("%d", &MUL[i]) != 1) return 1;
    NEG = malloc(sizeof(int) * q); INV = calloc(q, sizeof(int));
    for (int a = 0; a < q; a++) { for (int b = 0; b < q; b++) { if (A(a, b) == 0) NEG[a] = b; if (M(a, b) == 1) INV[a] = b; } }
    if (scanf("%d", &s) != 1) return 1;
    PT = malloc(sizeof(int[3]) * s);
    for (int i = 0; i < s; i++) if (scanf("%d %d %d", &PT[i][0], &PT[i][1], &PT[i][2]) != 3) return 1;
    int mode; long param; unsigned long seed;
    if (scanf("%d %d %ld %lu", &d, &mode, &param, &seed) != 4) return 1;
    rs ^= seed * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 10; i++) xr();
    N = (d + 1) * (d + 2) / 2; K = N - 2;
    EXP = malloc(sizeof(int[3]) * N);
    int n = 0;
    for (int i = d; i >= 0; i--) for (int j = d - i; j >= 0; j--) { EXP[n][0] = i; EXP[n][1] = j; EXP[n][2] = d - i - j; n++; }
    MONO = malloc(sizeof(int) * s * N);
    for (int i = 0; i < s; i++) monos(PT[i], MONO + i * N);
    hist = malloc(sizeof(int) * (q + 1)); fv = malloc(sizeof(int) * s); gv = malloc(sizeof(int) * s); lst = malloc(sizeof(int) * s);
    int *arr = malloc(sizeof(int) * s);
    for (int i = 0; i < s; i++) arr[i] = i;
    if (mode == 0) combos(arr, s, 0, 0);
    else if (mode == 1) {
        for (int i = s - 1; i > 0; i--) { int j = xr() % (i + 1); int t = arr[i]; arr[i] = arr[j]; arr[j] = t; }
        int gparts = (int)param, off = 0;
        for (int p = 0; p < gparts; p++) {
            int sz = s / gparts + (p < s % gparts);
            combos(arr + off, sz, 0, 0);
            off += sz;
        }
    } else {
        for (long t = 0; t < param; t++) {
            for (int i = 0; i < K; i++) { int j = i + xr() % (s - i); int tt = arr[i]; arr[i] = arr[j]; arr[j] = tt; idxbuf[i] = arr[i]; }
            process(idxbuf);
        }
    }
    printf("q=%d s=%d d=%d mode=%d param=%ld pencils=%ld skipped=%ld maxany=%d maxstar=%d\n", q, s, d, mode, param, npen, nskip, bestM, bestS);
    printf("topdist");
    for (int i = 0; i < 2000; i++) if (topdist[i]) printf(" %d:%ld", i, topdist[i]);
    printf("\ncurve");
    for (int i = 0; i < N; i++) printf(" %d", bestH[i]);
    printf("\n");
    return 0;
}
