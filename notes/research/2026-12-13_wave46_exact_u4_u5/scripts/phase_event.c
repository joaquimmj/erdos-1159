/* Exact Gowers norm of the pure phase g(m,b) = w^{Tr(M(m) b)} on F_q^2 (q = 3^r), via the cube event:
     ||g||_{U^d}^{2^d} = Pr_{m,k_1..k_d}[ for all i: D_{k_{-i}}M(m) = 0 and D_{k_{-i}}M(m+k_i) = 0 ]
   (D = iterated finite difference in the additive group of F_q; obtained by averaging over b, c_1..c_d first).
   Reductions (exact): (i) scaling (m,k) -> (l m, l k) multiplies every difference by l^a, so the first nonzero
   entry of (k_2..k_d) is taken equal to 1 (weight q-1); (ii) Frobenius x -> x^3 fixes 1 and commutes with
   M and with differences, so k_3 runs over Frobenius-orbit representatives (weight = orbit size); (iii) cases
   with a zero among k_2..k_d are evaluated in closed form from the table Zc (see memo, section 4).
   Input (stdin, text): q d, then q integers M[x], then q integers frob[x] = x^3 (elements as base-3 integers).
   Output: integer C with ||g||_{U^d}^{2^d} = C / q^{d+1}; then sum over generic reps of c (diagnostic). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, d;
static int *M, *addt, *negt, *frob;
#define ADD(a,b) addt[(size_t)(a)*q + (b)]
#define SUB(a,b) addt[(size_t)(a)*q + negt[b]]

static int dif(int x, const int *dirs, int nd) {
    int acc = 0, lim = 1 << nd;
    for (int e = 0; e < lim; e++) {
        int y = x, bits = 0;
        for (int j = 0; j < nd; j++) if (e >> j & 1) { y = ADD(dirs[j], y); bits++; }
        acc = ((nd - bits) & 1) ? SUB(acc, M[y]) : ADD(acc, M[y]);
    }
    return acc;
}

int main(void) {
    if (scanf("%d %d", &q, &d) != 2) return 1;
    M = malloc(sizeof(int) * q); frob = malloc(sizeof(int) * q);
    for (int i = 0; i < q; i++) if (scanf("%d", &M[i]) != 1) return 1;
    for (int i = 0; i < q; i++) if (scanf("%d", &frob[i]) != 1) return 1;
    int r = 0; for (int t = 1; t < q; t *= 3) r++;
    addt = malloc(sizeof(int) * (size_t)q * q); negt = malloc(sizeof(int) * q);
    int pw3[32]; pw3[0] = 1; for (int k = 1; k < r; k++) pw3[k] = pw3[k-1] * 3;
    for (int a = 0; a < q; a++) {
        int z = 0; for (int k = 0; k < r; k++) z += ((3 - (a / pw3[k]) % 3) % 3) * pw3[k]; negt[a] = z;
        for (int b = 0; b < q; b++) { int s = 0; for (int k = 0; k < r; k++) s += (((a / pw3[k]) % 3 + (b / pw3[k]) % 3) % 3) * pw3[k]; addt[(size_t)a*q+b] = s; }
    }
    int nk = d - 2;                 /* free slots k_3..k_d (k_2 = 1) */
    size_t T = 1; for (int j = 0; j < nk; j++) T *= q;
    int *Zc = malloc(sizeof(int) * T);
    for (size_t t = 0; t < T; t++) Zc[t] = -1;
    long double Cgen = 0;
    int *F = malloc(sizeof(int) * (size_t)q * (nk + 1));
    int *Z = malloc(sizeof(int) * q);
    int dirs[8];
    for (int x = 0; x < q; x++) F[x] = SUB(M[ADD(1, x)], M[x]);
    /* Frobenius orbit representatives for k_3 */
    char *seen = calloc(q, 1);
    size_t Tin = T / q;             /* combinations of k_4..k_d */
    for (int k3 = 0; k3 < q; k3++) {
        if (seen[k3]) continue;
        int orb[64], s = 0, y = k3;
        do { orb[s++] = y; seen[y] = 1; y = frob[y]; } while (y != k3);
        int k[8]; k[0] = k3;
        int *L1 = F + q;            /* level 1 = D_{k3} of level 0 */
        for (int x = 0; x < q; x++) L1[x] = SUB(F[ADD(k3, x)], F[x]);
        int prev[8]; for (int j = 0; j < 8; j++) prev[j] = -1;
        for (size_t t = 0; t < Tin; t++) {
            size_t u = t; for (int j = nk - 1; j >= 1; j--) { k[j] = u % q; u /= q; }
            int j0 = 1; while (j0 < nk && k[j0] == prev[j0]) j0++;
            for (int j = 1; j < nk; j++) prev[j] = k[j];
            for (int j = j0; j < nk; j++) {
                int *src = F + (size_t)j * q, *dst = F + (size_t)(j + 1) * q;
                for (int x = 0; x < q; x++) dst[x] = SUB(src[ADD(k[j], x)], src[x]);
            }
            int *D = F + (size_t)nk * q;
            int nz = 0; for (int x = 0; x < q; x++) if (D[x] == 0) Z[nz++] = x;
            /* store Zc for all Frobenius images */
            int kimg[8]; for (int j = 0; j < nk; j++) kimg[j] = k[j];
            for (int e = 0; e < s; e++) {
                size_t idx = 0; for (int j = 0; j < nk; j++) idx = idx * q + kimg[j];
                Zc[idx] = nz;
                for (int j = 0; j < nk; j++) kimg[j] = frob[kimg[j]];
            }
            int anyzero = 0; for (int j = 0; j < nk; j++) if (k[j] == 0) anyzero = 1;
            if (anyzero) continue;
            int kk[8]; kk[1] = 1; for (int j = 0; j < nk; j++) kk[j + 2] = k[j];
            long long c = 0;
            for (int a = 0; a < nz; a++) for (int b = 0; b < nz; b++) {
                int m = Z[a]; kk[0] = SUB(Z[b], m);
                int ok = 1;
                for (int i = 1; i < d && ok; i++) {
                    int nd = 0; for (int j = 0; j < d; j++) if (j != i) dirs[nd++] = kk[j];
                    if (dif(m, dirs, nd) != 0 || dif(ADD(kk[i], m), dirs, nd) != 0) ok = 0;
                }
                c += ok;
            }
            Cgen += (long double)s * c;
        }
    }
    for (size_t t = 0; t < T; t++) if (Zc[t] < 0) { fprintf(stderr, "Zc hole\n"); return 2; }
    long double qq = (long double)q * q, C = 0;
    size_t T1 = T / q;
    long double *S1 = calloc(T1 ? T1 : 1, sizeof(long double));
    for (size_t t = 0; t < T; t++) S1[t / q] += Zc[t];      /* sum over the last slot (Zc symmetric) */
    int L = d - 1;
    long double binom[10][10]; memset(binom, 0, sizeof binom);
    for (int i = 0; i < 10; i++) { binom[i][0] = 1; for (int j = 1; j <= i; j++) binom[i][j] = binom[i-1][j-1] + binom[i-1][j]; }
    C += qq;                                                     /* k_2 = .. = k_d = 0 */
    for (int j = 1; j <= L - 2; j++) { long double cnt = binom[L][j]; for (int e = 0; e < j - 1; e++) cnt *= (q - 1); C += (q - 1) * cnt * qq; }
    long double s1 = 0;
    for (size_t t = 0; t < T1; t++) { size_t u = t; int ok = 1; for (int j = 0; j < nk - 1; j++) { if (u % q == 0) ok = 0; u /= q; } if (ok) s1 += S1[t]; }
    C += (q - 1) * (long double)L * s1;                          /* exactly one zero */
    C += (q - 1) * Cgen;                                         /* no zero */
    printf("%.0Lf %.0Lf\n", C, Cgen);
    return 0;
}
