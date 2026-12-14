/* Exact two-curve-graph search.
 * S = graph(f) U graph(g) U I, f(x) = x^k, g(x) = a x^l + b x + c (a != 0),
 * I a subset of the line at infinity chosen optimally:
 *   slope point (m) is in I iff some affine line of slope m misses both graphs;
 *   if I is empty, one point of l_inf is added (the one giving the smallest cap).
 * The cap of S (max line load) is then a function of (k,l,a,b,c) only.
 * WLOG f = x^k: y-scaling, x-scaling and shears (x,y) -> (x, y + ux + v) act on
 * the pair and preserve all loads.
 * Usage: twograph tables.bin k1,k2,... [prune_cap]
 * Output: one line per (k,l): best cap, number of (a,b,c) attaining it, example.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, P, R;
static int *ADD, *MUL, *NEG, *SUB;
#define A(i,j) ADD[(i)*q+(j)]
#define M(i,j) MUL[(i)*q+(j)]

static int powe(int x, int k) { int r = 1; for (int i = 0; i < k; i++) r = M(r, x); return r; }

int main(int argc, char **argv) {
    FILE *fh = fopen(argv[1], "rb");
    int hdr[3]; if (fread(hdr, 4, 3, fh) != 3) return 1;
    q = hdr[0]; P = hdr[1]; R = hdr[2];
    ADD = malloc(sizeof(int) * q * q); MUL = malloc(sizeof(int) * q * q);
    if (fread(ADD, 4, q * q, fh) != (size_t)(q * q)) return 1;
    if (fread(MUL, 4, q * q, fh) != (size_t)(q * q)) return 1;
    fclose(fh);
    NEG = malloc(sizeof(int) * q); SUB = malloc(sizeof(int) * q * q);
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (A(i, j) == 0) NEG[i] = j;
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) SUB[i * q + j] = A(i, NEG[j]);
    int ks[64], nk = 0;
    { char *s = strdup(argv[2]); for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) ks[nk++] = atoi(t); }
    int prune = argc > 3 ? atoi(argv[3]) : 99;
    int *pw = malloc(sizeof(int) * q);
    int *F = malloc(sizeof(int) * q * q);      /* F[m][beta] = #{x: x^k - m x = beta} */
    int *T = malloc(sizeof(int) * q * q);      /* T[m'][v] = #{x: a x^l + m' x = v} */
    int *fx = malloc(sizeof(int) * q), *hx = malloc(sizeof(int) * q);
    int *corr = calloc(q, sizeof(int)), *O = malloc(sizeof(int) * q);
    int *slopecap = malloc(sizeof(int) * q);
    for (int ik = 0; ik < nk; ik++) for (int il = 0; il < nk; il++) {
        int k = ks[ik], l = ks[il];
        for (int x = 0; x < q; x++) fx[x] = powe(x, k);
        memset(F, 0, sizeof(int) * q * q);
        for (int m = 0; m < q; m++) for (int x = 0; x < q; x++) F[m * q + SUB[fx[x] * q + M(m, x)]]++;
        int best = prune + 1; long cnt = 0; int ex[5] = {0};
        for (int a = 1; a < q; a++) {
            for (int x = 0; x < q; x++) hx[x] = M(a, powe(x, l));
            memset(T, 0, sizeof(int) * q * q);
            for (int mp = 0; mp < q; mp++) for (int x = 0; x < q; x++) T[mp * q + A(hx[x], M(mp, x))]++;
            for (int b = 0; b < q; b++) for (int c = 0; c < q; c++) {
                int no = 0;
                for (int x = 0; x < q; x++) { int gx = A(A(hx[x], M(b, x)), c); if (gx == fx[x]) O[no++] = x; }
                if (no == q) continue; /* identical graphs */
                int capv = 2 - 0; /* vertical lines: 2 or 1 */
                int vmax = (no < q) ? 2 : 1; /* some x with distinct values */
                int nI = 0, ok = 1, cap = vmax, minslope = 99;
                for (int m = 0; m < q && ok; m++) {
                    int mp = SUB[b * q + m];
                    for (int i = 0; i < no; i++) corr[SUB[fx[O[i]] * q + M(m, O[i])]]++;
                    int mx = 0, zero = 0;
                    for (int be = 0; be < q; be++) {
                        int ld = F[m * q + be] + T[mp * q + SUB[be * q + c]] - corr[be];
                        if (ld > mx) mx = ld;
                        if (ld == 0) zero = 1;
                    }
                    for (int i = 0; i < no; i++) corr[SUB[fx[O[i]] * q + M(m, O[i])]] = 0;
                    int cm = mx + zero;
                    slopecap[m] = cm;
                    if (zero) nI++;
                    if (cm > cap) cap = cm;
                    if (mx < minslope) minslope = mx;
                    if (cap > best || nI > best) ok = 0;
                }
                (void)capv;
                if (!ok) continue;
                if (nI == 0) { /* add one point of l_inf */
                    int add = vmax + 1; if (minslope + 1 < add) add = minslope + 1;
                    if (add > cap) cap = add;
                }
                if (nI > cap) cap = nI;
                if (cap < best) { best = cap; cnt = 0; }
                if (cap == best) { cnt++; if (cnt == 1) { ex[0] = a; ex[1] = b; ex[2] = c; ex[3] = nI; ex[4] = no; } }
            }
        }
        if (best <= prune)
            printf("q=%d k=%d l=%d bestcap=%d count=%ld example a=%d b=%d c=%d |I|=%d overlap=%d size=%d\n",
                   q, k, l, best, cnt, ex[0], ex[1], ex[2], ex[3], ex[4], 2 * q - ex[4] + (ex[3] ? ex[3] : 1));
        else
            printf("q=%d k=%d l=%d bestcap>%d\n", q, k, l, prune);
        fflush(stdout);
    }
    return 0;
}
