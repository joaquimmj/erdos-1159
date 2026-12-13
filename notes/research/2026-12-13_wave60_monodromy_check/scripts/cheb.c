/* Frobenius statistics for the trinomials P_kappa(a) = kappa^v a^t - gamma^{v'} kappa^u a^s - gamma^{u'}
 * over F_q, q = p^r, along the section l0(gamma) = (alpha, beta) = (gamma^{v'}, gamma^{u'}),
 * u'(t-s) - v' t = 1, s v - t u = 1.
 *
 * For each gamma in F_q^* and each curve kappa_l (given by its discrete log i_l w.r.t. a fixed
 * primitive element g), record (Fix, sign): Fix = number of roots a in F_q^* (= number of F_q-roots,
 * since 0 is never a root), sign = quadratic character of the discriminant (0 if the discriminant
 * vanishes).  For t <= 5 the pair (Fix, sign) determines the cycle type of Frobenius.
 *
 * Output: lines "H code count" (joint histogram; code = sum_l c_l * R^l, c_l = 3*Fix_l + signcode,
 * signcode 0: disc = 0, 1: square, 2: non-square, R = 3(t+1)), and lines "Z l log(gamma)" for
 * the gammas where curve l has zero discriminant, and "W l log(w* divided by kappa_l)" (or "W l none" if
 * p | t, where w* is undefined).
 *
 * usage: cheb p r s t i_1 ... i_k
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int p, r, q, Q1;           /* Q1 = q - 1 */
static int *expv, *logv, *zech;   /* exp: log -> vector int; log: vector int -> log; zech */

static int vadd(int x, int y) {   /* add two vectors encoded base p */
    int res = 0, mult = 1;
    for (int i = 0; i < r; i++) {
        int d = (x % p + y % p) % p;
        res += d * mult; mult *= p; x /= p; y /= p;
    }
    return res;
}

static int build_field(void) {
    q = 1; for (int i = 0; i < r; i++) q *= p;
    Q1 = q - 1;
    expv = malloc(sizeof(int) * Q1); logv = malloc(sizeof(int) * q); zech = malloc(sizeof(int) * Q1);
    /* search for a primitive polynomial x^r + c_{r-1} x^{r-1} + ... + c_0 (coeff vector C) */
    int top = 1; for (int i = 0; i < r; i++) top *= p;
    for (int C = 1; C < top; C++) {
        /* multiplication by x on vectors: v = sum v_i x^i; x*v = shift, reduce x^r = -sum c_i x^i */
        int cur = (r == 1) ? 1 : 1, ok = 1;
        /* for r == 1, "x" means the element g = (p - C) mod p, i.e. root of x + C */
        memset(logv, -1, sizeof(int) * q);
        for (int e = 0; e < Q1; e++) {
            if (logv[cur] != -1) { ok = 0; break; }
            logv[cur] = e; expv[e] = cur;
            /* cur := x * cur */
            int digits[16], nd[16];
            int tmp = cur;
            for (int i = 0; i < r; i++) { digits[i] = tmp % p; tmp /= p; }
            int lead = digits[r - 1];
            nd[0] = 0;
            for (int i = 1; i < r; i++) nd[i] = digits[i - 1];
            int tc = C;
            for (int i = 0; i < r; i++) {
                int ci = tc % p; tc /= p;
                nd[i] = ((nd[i] - lead * ci) % p + p) % p;
            }
            int nv = 0, mult = 1;
            for (int i = 0; i < r; i++) { nv += nd[i] * mult; mult *= p; }
            cur = nv;
        }
        if (ok && cur == 1) {
            for (int e = 0; e < Q1; e++) {
                int one_plus = vadd(1, expv[e]);
                zech[e] = (one_plus == 0) ? -1 : logv[one_plus];
            }
            return 0;
        }
    }
    return 1;
}

#define ZERO (-1)
static inline int md(long long a) { long long m = a % Q1; return (int)(m < 0 ? m + Q1 : m); }
static inline int fmul(int a, int b) { return (a < 0 || b < 0) ? ZERO : md((long long)a + b); }
static inline int fadd(int a, int b) {
    if (a < 0) return b; if (b < 0) return a;
    int z = zech[md((long long)b - a)];
    return z < 0 ? ZERO : md((long long)a + z);
}
static inline int fneg(int a) { if (a < 0) return a; return (p == 2) ? a : md((long long)a + Q1 / 2); }
static inline int fpow(int a, long long e) { if (a < 0) return e == 0 ? 0 : ZERO; return md((long long)a * (e % Q1)); }
static inline int finv(int a) { return md(-(long long)a); }
static int fint(long long k) { /* integer k as element of prime field, in log form */
    k %= p; if (k < 0) k += p; if (k == 0) return ZERO; return logv[(int)k];
}

static void egcd(long long a, long long b, long long *x, long long *y) { /* a x + b y = gcd */
    if (b == 0) { *x = 1; *y = 0; return; }
    long long x1, y1; egcd(b, a % b, &x1, &y1); *x = y1; *y = x1 - (a / b) * y1;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: cheb p r s t i_1 ... i_k\n"); return 1; }
    p = atoi(argv[1]); r = atoi(argv[2]);
    int s = atoi(argv[3]), t = atoi(argv[4]);
    int k = argc - 5;
    int *kap = malloc(sizeof(int) * k);
    if (build_field()) { fprintf(stderr, "no primitive polynomial\n"); return 1; }
    for (int l = 0; l < k; l++) kap[l] = md(atoll(argv[5 + l]));
    /* u'(t-s) - v' t = 1 */
    long long X, Y; egcd(t - s, t, &X, &Y);          /* (t-s) X + t Y = 1 */
    long long up = X, vp = -Y;
    if (up * (t - s) - vp * t != 1) { fprintf(stderr, "egcd fail\n"); return 1; }
    /* s v - t u = 1 */
    egcd(s, t, &X, &Y); long long vv = X, uu = -Y;
    if (s * vv - t * uu != 1) { fprintf(stderr, "egcd2 fail\n"); return 1; }
    int R = 3 * (t + 1);
    long long ncell = 1; for (int l = 0; l < k; l++) ncell *= R;
    long long *hist = calloc(ncell, sizeof(long long));
    /* constants */
    int sgn_pref = ((t * (t - 1) / 2) % 2) ? fint(-1) : 0;
    int tt = fpow(fint(t), t);                   /* t^t (ZERO if p | t) */
    int c2 = fmul(fpow(fint(t - s), t - s), fpow(fint(s), s));
    /* bracket = t^t b0^{t-s} + c2 b1^t with c2 = -(-1)^t (t-s)^{t-s} s^s */
    if (t % 2 == 0) c2 = fneg(c2);
    /* expected branch point w* divided by kappa: w* = (-1)^{t-s} s^s (t-s)^{t-s} / t^t */
    for (int l = 0; l < k; l++) {
        if (tt < 0) { printf("W %d none\n", l); continue; }
        int w = fmul(fmul(fpow(fint(s), s), fpow(fint(t - s), t - s)), finv(tt));
        if ((t - s) % 2) w = fneg(w);
        printf("W %d %d\n", l, fmul(w, finv(kap[l])));
    }
    for (int g = 0; g < Q1; g++) {               /* gamma = g^g */
        long long code = 0, mult = 1;
        for (int l = 0; l < k; l++) {
            int K = kap[l];
            int A = fpow(K, vv);
            int B = fneg(fmul(fpow(g, vp), fpow(K, uu)));
            int C = fneg(fpow(g, up));
            int fix = 0;
            for (int i = 0; i < Q1; i++) {
                int val = fadd(fadd(md((long long)A + (long long)t * i), md((long long)B + (long long)s * i)), C);
                if (val == ZERO) fix++;
            }
            /* discriminant of monic x^t + b1 x^s + b0 */
            int b1 = fmul(B, finv(A)), b0 = fmul(C, finv(A));
            int br = fadd(fmul(tt, fpow(b0, t - s)), fmul(c2, fpow(b1, t)));
            int D = fmul(fmul(sgn_pref, fpow(b0, s - 1)), br);
            int sc = (D < 0) ? 0 : ((D % 2 == 0) ? 1 : 2);
            if (p == 2 && D >= 0) sc = 1;
            if (sc == 0) printf("Z %d %d\n", l, g);
            code += (long long)(3 * fix + sc) * mult; mult *= R;
        }
        hist[code]++;
    }
    for (long long c = 0; c < ncell; c++) if (hist[c]) printf("H %lld %lld\n", c, hist[c]);
    return 0;
}
