/* Focused local search for a point set S of a finite projective plane with every line load in [1, C].
 *
 * usage: lsearch PLANEFILE C SEED MAXSTEPS [NOISE_PERMILLE] [TABU] [WEIGHTING]
 * PLANEFILE: first line "N k", then N lines with k point indices each.
 * Prints "FOUND size" and the point indices on one line, or "NOTFOUND bestcost".
 *
 * Penalty of a line with load x: max(0, 1-x) + max(0, x-C).  Each step picks a random violated line;
 * an empty line proposes adding one of its points, an overloaded line proposes removing one of its
 * points in S; the candidate with the best penalty change (non-tabu, or aspirating) is flipped,
 * or a random candidate with probability NOISE.  With WEIGHTING = 1 the change is measured with line
 * weights, and every violated line gains weight 1 whenever the chosen flip does not decrease the
 * weighted penalty (breakout method).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned long long rs;
static inline unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }

int N, K, C;
int *L, *PL;          /* L[l*K+i] points of line l; PL[p*K+i] lines through p */
int *load, *inS, *viol, *vpos, nviol, *w;
long *last;

static inline int pen(int x) { return (x < 1 ? 1 - x : 0) + (x > C ? x - C : 0); }
static void vset(int l) {
    int v = pen(load[l]) > 0;
    if (v && vpos[l] < 0) { vpos[l] = nviol; viol[nviol++] = l; }
    else if (!v && vpos[l] >= 0) { int j = vpos[l], m = viol[--nviol]; viol[j] = m; vpos[m] = j; vpos[l] = -1; }
}
static int delta(int p) {
    int d = 0, s = inS[p] ? -1 : 1;
    for (int i = 0; i < K; i++) { int l = PL[p * K + i]; d += pen(load[l] + s) - pen(load[l]); }
    return d;
}
static long wdelta(int p) {
    long d = 0; int s = inS[p] ? -1 : 1;
    for (int i = 0; i < K; i++) { int l = PL[p * K + i]; d += (long)w[l] * (pen(load[l] + s) - pen(load[l])); }
    return d;
}
static void flip(int p) {
    int s = inS[p] ? -1 : 1;
    inS[p] ^= 1;
    for (int i = 0; i < K; i++) { int l = PL[p * K + i]; load[l] += s; vset(l); }
}

int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    C = atoi(argv[2]); rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[3]) * 2654435761ULL; if (!rs) rs = 1;
    long maxsteps = atol(argv[4]);
    int noise = argc > 5 ? atoi(argv[5]) : 30;
    int tabu = argc > 6 ? atoi(argv[6]) : 10;
    int weighting = argc > 7 ? atoi(argv[7]) : 0;   /* 1: breakout line weights */
    if (fscanf(f, "%d %d", &N, &K) != 2) return 2;
    L = malloc(sizeof(int) * N * K); PL = malloc(sizeof(int) * N * K);
    int *deg = calloc(N, sizeof(int));
    for (int l = 0; l < N; l++) for (int i = 0; i < K; i++) {
        int p; if (fscanf(f, "%d", &p) != 1) return 2;
        L[l * K + i] = p; PL[p * K + deg[p]++] = l;
    }
    for (int p = 0; p < N; p++) if (deg[p] != K) { fprintf(stderr, "bad degree\n"); return 2; }
    for (int i = 0; i < 6; i++) rnd();
    load = calloc(N, sizeof(int)); inS = calloc(N, sizeof(int)); viol = malloc(sizeof(int) * N);
    vpos = malloc(sizeof(int) * N); last = malloc(sizeof(long) * N);
    w = malloc(sizeof(int) * N); for (int i = 0; i < N; i++) w[i] = 1;
    for (int i = 0; i < N; i++) { vpos[i] = -1; last[i] = -1000000; }
    nviol = 0;
    for (int l = 0; l < N; l++) vset(l);
    int cost = N, best = N;
    int cand[1024], cd[1024];
    for (long step = 0; step < maxsteps; step++) {
        if (nviol == 0) break;
        int l = viol[rnd() % nviol];
        int nc = 0, want = load[l] < 1 ? 0 : 1;
        for (int i = 0; i < K; i++) { int p = L[l * K + i]; if (inS[p] == want) cand[nc++] = p; }
        int pick;
        if ((int)(rnd() % 1000) < noise) pick = cand[rnd() % nc];
        else {
            long bd = 1L << 60; int nb = 0;
            for (int i = 0; i < nc; i++) {
                int p = cand[i];
                long d = weighting ? wdelta(p) : delta(p);
                int ok = (step - last[p] > tabu) || (cost + delta(p) < best);
                if (!ok) d += 1L << 40;
                if (d < bd) { bd = d; nb = 0; }
                if (d == bd) cd[nb++] = p;
            }
            pick = cd[rnd() % nb];
            if (weighting && bd >= 0) for (int i = 0; i < nviol; i++) w[viol[i]]++;
        }
        cost += delta(pick);
        flip(pick); last[pick] = step;
        if (cost < best) best = cost;
    }
    if (nviol == 0) {
        int s = 0; for (int p = 0; p < N; p++) s += inS[p];
        printf("FOUND %d\n", s);
        for (int p = 0; p < N; p++) if (inS[p]) printf("%d ", p);
        printf("\n");
        return 0;
    }
    printf("NOTFOUND %d\n", best);
    return 1;
}
