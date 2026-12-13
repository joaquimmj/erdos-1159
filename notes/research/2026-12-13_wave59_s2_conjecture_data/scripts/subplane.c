/* subplane.c — richest subfield subplane PG(2,q0), q0^k = q: max |S ∩ pi| over subplanes pi that
 * contain a quadrangle of S (exhaustive over 4-subsets of S in general position).  Subplanes meeting
 * S in at most 3 points or in no quadrangle are not seen, so the reported max is exact when >= 4
 * points in general position are involved.  usage: subplane input.txt q0 */
#include "common.h"
static int *idx;
static int det3(int m[3][3]) {
    int t1 = M(m[0][0], SUB(M(m[1][1], m[2][2]), M(m[1][2], m[2][1])));
    int t2 = M(m[0][1], SUB(M(m[1][0], m[2][2]), M(m[1][2], m[2][0])));
    int t3 = M(m[0][2], SUB(M(m[1][0], m[2][1]), M(m[1][1], m[2][0])));
    return A(SUB(t1, t2), t3);
}
static void adj3(int m[3][3], int r[3][3]) {
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
        int a = (j+1)%3, b = (j+2)%3, c = (i+1)%3, d = (i+2)%3;
        r[i][j] = SUB(M(m[a][c], m[b][d]), M(m[a][d], m[b][c])); }
}
int main(int argc, char **argv) {
    read_input(argv[1]); int q0 = atoi(argv[2]);
    idx = malloc(sizeof(int) * q * q * q); for (int i = 0; i < q*q*q; i++) idx[i] = -1;
    for (int i = 0; i < n; i++) idx[code_of(S[i])] = i;
    /* subfield elements: a^q0 == a */
    int sub[64], ns = 0;
    for (int a = 0; a < q; a++) { int x = 1; for (int k = 0; k < q0; k++) x = M(x, a); if (x == a) sub[ns++] = a; }
    if (ns != q0) { printf("not a subfield\n"); return 1; }
    int (*v)[3] = malloc(sizeof(int[3]) * (q0*q0 + q0 + 1)); int nv = 0;
    for (int a = 0; a < q0; a++) for (int b = 0; b < q0; b++) { v[nv][0] = 1; v[nv][1] = sub[a]; v[nv][2] = sub[b]; nv++; }
    for (int b = 0; b < q0; b++) { v[nv][0] = 0; v[nv][1] = 1; v[nv][2] = sub[b]; nv++; }
    v[nv][0] = 0; v[nv][1] = 0; v[nv][2] = 1; nv++;
    int best = 0; long nq = 0; long hist[64] = {0};
    for (int a = 0; a < n; a++) for (int b = a+1; b < n; b++) for (int c = b+1; c < n; c++) {
        int m[3][3], ad[3][3];
        for (int i = 0; i < 3; i++) { m[i][0] = S[a][i]; m[i][1] = S[b][i]; m[i][2] = S[c][i]; }
        if (!det3(m)) continue; adj3(m, ad);
        for (int d = c+1; d < n; d++) {
            int lam[3]; for (int i = 0; i < 3; i++) lam[i] = A(A(M(ad[i][0], S[d][0]), M(ad[i][1], S[d][1])), M(ad[i][2], S[d][2]));
            if (!lam[0] || !lam[1] || !lam[2]) continue;
            int F[3][3]; for (int i = 0; i < 3; i++) { F[i][0] = M(lam[0], S[a][i]); F[i][1] = M(lam[1], S[b][i]); F[i][2] = M(lam[2], S[c][i]); }
            int h = 0;
            for (int k = 0; k < nv; k++) { int o[3];
                for (int i = 0; i < 3; i++) o[i] = A(A(M(F[i][0], v[k][0]), M(F[i][1], v[k][1])), M(F[i][2], v[k][2]));
                if (idx[code_of(o)] >= 0) h++; }
            nq++; hist[h]++; if (h > best) best = h;
        }
    }
    printf("q %d q0 %d n %d quadrangles %ld best %d hist", q, q0, n, nq, best);
    for (int h = 4; h <= nv; h++) if (hist[h]) printf(" %d:%ld", h, hist[h]);
    printf("\n"); return 0;
}
