/* Weighted local search (breakout) for 0/1 vectors y with 1 <= sum_k a_jk y_k <= C for every row j.
 * Used for group-invariant sets: y_k = orbit k is in S, row j = one line per line orbit, a_jk = |orbit k on line j|.
 *
 * usage: wsearch FILE SEED MAXSTEPS [NOISE_PERMILLE]
 * FILE: "nv nc C" then nc rows "m v1 a1 ... vm am".
 * Prints "FOUND" and the chosen variable indices, or "NOTFOUND bestcost".
 */
#include <stdio.h>
#include <stdlib.h>

static unsigned long long rs;
static inline unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }

int nv, nc, C;
int *rs_, *rv, *ra, *cs, *cr, *ca, *load, *y, *viol, *vpos, nviol;
long *w;
static inline int pen(int x) { return (x < 1 ? 1 - x : 0) + (x > C ? x - C : 0); }
static void vset(int j) {
    int v = pen(load[j]) > 0;
    if (v && vpos[j] < 0) { vpos[j] = nviol; viol[nviol++] = j; }
    else if (!v && vpos[j] >= 0) { int i = vpos[j], m = viol[--nviol]; viol[i] = m; vpos[m] = i; vpos[j] = -1; }
}
static long dl(int k, int weighted) {
    long d = 0; int s = y[k] ? -1 : 1;
    for (int t = cs[k]; t < cs[k + 1]; t++) { int j = cr[t]; long e = pen(load[j] + s * ca[t]) - pen(load[j]); d += weighted ? w[j] * e : e; }
    return d;
}
static void flip(int k) {
    int s = y[k] ? -1 : 1; y[k] ^= 1;
    for (int t = cs[k]; t < cs[k + 1]; t++) { int j = cr[t]; load[j] += s * ca[t]; vset(j); }
}
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[2]) * 2654435761ULL;
    long maxsteps = atol(argv[3]);
    int noise = argc > 4 ? atoi(argv[4]) : 20;
    if (fscanf(f, "%d %d %d", &nv, &nc, &C) != 3) return 2;
    rs_ = malloc(sizeof(int) * (nc + 1)); int cap = 1 << 20; rv = malloc(sizeof(int) * cap); ra = malloc(sizeof(int) * cap);
    int nz = 0;
    for (int j = 0; j < nc; j++) {
        int m; if (fscanf(f, "%d", &m) != 1) return 2;
        rs_[j] = nz;
        for (int i = 0; i < m; i++) { if (fscanf(f, "%d %d", &rv[nz], &ra[nz]) != 2) return 2; nz++; }
    }
    rs_[nc] = nz;
    cs = calloc(nv + 1, sizeof(int)); cr = malloc(sizeof(int) * nz); ca = malloc(sizeof(int) * nz);
    for (int t = 0; t < nz; t++) cs[rv[t] + 1]++;
    for (int k = 0; k < nv; k++) cs[k + 1] += cs[k];
    int *fill = calloc(nv, sizeof(int));
    for (int j = 0; j < nc; j++) for (int t = rs_[j]; t < rs_[j + 1]; t++) { int k = rv[t]; cr[cs[k] + fill[k]] = j; ca[cs[k] + fill[k]] = ra[t]; fill[k]++; }
    load = calloc(nc, sizeof(int)); y = calloc(nv, sizeof(int)); viol = malloc(sizeof(int) * nc); vpos = malloc(sizeof(int) * nc);
    w = malloc(sizeof(long) * nc);
    for (int j = 0; j < nc; j++) { vpos[j] = -1; w[j] = 1; }
    nviol = 0; for (int j = 0; j < nc; j++) vset(j);
    for (int i = 0; i < 6; i++) rnd();
    long best = 1L << 60, cost = 0; for (int j = 0; j < nc; j++) cost += pen(load[j]);
    int *cand = malloc(sizeof(int) * nv), *cd = malloc(sizeof(int) * nv);
    for (long step = 0; step < maxsteps && nviol; step++) {
        int j = viol[rnd() % nviol], n = 0, want = load[j] < 1 ? 0 : 1;
        for (int t = rs_[j]; t < rs_[j + 1]; t++) if (y[rv[t]] == want) cand[n++] = rv[t];
        int pick;
        if ((int)(rnd() % 1000) < noise) pick = cand[rnd() % n];
        else {
            long bd = 1L << 60; int nb = 0;
            for (int i = 0; i < n; i++) { long d = dl(cand[i], 1); if (d < bd) { bd = d; nb = 0; } if (d == bd) cd[nb++] = cand[i]; }
            pick = cd[rnd() % nb];
            if (bd >= 0) for (int i = 0; i < nviol; i++) w[viol[i]]++;
        }
        cost += dl(pick, 0); flip(pick);
        if (cost < best) best = cost;
    }
    if (!nviol) { printf("FOUND\n"); for (int k = 0; k < nv; k++) if (y[k]) printf("%d ", k); printf("\n"); return 0; }
    printf("NOTFOUND %ld\n", best); return 1;
}
