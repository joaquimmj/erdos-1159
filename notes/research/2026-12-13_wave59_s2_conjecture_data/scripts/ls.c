/* ls.c — plain weighted local search for (1..C)-sets in PG(2,q), no symmetry.
 * Violations: lines of load 0 and lines of load > C.  Line weights grow on violated lines (breakout).
 * Start: uniformly random set of size s0.  Moves: pick a random violated line; if empty, add the best
 * point on it; if overloaded, remove the best point of S on it (best = least weighted delta, random ties).
 * usage: ls input.txt(q tables, n ignored) C s0 maxsteps seed out.txt
 */
#include "common.h"
#include "plane.h"
static int **PL, **LP; /* point -> lines, line -> points */
int main(int argc, char **argv) {
    read_input(argv[1]); int C = atoi(argv[2]), s0 = atoi(argv[3]); long maxsteps = atol(argv[4]);
    rng_state ^= atoll(argv[5]) * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 10; i++) rnd();
    build_points();
    PL = malloc(sizeof(int*) * N); LP = malloc(sizeof(int*) * N);
    int *pc = calloc(N, sizeof(int)), *lc = calloc(N, sizeof(int));
    for (int i = 0; i < N; i++) { PL[i] = malloc(sizeof(int) * (q + 1)); LP[i] = malloc(sizeof(int) * (q + 1)); }
    for (int L = 0; L < N; L++) for (int P = 0; P < N; P++) if (!dot(PT[L], PT[P])) { LP[L][lc[L]++] = P; PL[P][pc[P]++] = L; }
    char *x = calloc(N, 1); int *ld = calloc(N, sizeof(int)); long *w = malloc(sizeof(long) * N);
    for (int L = 0; L < N; L++) w[L] = 1;
    for (int k = 0; k < s0; k++) { int P = rnd() % N; if (!x[P]) { x[P] = 1; for (int j = 0; j <= q; j++) ld[PL[P][j]]++; } }
    int *viol = malloc(sizeof(int) * N), *vpos = malloc(sizeof(int) * N), nv = 0;
    for (int L = 0; L < N; L++) { vpos[L] = -1; if (ld[L] == 0 || ld[L] > C) { vpos[L] = nv; viol[nv++] = L; } }
    #define UPD(L) do { int bad = (ld[L] == 0 || ld[L] > C); if (bad && vpos[L] < 0) { vpos[L] = nv; viol[nv++] = L; } \
        else if (!bad && vpos[L] >= 0) { int y = viol[--nv]; viol[vpos[L]] = y; vpos[y] = vpos[L]; vpos[L] = -1; } } while (0)
    long step;
    for (step = 0; step < maxsteps && nv > 0; step++) {
        int L = viol[rnd() % nv];
        int add = (ld[L] == 0);
        long bestd = 1L << 60; int bestP = -1, ties = 0;
        for (int j = 0; j <= q; j++) {
            int P = LP[L][j]; if (x[P] == add) continue;
            long d = 0;
            for (int k = 0; k <= q; k++) { int M2 = PL[P][k], l = ld[M2];
                if (add) { if (l == 0) d -= w[M2]; else if (l >= C) d += w[M2]; }
                else { if (l == 1) d += w[M2]; else if (l > C) d -= w[M2]; } }
            if (d < bestd) { bestd = d; bestP = P; ties = 1; } else if (d == bestd && rnd() % (++ties) == 0) bestP = P;
        }
        if (bestd >= 0) { for (int v = 0; v < nv; v++) w[viol[v]]++; }
        if (bestd > 0 && rnd() % 4) continue;
        int P = bestP; x[P] = !x[P];
        for (int k = 0; k <= q; k++) { int M2 = PL[P][k]; ld[M2] += x[P] ? 1 : -1; UPD(M2); }
    }
    int sz = 0; for (int P = 0; P < N; P++) sz += x[P];
    if (nv == 0) {
        FILE *f = fopen(argv[6], "w");
        fprintf(f, "# PG(2,%d) (1..%d)-set, size %d, plain weighted local search (ls.c), seed %s, steps %ld\n", q, C, sz, argv[5], step);
        for (int P = 0; P < N; P++) if (x[P]) fprintf(f, "%d %d %d\n", PT[P][0], PT[P][1], PT[P][2]);
        fclose(f);
        printf("FOUND q %d C %d size %d steps %ld\n", q, C, sz, step);
    } else printf("FAIL q %d C %d viol %d steps %ld\n", q, C, nv, step);
    return 0;
}
