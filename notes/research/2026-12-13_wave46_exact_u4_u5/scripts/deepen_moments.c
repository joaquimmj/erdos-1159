/* deepen_moments.c -- exact level-set moments for the two-graph frequency map
 * M(m) = m^a, a = 3(q-3)/4, over GF(3^r), r odd.
 *
 * For d = 3 and d = 4 it evaluates the computer-assisted rigorous upper bounds
 * of deepen.md, Section 4 (Proposition 4.3):
 *   d = 3:  ||g||_{U^3}^8  <= T3' + T2'/q
 *   d = 4:  ||g||_{U^4}^16 <= T3  + 2*T2/q
 * where, for F_{k''} = Delta_{k''} M (k'' = k3 for d=3, (k3,k4) for d=4),
 *   N_v(k'') = #{ m : all vertices of the (d-2)-cube at m are in the domain, F(m) = v },
 *   T3  = q^{-(d-2)} sum_{k'' with no zero coordinate} sum_v N_v^3 / q^3,
 *   T2  = q^{-(d-2)} sum_{all k''} sum_v N_v^2 / q^2.
 * Variant A: g = omega^{Tr(M(m) b)} on all m (M(0) = 0), the phase of memo.md section 4.
 * Variant B: g = 1[m != 0] omega^{Tr(M(m) b)}, the phase used in deepen.md.
 * Arithmetic: Zech logarithms.  Symmetries used: scaling (k3 -> 1) and Frobenius on k4.
 *
 * usage: deepen_moments r          (prints one block of results)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static long q, Q1, HALF, ZERO;   /* ZERO = sentinel log of 0 */
static long *zech;               /* zech[i] = log(1 + g^i), or ZERO */
static long *Mlog;               /* Mlog[l] = log M(g^l); index ZERO -> M(0)=0 */

static inline long addl(long x, long y) {
    if (x == ZERO) return y;
    if (y == ZERO) return x;
    long d = y - x; if (d < 0) d += Q1;
    long z = zech[d];
    if (z == ZERO) return ZERO;
    z += x; if (z >= Q1) z -= Q1;
    return z;
}
static inline long negl(long x) { if (x == ZERO) return ZERO; x += HALF; if (x >= Q1) x -= Q1; return x; }
static inline long subl(long x, long y) { return addl(x, negl(y)); }

int main(int argc, char **argv) {
    int r = argc > 1 ? atoi(argv[1]) : 5;
    q = 1; for (int i = 0; i < r; i++) q *= 3;
    Q1 = q - 1; HALF = Q1 / 2; ZERO = Q1;
    long a = 3 * (q - 3) / 4;
    /* find a primitive polynomial x^r + c_{r-1}x^{r-1} + ... + c0 over F_3 */
    int *c = calloc(r, sizeof(int)); int *v = calloc(r, sizeof(int));
    long *alog = malloc(sizeof(long) * q); long *lg = malloc(sizeof(long) * q);
    long pw3[32]; pw3[0] = 1; for (int i = 1; i < 32; i++) pw3[i] = pw3[i-1] * 3;
    int found = 0;
    for (long code = 0; code < pw3[r] && !found; code++) {
        long t = code; for (int i = 0; i < r; i++) { c[i] = t % 3; t /= 3; }
        if (c[0] == 0) continue;
        memset(v, 0, sizeof(int) * r); v[0] = 1;
        long per = 0; int ok = 1;
        for (long e = 0; e < Q1; e++) {
            long val = 0; for (int i = 0; i < r; i++) val += v[i] * pw3[i];
            alog[e] = val;
            if (e > 0 && val == 1) { ok = 0; break; }
            /* multiply by x */
            int top = v[r-1];
            for (int i = r - 1; i > 0; i--) v[i] = v[i-1];
            v[0] = 0;
            for (int i = 0; i < r; i++) v[i] = ((v[i] - top * c[i]) % 3 + 3) % 3;
            per = e + 1;
        }
        if (ok && per == Q1) { long val = 0; for (int i = 0; i < r; i++) val += v[i] * pw3[i]; if (val == 1) found = 1; }
    }
    if (!found) { fprintf(stderr, "no primitive polynomial\n"); return 1; }
    for (long i = 0; i < q; i++) lg[i] = -1;
    for (long e = 0; e < Q1; e++) lg[alog[e]] = e;
    zech = malloc(sizeof(long) * Q1);
    for (long e = 0; e < Q1; e++) {
        long val = alog[e]; long low = val % 3; long nv = val - low + (low + 1) % 3;
        zech[e] = (nv == 0) ? ZERO : lg[nv];
    }
    /* sanity: -1 = g^HALF */
    if (alog[HALF] != 2) { fprintf(stderr, "unexpected -1\n"); return 1; }
    Mlog = malloc(sizeof(long) * (q));
    for (long l = 0; l < Q1; l++) Mlog[l] = (long)(((__int128)a * l) % Q1);
    Mlog[ZERO] = ZERO;
    /* check M^4 m^6 = 1 on a few elements (M(m)^2 m^3 = chi(m)) */
    for (long l = 1; l < Q1 && l < 50; l++) { long t = (4 * Mlog[l] + 6 * l) % Q1; if (t != 0) { fprintf(stderr, "relation fails\n"); return 1; } }

    long *hist = calloc(q + 1, sizeof(long));
    long *touched = malloc(sizeof(long) * (q + 1));
    double qd = (double)q;

    /* ---------- d = 3 ---------- F(m) = M(m+1) - M(m) */
    for (int variant = 0; variant < 2; variant++) {
        long nt = 0; long maxN = 0; double S2 = 0, S3 = 0;
        for (long m = 0; m < q; m++) {           /* m runs over logs 0..Q1-1 and ZERO */
            long m1 = addl(m, 0);                 /* m + 1 (log 0 = element 1) */
            if (variant == 1 && (m == ZERO || m1 == ZERO)) continue;
            long F = subl(Mlog[m1], Mlog[m]);
            if (hist[F]++ == 0) touched[nt++] = F;
        }
        for (long i = 0; i < nt; i++) { double N = hist[touched[i]]; S2 += N * N; S3 += N * N * N; if (hist[touched[i]] > maxN) maxN = hist[touched[i]]; hist[touched[i]] = 0; }
        /* k3 = 0: F == 0 on the domain */
        double N0 = (variant == 0) ? qd : qd - 1;
        double T3p = (Q1 / qd) * S3 / (qd * qd * qd);
        double T2p = ((double)Q1 * S2 + N0 * N0) / (qd * qd * qd);
        double U3 = T3p + T2p / qd;
        printf("q=%ld d=3 variant=%c  maxN=%ld  S2/q=%.6f S3/q=%.6f  bound q^2*||g||_U3^8 <= %.6f\n",
               q, variant ? 'B' : 'A', maxN, S2 / qd, S3 / qd, U3 * qd * qd);
    }
    fflush(stdout);

    /* ---------- d = 4 ---------- F(m) = M(m) - M(m+1) - M(m+k) + M(m+1+k) */
    /* Frobenius orbit representatives on logs: l -> 3l mod Q1 */
    char *seen = calloc(Q1, 1);
    for (int variant = 0; variant < 2; variant++) {
        memset(seen, 0, Q1);
        double sumS3 = 0, sumS2 = 0; long maxN = 0, maxN_k = -1; double maxS3 = 0;
        long nreps = 0;
        for (long kl = 0; kl < Q1; kl++) {
            if (seen[kl]) continue;
            long w = 0, t = kl; do { seen[t] = 1; w++; t = (t * 3) % Q1; } while (t != kl);
            nreps++;
            long nt = 0;
            for (long m = 0; m < q; m++) {
                long m1 = addl(m, 0), m2 = addl(m, kl), m3 = addl(m1, kl);
                if (variant == 1 && (m == ZERO || m1 == ZERO || m2 == ZERO || m3 == ZERO)) continue;
                long F = addl(subl(Mlog[m], Mlog[m1]), subl(Mlog[m3], Mlog[m2]));
                if (hist[F]++ == 0) touched[nt++] = F;
            }
            double S2 = 0, S3 = 0; long mx = 0;
            for (long i = 0; i < nt; i++) { double N = hist[touched[i]]; S2 += N * N; S3 += N * N * N; if (hist[touched[i]] > mx) mx = hist[touched[i]]; hist[touched[i]] = 0; }
            /* exclude the merged shift sets (k in {1,-1}) from the "generic" max */
            int generic = !(kl == 0 || kl == HALF);
            if (generic && mx > maxN) { maxN = mx; maxN_k = kl; }
            if (S3 / qd > maxS3) maxS3 = S3 / qd;
            sumS3 += (double)w * S3; sumS2 += (double)w * S2;
        }
        /* pairs with k3 != 0, k4 != 0: (q-1) scalings times sum over k4 != 0 */
        double T3 = (double)Q1 * sumS3 / (qd * qd) / (qd * qd * qd);
        /* degenerate pairs: k3 = 0 or k4 = 0 (2q-1 pairs), F == 0 */
        double degS2;
        if (variant == 0) degS2 = (2 * qd - 1) * qd * qd;
        else degS2 = 2 * (qd - 1) * (qd - 2) * (qd - 2) + (qd - 1) * (qd - 1);
        double T2 = ((double)Q1 * sumS2 + degS2) / (qd * qd) / (qd * qd);
        double U4 = T3 + 2 * T2 / qd;
        printf("q=%ld d=4 variant=%c  reps=%ld  max_generic N_v=%ld (k=g^%ld)  max S3/q=%.4f  T3*q^2=%.6f  T2*q=%.6f  bound q^2*||g||_U4^16 <= %.6f\n",
               q, variant ? 'B' : 'A', nreps, maxN, maxN_k, maxS3, T3 * qd * qd, T2 * qd, U4 * qd * qd);
        fflush(stdout);
    }
    return 0;
}
