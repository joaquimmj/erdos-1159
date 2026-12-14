/* lsfull: unrestricted (no symmetry) weighted local search for a set S of PG(2,p), p prime <= 97,
 * meeting every line in 1..C points, with |S| kept inside a size window [lo,hi].
 *
 * usage: lsfull p C lo hi seconds seed outfile [noise_permille [tenure [smooth_period [initfile]]]]
 *
 * Penalty of a line with load c: w_l * (1 if c==0; c-C if c>C; 0 otherwise); w_l >= 1 are clause weights.
 * Moves (focused on a random violated line l):
 *   - "ls2" move: one flip (add a point of an empty line / remove a point of S from an overfull line);
 *   - "ls3" move: a swap (the flip above plus the best compensating flip elsewhere) whenever the single flip would
 *     leave the size window.
 * If the chosen move does not lower the weighted penalty, w_l += 1 (clause weighting); every 400 bumps all
 * weights > 1 are decreased by 1 (smoothing). Short tabu on flipped points. With probability noise/1000 a random
 * point of l is taken instead of the best one.
 * Output: "FOUND size=.. t=.." and the coordinates in outfile, or "BEST viol=.. size=.." on time-out
 * (a time-out is not evidence of anything).
 * Point index: (x,y,1) -> x*p+y ; (x,1,0) -> p*p+x ; (1,0,0) -> p*p+p.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int p, C, N, q1, lo, hi;
static int *onl, *thr;          /* points on line l: onl[l*q1+i]; lines through point x: thr[x*q1+i] */
static int *load, *inS, *w, *viol, *vpos, nv, *Slist, *Spos, ns;
static long long *sc, *tabu;
static unsigned long long rs;
static inline unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static inline int pen(int c) { return c < 1 ? 1 : (c > C ? c - C : 0); }
static void coords(int i, int *v) {
    if (i < p * p) { v[0] = i / p; v[1] = i % p; v[2] = 1; }
    else if (i < p * p + p) { v[0] = i - p * p; v[1] = 1; v[2] = 0; }
    else { v[0] = 1; v[1] = 0; v[2] = 0; }
}
/* contribution of line l to the flip score of point y on l */
static inline long long contrib(int l, int y) {
    int L = load[l]; int L2 = inS[y] ? L - 1 : L + 1;
    return (long long)w[l] * (pen(L2) - pen(L));
}
static void vset(int l) {
    int v = pen(load[l]) > 0;
    if (v && vpos[l] < 0) { vpos[l] = nv; viol[nv++] = l; }
    else if (!v && vpos[l] >= 0) { int k = vpos[l], m = viol[--nv]; viol[k] = m; vpos[m] = k; vpos[l] = -1; }
}
static void flip(int x) {
    for (int i = 0; i < q1; i++) { int l = thr[x * q1 + i]; for (int j = 0; j < q1; j++) { int y = onl[l * q1 + j]; sc[y] -= contrib(l, y); } }
    inS[x] ^= 1;
    if (inS[x]) { Spos[x] = ns; Slist[ns++] = x; } else { int k = Spos[x], m = Slist[--ns]; Slist[k] = m; Spos[m] = k; Spos[x] = -1; }
    for (int i = 0; i < q1; i++) { int l = thr[x * q1 + i]; load[l] += inS[x] ? 1 : -1; vset(l); }
    for (int i = 0; i < q1; i++) { int l = thr[x * q1 + i]; for (int j = 0; j < q1; j++) { int y = onl[l * q1 + j]; sc[y] += contrib(l, y); } }
}
static void setw(int l, int nw) {
    for (int j = 0; j < q1; j++) { int y = onl[l * q1 + j]; sc[y] -= contrib(l, y); }
    w[l] = nw;
    for (int j = 0; j < q1; j++) { int y = onl[l * q1 + j]; sc[y] += contrib(l, y); }
}
int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: lsfull p C lo hi seconds seed outfile [noise]\n"); return 1; }
    p = atoi(argv[1]); C = atoi(argv[2]); lo = atoi(argv[3]); hi = atoi(argv[4]);
    double maxs = atof(argv[5]); rs = (unsigned long long)atoll(argv[6]) * 0x9E3779B97F4A7C15ULL + 12345;
    const char *out = argv[7]; int noise = argc > 8 ? atoi(argv[8]) : 20;
    int tenure = argc > 9 ? atoi(argv[9]) : 8, smooth = argc > 10 ? atoi(argv[10]) : 400;
    const char *initf = argc > 11 ? argv[11] : NULL;
    N = p * p + p + 1; q1 = p + 1;
    onl = malloc(sizeof(int) * N * q1); thr = malloc(sizeof(int) * N * q1);
    int *cnt = calloc(N, sizeof(int)), *cl = calloc(N, sizeof(int));
    for (int l = 0; l < N; l++) {
        int a[3]; coords(l, a);
        for (int x = 0; x < N; x++) {
            int v[3]; coords(x, v);
            if (((long)a[0] * v[0] + (long)a[1] * v[1] + (long)a[2] * v[2]) % p == 0) { onl[l * q1 + cl[l]++] = x; thr[x * q1 + cnt[x]++] = l; }
        }
    }
    for (int i = 0; i < N; i++) if (cnt[i] != q1 || cl[i] != q1) { fprintf(stderr, "bad incidence\n"); return 1; }
    load = calloc(N, sizeof(int)); inS = calloc(N, sizeof(int)); w = malloc(sizeof(int) * N);
    viol = malloc(sizeof(int) * N); vpos = malloc(sizeof(int) * N); Slist = malloc(sizeof(int) * N); Spos = malloc(sizeof(int) * N);
    sc = calloc(N, sizeof(long long)); tabu = calloc(N, sizeof(long long));
    for (int l = 0; l < N; l++) { w[l] = 1; vpos[l] = -1; }
    for (int x = 0; x < N; x++) Spos[x] = -1;
    nv = 0; ns = 0;
    for (int l = 0; l < N; l++) vset(l);
    for (int y = 0; y < N; y++) for (int i = 0; i < q1; i++) sc[y] += contrib(thr[y * q1 + i], y);
    /* random start of size (lo+hi)/2 */
    if (initf) { /* start from a given set (coordinates x y z, '#' comments) */
        FILE *g = fopen(initf, "r"); char buf[256];
        while (fgets(buf, sizeof buf, g)) { long v[3]; if (buf[0] == '#' || sscanf(buf, "%ld %ld %ld", v, v + 1, v + 2) != 3) continue;
            for (int i = 0; i < 3; i++) v[i] = ((v[i] % p) + p) % p;
            int x = -1;
            /* normalise: last nonzero-from-the-right convention of coords(): (x,y,1), (x,1,0), (1,0,0) */
            long inv = 1;
            if (v[2]) { for (inv = 1; inv * v[2] % p != 1; inv++); x = (int)((v[0] * inv % p) * p + v[1] * inv % p); }
            else if (v[1]) { for (inv = 1; inv * v[1] % p != 1; inv++); x = p * p + (int)(v[0] * inv % p); }
            else x = p * p + p;
            if (!inS[x]) flip(x); }
        fclose(g);
        fprintf(stderr, "init size=%d viol=%d\n", ns, nv);
    } else {
        int target = (lo + hi) / 2;
        while (ns < target) { int x = rnd() % N; if (!inS[x]) flip(x); }
    }
    double t0 = now(); long long it = 0; int best = N + 1, bestsize = 0, bumps = 0;
    int *bestS = calloc(N, sizeof(int));
    while (1) {
        if (nv == 0) break;
        if ((it & 1023) == 0 && now() - t0 > maxs) break;
        it++;
        int l = viol[rnd() % nv];
        int y = -1; long long bs = (long long)1 << 60;
        int adding = load[l] == 0;
        if ((int)(rnd() % 1000) < noise) {
            /* random walk move on l */
            for (int tries = 0; tries < 4 * q1 && y < 0; tries++) { int z = onl[l * q1 + rnd() % q1]; if (inS[z] != adding) y = z; }
            if (y >= 0) bs = sc[y];
        } else {
            for (int j = 0; j < q1; j++) {
                int z = onl[l * q1 + j]; if (inS[z] == adding) continue;
                long long s = sc[z];
                if (tabu[z] > it && !(s < 0 && nv + s < best)) continue;
                if (s < bs || (s == bs && (rnd() & 1))) { bs = s; y = z; }
            }
        }
        if (y < 0) { setw(l, w[l] + 1); continue; }
        flip(y); tabu[y] = it + tenure;
        int z = -1;
        if (ns > hi) { /* ls3: compensating removal */
            long long b2 = (long long)1 << 60;
            for (int k = 0; k < ns; k++) { int u = Slist[k]; if (u == y || tabu[u] > it) continue; if (sc[u] < b2 || (sc[u] == b2 && (rnd() & 1))) { b2 = sc[u]; z = u; } }
        } else if (ns < lo) { /* ls3: compensating addition */
            long long b2 = (long long)1 << 60;
            for (int u = 0; u < N; u++) { if (inS[u] || u == y || tabu[u] > it) continue; if (sc[u] < b2 || (sc[u] == b2 && (rnd() & 1))) { b2 = sc[u]; z = u; } }
        }
        if (z >= 0) { bs += sc[z]; flip(z); tabu[z] = it + tenure; }
        if (bs >= 0) {
            setw(l, w[l] + 1);
            if (++bumps % smooth == 0) for (int m = 0; m < N; m++) if (w[m] > 1) setw(m, w[m] - 1);
        }
        if (nv < best && ns >= lo && ns <= hi) { best = nv; bestsize = ns; memcpy(bestS, inS, sizeof(int) * N); }
    }
    double t = now() - t0;
    if (nv == 0) {
        FILE *f = fopen(out, "w");
        fprintf(f, "# PG(2,%d), cap %d, |S|=%d, unrestricted local search lsfull seed=%s\n", p, C, ns, argv[6]);
        for (int x = 0; x < N; x++) if (inS[x]) { int v[3]; coords(x, v); fprintf(f, "%d %d %d\n", v[0], v[1], v[2]); }
        fclose(f);
        printf("FOUND p=%d C=%d size=%d it=%lld t=%.1f\n", p, C, ns, it, t);
    } else printf("BEST p=%d C=%d viol=%d size=%d it=%lld t=%.1f\n", p, C, best, bestsize, it, t);
    return 0;
}
