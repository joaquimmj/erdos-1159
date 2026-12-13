/* Gaussian elimination over a finite field given by tables (q <= 256).
   M: nr x (nc+1) uint8, row-major; last column = right-hand side.
   add, mul: q*q tables; neg, inv: q tables.
   Returns rank of A in *rankA, consistency flag as return value (1 = solvable);
   on success sol[0..nc-1] holds one solution (free variables = 0). */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
int gelim(int nr, int nc, uint8_t *M, int q, const uint8_t *add, const uint8_t *mul,
          const uint8_t *neg, const uint8_t *inv, int *rankA, uint8_t *sol) {
    int W = nc + 1, r = 0;
    int *pivcol = malloc(sizeof(int) * (nr + 1));
    uint8_t *tmp = malloc(W);
    for (int c = 0; c < nc && r < nr; c++) {
        int pr = -1;
        for (int i = r; i < nr; i++) if (M[(size_t)i * W + c]) { pr = i; break; }
        if (pr < 0) continue;
        if (pr != r) { memcpy(tmp, M + (size_t)pr * W, W); memcpy(M + (size_t)pr * W, M + (size_t)r * W, W); memcpy(M + (size_t)r * W, tmp, W); }
        uint8_t *R = M + (size_t)r * W;
        uint8_t iv = inv[R[c]];
        const uint8_t *mi = mul + iv * q;
        for (int j = c; j < W; j++) R[j] = mi[R[j]];
        for (int i = 0; i < nr; i++) {
            if (i == r) continue;
            uint8_t *X = M + (size_t)i * W;
            uint8_t f = X[c];
            if (!f) continue;
            const uint8_t *mf = mul + neg[f] * q;
            for (int j = c; j < W; j++) if (R[j]) X[j] = add[X[j] * q + mf[R[j]]];
        }
        pivcol[r++] = c;
    }
    *rankA = r;
    int ok = 1;
    for (int i = r; i < nr; i++) if (M[(size_t)i * W + nc]) { ok = 0; break; }
    if (ok) { memset(sol, 0, nc); for (int i = 0; i < r; i++) sol[pivcol[i]] = M[(size_t)i * W + nc]; }
    free(pivcol); free(tmp);
    return ok;
}
