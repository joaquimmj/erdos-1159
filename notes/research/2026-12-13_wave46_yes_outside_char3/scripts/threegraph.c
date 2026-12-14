/* Exact three-graph search (the char-2 S_B shape and its analogues).
 * S = graph(x^k) U graph(a2 x^k + c2) U graph(a3 x^k + c3) U I, I subset of l_inf optimal
 * (slope point added iff some line of that slope misses the affine part; if I is empty,
 * one point of l_inf is added).  WLOG a1 = 1, c1 = 0 (y-scaling, y-translation).
 * With mode "lin" the graphs are x^k, a2 x^k + b2 x, a3 x^k + b3 x instead.
 * Usage: threegraph tables.bin k1,k2,... maxcap [lin]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q;
static int *ADD, *MUL, *NEG, *SUB;
#define A(i,j) ADD[(i)*q+(j)]
#define M(i,j) MUL[(i)*q+(j)]

int main(int argc, char **argv) {
    FILE *fh = fopen(argv[1], "rb");
    int hdr[3]; if (fread(hdr, 4, 3, fh) != 3) return 1;
    q = hdr[0];
    ADD = malloc(sizeof(int) * q * q); MUL = malloc(sizeof(int) * q * q);
    if (fread(ADD, 4, q * q, fh) != (size_t)(q * q)) return 1;
    if (fread(MUL, 4, q * q, fh) != (size_t)(q * q)) return 1;
    fclose(fh);
    NEG = malloc(sizeof(int) * q); SUB = malloc(sizeof(int) * q * q);
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (A(i, j) == 0) NEG[i] = j;
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) SUB[i * q + j] = A(i, NEG[j]);
    int ks[128], nk = 0;
    { char *s = strdup(argv[2]); for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) ks[nk++] = atoi(t); }
    int maxcap = atoi(argv[3]);
    int lin = argc > 4 && !strcmp(argv[4], "lin");
    int *hx = malloc(sizeof(int) * q), *cnt = malloc(sizeof(int) * q);
    int ys[4096][3], ny[4096];
    for (int ik = 0; ik < nk; ik++) {
        int k = ks[ik];
        for (int x = 0; x < q; x++) { int r = 1; for (int i = 0; i < k; i++) r = M(r, x); hx[x] = r; }
        int best = maxcap + 1; long count = 0; int ex[4] = {0};
        for (int a2 = 1; a2 < q; a2++) for (int u2 = 0; u2 < q; u2++)
        for (int a3 = a2; a3 < q; a3++) for (int u3 = 0; u3 < q; u3++) {
            if (a3 == a2 && u3 <= u2) continue;
            /* build occupancy */
            for (int x = 0; x < q; x++) {
                int y1 = hx[x];
                int y2 = lin ? A(M(a2, hx[x]), M(u2, x)) : A(M(a2, hx[x]), u2);
                int y3 = lin ? A(M(a3, hx[x]), M(u3, x)) : A(M(a3, hx[x]), u3);
                int n = 0; ys[x][n++] = y1;
                if (y2 != y1) ys[x][n++] = y2;
                if (y3 != y1 && y3 != y2) ys[x][n++] = y3;
                ny[x] = n;
            }
            int vmax = 0; for (int x = 0; x < q; x++) if (ny[x] > vmax) vmax = ny[x];
            if (vmax > best) continue;
            int cap = vmax, nI = 0, minslope = 99, ok = 1;
            for (int m = 0; m < q && ok; m++) {
                memset(cnt, 0, sizeof(int) * q);
                for (int x = 0; x < q; x++) { int mx = M(m, x); for (int j = 0; j < ny[x]; j++) cnt[SUB[ys[x][j] * q + mx]]++; }
                int mxl = 0, zero = 0;
                for (int b = 0; b < q; b++) { if (cnt[b] > mxl) mxl = cnt[b]; if (!cnt[b]) zero = 1; }
                if (zero) nI++;
                if (mxl + zero > cap) cap = mxl + zero;
                if (mxl < minslope) minslope = mxl;
                if (cap > best || nI > best) ok = 0;
            }
            if (!ok) continue;
            if (nI == 0) { int add = vmax + 1; if (minslope + 1 < add) add = minslope + 1; if (add > cap) cap = add; }
            if (nI > cap) cap = nI;
            if (cap < best) { best = cap; count = 0; }
            if (cap == best) { count++; if (count == 1) { ex[0] = a2; ex[1] = u2; ex[2] = a3; ex[3] = u3; } }
        }
        if (best <= maxcap)
            printf("q=%d k=%d %s bestcap=%d count=%ld example a2=%d u2=%d a3=%d u3=%d\n", q, k, lin ? "lin" : "aff", best, count, ex[0], ex[1], ex[2], ex[3]);
        else
            printf("q=%d k=%d %s bestcap>%d\n", q, k, lin ? "lin" : "aff", maxcap);
        fflush(stdout);
    }
    return 0;
}
