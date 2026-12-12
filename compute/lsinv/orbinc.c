/* orbinc: orbits of a group G <= PGL(3,p) on the points and lines of PG(2,p), and the orbit incidence counts.
 *
 * usage: orbinc p genfile maxorb maxnz outfile
 *   genfile: first the number g of generators, then 9*g integers (3x3 matrices, row-major, point action v -> M v).
 *   Lines are dual vectors; they are moved by the cofactor matrix of M (= det(M) M^{-T}).
 * Writes the instance file (format in README.md):
 *   c comment lines
 *   nP nR
 *   nP lines "x y z size"       representative point and size of each point orbit
 *   nR lines "k o1 w1 ... ok wk" one per line orbit: the orbits met by a representative line, with multiplicity
 * Prints one summary line "ORBINC nP=.. nL=.. nz=.." or "SKIP reason" (exit 0 in both cases, 1 on errors).
 * Point index: (x,y,1) -> x*p+y ; (x,1,0) -> p*p+x ; (1,0,0) -> p*p+p.
 */
#include <stdio.h>
#include <stdlib.h>

static int p, N;
static int *inv;

static int idx(long a, long b, long c) {
    a %= p; b %= p; c %= p; if (a < 0) a += p; if (b < 0) b += p; if (c < 0) c += p;
    if (c) { long i = inv[c]; return (int)((a * i % p) * p + b * i % p); }
    if (b) { long i = inv[b]; return p * p + (int)(a * i % p); }
    if (a) return p * p + p;
    return -1;
}
static void coords(int i, long *v) {
    if (i < p * p) { v[0] = i / p; v[1] = i % p; v[2] = 1; }
    else if (i < p * p + p) { v[0] = i - p * p; v[1] = 1; v[2] = 0; }
    else { v[0] = 1; v[1] = 0; v[2] = 0; }
}
static int find(int *par, int x) {
    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }
    return x;
}
/* orbit labels 0..n-1 numbered by first occurrence; returns n */
static int orbits(long (*G)[9], int ng, int *lab) {
    int *par = malloc(sizeof(int) * N);
    for (int i = 0; i < N; i++) par[i] = i;
    long v[3];
    for (int g = 0; g < ng; g++) {
        long *M = G[g];
        for (int i = 0; i < N; i++) {
            coords(i, v);
            int j = idx(M[0] * v[0] + M[1] * v[1] + M[2] * v[2], M[3] * v[0] + M[4] * v[1] + M[5] * v[2],
                        M[6] * v[0] + M[7] * v[1] + M[8] * v[2]);
            if (j < 0) { fprintf(stderr, "singular generator\n"); exit(1); }
            int a = find(par, i), b = find(par, j);
            if (a != b) { if (a < b) par[b] = a; else par[a] = b; }
        }
    }
    int n = 0;
    for (int i = 0; i < N; i++) {
        int r = find(par, i);
        if (r == i) lab[i] = n++; else lab[i] = lab[r];  /* root is the smallest index, seen first */
    }
    free(par);
    return n;
}

int main(int argc, char **argv) {
    if (argc != 6) { fprintf(stderr, "usage: orbinc p genfile maxorb maxnz outfile\n"); return 1; }
    p = atoi(argv[1]); long maxorb = atol(argv[3]); double maxnz = atof(argv[4]);
    N = p * p + p + 1;
    inv = malloc(sizeof(int) * p); inv[0] = 0;
    for (int a = 1; a < p; a++) { long r = 1, b = a, e = p - 2; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } inv[a] = (int)r; }
    FILE *f = fopen(argv[2], "r"); if (!f) { perror("genfile"); return 1; }
    int ng; if (fscanf(f, "%d", &ng) != 1) return 1;
    long (*G)[9] = malloc(sizeof(long[9]) * ng), (*H)[9] = malloc(sizeof(long[9]) * ng);
    for (int g = 0; g < ng; g++) for (int k = 0; k < 9; k++) { if (fscanf(f, "%ld", &G[g][k]) != 1) return 1; G[g][k] = ((G[g][k] % p) + p) % p; }
    fclose(f);
    for (int g = 0; g < ng; g++) {  /* cofactor matrices */
        long *M = G[g];
        for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
            int r0 = i == 0 ? 1 : 0, r1 = i == 2 ? 1 : 2, c0 = j == 0 ? 1 : 0, c1 = j == 2 ? 1 : 2;
            long m = M[3 * r0 + c0] * M[3 * r1 + c1] - M[3 * r0 + c1] * M[3 * r1 + c0];
            if ((i + j) & 1) m = -m;
            H[g][3 * i + j] = ((m % p) + p) % p;
        }
    }
    int *plab = malloc(sizeof(int) * N), *llab = malloc(sizeof(int) * N);
    int nP = orbits(G, ng, plab);
    if (nP > maxorb) { printf("SKIP nP=%d > maxorb=%ld\n", nP, maxorb); return 0; }
    int nL = orbits(H, ng, llab);
    if (nL > maxorb) { printf("SKIP nP=%d nL=%d > maxorb=%ld\n", nP, nL, maxorb); return 0; }
    if ((double)nL * (p + 1) > maxnz) { printf("SKIP nP=%d nL=%d nL*(p+1) > maxnz=%.0f\n", nP, nL, maxnz); return 0; }
    int *psize = calloc(nP, sizeof(int)), *prep = malloc(sizeof(int) * nP), *lrep = malloc(sizeof(int) * nL), *lsize = calloc(nL, sizeof(int));
    for (int i = N - 1; i >= 0; i--) { psize[plab[i]]++; prep[plab[i]] = i; }
    for (int i = N - 1; i >= 0; i--) { lsize[llab[i]]++; lrep[llab[i]] = i; }
    FILE *o = fopen(argv[5], "w"); if (!o) { perror("outfile"); return 1; }
    fprintf(o, "c orbinc p=%d generators=%d nP=%d nL=%d\n%d %d\n", p, ng, nP, nL, nP, nL);
    long v[3];
    for (int k = 0; k < nP; k++) { coords(prep[k], v); fprintf(o, "%ld %ld %ld %d\n", v[0], v[1], v[2], psize[k]); }
    int *cnt = calloc(nP, sizeof(int)), *touched = malloc(sizeof(int) * (p + 1));
    long nz = 0;
    for (int l = 0; l < nL; l++) {
        long L[3], u[3], w[3]; coords(lrep[l], L);
        /* basis u, w of the points on L */
        if (L[2]) { u[0] = L[2]; u[1] = 0; u[2] = p - L[0]; w[0] = 0; w[1] = L[2]; w[2] = p - L[1]; }
        else if (L[1]) { u[0] = L[1]; u[1] = p - L[0]; u[2] = 0; w[0] = 0; w[1] = 0; w[2] = 1; }
        else { u[0] = 0; u[1] = 1; u[2] = 0; w[0] = 0; w[1] = 0; w[2] = 1; }
        int nt = 0, tot = 0;
        for (int t = 0; t <= p; t++) {
            int j = t < p ? idx(u[0] + t * w[0], u[1] + t * w[1], u[2] + t * w[2]) : idx(w[0], w[1], w[2]);
            long q[3]; coords(j, q);
            if ((L[0] * q[0] + L[1] * q[1] + L[2] * q[2]) % p) { fprintf(stderr, "internal: point not on line\n"); return 1; }
            int a = plab[j];
            if (!cnt[a]) touched[nt++] = a;
            cnt[a]++; tot++;
        }
        if (tot != p + 1) return 1;
        fprintf(o, "%d", nt);
        for (int t = 0; t < nt; t++) { fprintf(o, " %d %d", touched[t], cnt[touched[t]]); cnt[touched[t]] = 0; }
        fprintf(o, "\n"); nz += nt;
    }
    fclose(o);
    long sp = 0, sl = 0; for (int k = 0; k < nP; k++) sp += psize[k]; for (int k = 0; k < nL; k++) sl += lsize[k];
    if (sp != N || sl != N) { fprintf(stderr, "internal: orbit sizes\n"); return 1; }
    printf("ORBINC p=%d nP=%d nL=%d nz=%ld\n", p, nP, nL, nz);
    return 0;
}
