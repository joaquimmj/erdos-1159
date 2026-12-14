/* Exact Gowers statistics on G = Z_p^n (p prime, small), no sampling.
   Computes  S_d = sum_{h_1..h_{d-2} in G} sum_xi |FFT(Delta_{h_1..h_{d-2}} f)(xi)|^4   for d = 3, 4, 5,
   so that ||f||_{U^d}^{2^d} = S_d / (|G|^{d-2} |G|^4).
   Symmetries used (exact): T(h_1..h_{d-2}) := sum_xi |FFT(Delta_h f)|^4 is invariant under
   h_i -> -h_i (f real) and under permutations of the h_i.
   mode 0: generic f, loops over multisets of +-classes.
   mode 1: f invariant under a group A of automorphisms of G; the caller supplies orbit representatives
           o of A on G (for h_1) with orbit sizes; the remaining h_2..h_{d-2} run over +-classes.
   Two real transforms are packed into one complex transform.
   Input (binary, stdin): int p, n, d, mode; double f[p^n]; if mode 1: int K; then K x (int idx, double w).
   Output (stdout): S_d as %.17g, then the number of transforms. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>

static int p, n, d, mode, N;
static int *dig;            /* dig[x*n+k] */
static int *pw;             /* p^k */
static int *negi;
static double complex *wt;  /* wt[j] = exp(-2 pi i j/p) */
static double complex *buf, *tmp;
static long long ntrans = 0;

static int Nlo, Nhi, *addlo, *addhi;
static inline int addi(int x, int y) {
    return addlo[(x % Nlo) * Nlo + (y % Nlo)] + Nlo * addhi[(x / Nlo) * Nhi + (y / Nlo)];
}

static void shiftmul(const double *g, int h, double *out) { /* out[x] = g[x] g[x+h] */
    if (h == 0) { for (int x = 0; x < N; x++) out[x] = g[x]*g[x]; return; }
    int hl = h % Nlo, hh = h / Nlo;
    for (int xh = 0; xh < Nhi; xh++) {
        int bh = Nlo * addhi[xh * Nhi + hh];
        const int *al = addlo + hl;  /* addlo[xl*Nlo + hl] */
        for (int xl = 0; xl < Nlo; xl++) out[xh * Nlo + xl] = g[xh * Nlo + xl] * g[bh + al[xl * Nlo]];
    }
}

static void fft(double complex *a) {
    for (int k = 0; k < n; k++) {
        int s = pw[k];
        for (int outer = 0; outer < N; outer += s * p) for (int inner = 0; inner < s; inner++) {
            int base = outer + inner;
            if (p == 3) {
                double complex x0 = a[base], x1 = a[base+s], x2 = a[base+2*s];
                double complex w1 = wt[1], w2 = wt[2];
                a[base] = x0 + x1 + x2;
                a[base+s] = x0 + w1*x1 + w2*x2;
                a[base+2*s] = x0 + w2*x1 + w1*x2;
            } else {
                for (int j = 0; j < p; j++) {
                    double complex acc = 0;
                    for (int t = 0; t < p; t++) acc += wt[(j*t) % p] * a[base + t*s];
                    tmp[j] = acc;
                }
                for (int j = 0; j < p; j++) a[base + j*s] = tmp[j];
            }
        }
    }
}

/* pending real function to pack */
static double *pend; static double pendw; static int haspend = 0;
static double total = 0.0;

static void flush2(const double *gA, double wA, const double *gB, double wB) {
    for (int x = 0; x < N; x++) buf[x] = gA[x] + I * (gB ? gB[x] : 0.0);
    fft(buf); ntrans++;
    double s = 0.0;
    for (int x = 0; x < N; x++) {
        double complex X = buf[x], Y = conj(buf[negi[x]]);
        double complex A = 0.5 * (X + Y), B = -0.5 * I * (X - Y);
        double a2 = creal(A)*creal(A) + cimag(A)*cimag(A);
        double b2 = creal(B)*creal(B) + cimag(B)*cimag(B);
        s += wA * a2 * a2 + wB * b2 * b2;
    }
    total += s;
}

static void submit(const double *g, double w) {
    if (!haspend) { memcpy(pend, g, N * sizeof(double)); pendw = w; haspend = 1; }
    else { flush2(pend, pendw, g, w); haspend = 0; }
}

int main(void) {
    if (fread(&p, sizeof(int), 1, stdin) != 1) return 1;
    fread(&n, sizeof(int), 1, stdin); fread(&d, sizeof(int), 1, stdin); fread(&mode, sizeof(int), 1, stdin);
    N = 1; pw = malloc(sizeof(int) * (n + 1));
    for (int k = 0; k < n; k++) { pw[k] = N; N *= p; }
    double *f = malloc(sizeof(double) * N);
    fread(f, sizeof(double), N, stdin);
    dig = malloc(sizeof(int) * N * n);
    for (int x = 0; x < N; x++) for (int k = 0; k < n; k++) dig[x*n+k] = (x / pw[k]) % p;
    { int n1 = n / 2; Nlo = 1; for (int k = 0; k < n1; k++) Nlo *= p; Nhi = N / Nlo;
      addlo = malloc(sizeof(int) * Nlo * Nlo); addhi = malloc(sizeof(int) * Nhi * Nhi);
      for (int a = 0; a < Nlo; a++) for (int b = 0; b < Nlo; b++) { int z = 0; for (int k = 0; k < n1; k++) z += ((dig[a*n+k] + dig[b*n+k]) % p) * pw[k]; addlo[a*Nlo+b] = z; }
      for (int a = 0; a < Nhi; a++) for (int b = 0; b < Nhi; b++) { int z = 0; for (int k = n1; k < n; k++) z += ((dig[(a*Nlo)*n+k] + dig[(b*Nlo)*n+k]) % p) * pw[k - n1]; addhi[a*Nhi+b] = z; } }
    negi = malloc(sizeof(int) * N);
    for (int x = 0; x < N; x++) { int z = 0; for (int k = 0; k < n; k++) z += ((p - dig[x*n+k]) % p) * pw[k]; negi[x] = z; }
    wt = malloc(sizeof(double complex) * p);
    for (int j = 0; j < p; j++) wt[j] = cexp(-2.0 * M_PI * I * j / p);
    buf = malloc(sizeof(double complex) * N); tmp = malloc(sizeof(double complex) * p);
    pend = malloc(sizeof(double) * N);
    /* +- class representatives */
    int *rep = malloc(sizeof(int) * N); double *rw = malloc(sizeof(double) * N); int R = 0;
    for (int x = 0; x < N; x++) if (x <= negi[x]) { rep[R] = x; rw[R] = (x == negi[x]) ? 1.0 : 2.0; R++; }
    int K = 0; int *oi = NULL; double *ow = NULL;
    if (mode == 1) {
        fread(&K, sizeof(int), 1, stdin);
        oi = malloc(sizeof(int) * K); ow = malloc(sizeof(double) * K);
        for (int i = 0; i < K; i++) { fread(&oi[i], sizeof(int), 1, stdin); fread(&ow[i], sizeof(double), 1, stdin); }
    }
    double *g1 = malloc(sizeof(double) * N), *g2 = malloc(sizeof(double) * N), *g3 = malloc(sizeof(double) * N);
    if (d == 3) {
        if (mode == 0) for (int i = 0; i < R; i++) { shiftmul(f, rep[i], g1); submit(g1, rw[i]); }
        else for (int i = 0; i < K; i++) { shiftmul(f, oi[i], g1); submit(g1, ow[i]); }
    } else if (d == 4) {
        if (mode == 0) {
            for (int i = 0; i < R; i++) { shiftmul(f, rep[i], g1);
                for (int j = i; j < R; j++) { shiftmul(g1, rep[j], g2);
                    submit(g2, rw[i] * rw[j] * (j > i ? 2.0 : 1.0)); } }
        } else {
            for (int i = 0; i < K; i++) { shiftmul(f, oi[i], g1);
                for (int j = 0; j < R; j++) { shiftmul(g1, rep[j], g2); submit(g2, ow[i] * rw[j]); } }
        }
    } else if (d == 5) {
        if (mode == 0) {
            for (int i = 0; i < R; i++) { shiftmul(f, rep[i], g1);
                for (int j = i; j < R; j++) { shiftmul(g1, rep[j], g2);
                    for (int k = j; k < R; k++) { shiftmul(g2, rep[k], g3);
                        double mult = (i == j && j == k) ? 1.0 : ((i == j || j == k) ? 3.0 : 6.0);
                        submit(g3, rw[i] * rw[j] * rw[k] * mult); } } }
        } else {
            for (int i = 0; i < K; i++) { shiftmul(f, oi[i], g1);
                for (int j = 0; j < R; j++) { shiftmul(g1, rep[j], g2);
                    for (int k = j; k < R; k++) { shiftmul(g2, rep[k], g3);
                        submit(g3, ow[i] * rw[j] * rw[k] * (k > j ? 2.0 : 1.0)); } } }
        }
    }
    if (haspend) { flush2(pend, pendw, NULL, 0.0); }
    printf("%.17g %lld\n", total, ntrans);
    return 0;
}
