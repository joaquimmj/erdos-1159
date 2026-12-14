/* conic.c — richest nondegenerate conic: max over all conics C of |S ∩ C| (exhaustive over the
 * (q^6-1)/(q-1) coefficient vectors), keeping only conics with exactly q+1 points, not collinear.
 * Also reports the best over all conics (degenerate allowed).  usage: conic input.txt */
#include "common.h"
#include "plane.h"
static int mono(const int *P, int k) {
    switch (k) { case 0: return M(P[0],P[0]); case 1: return M(P[1],P[1]); case 2: return M(P[2],P[2]);
                 case 3: return M(P[0],P[1]); case 4: return M(P[0],P[2]); default: return M(P[1],P[2]); }
}
int main(int argc, char **argv) {
    read_input(argv[1]); build_points();
    int (*ms)[6] = malloc(sizeof(int[6]) * n), (*mp)[6] = malloc(sizeof(int[6]) * N);
    for (int i = 0; i < n; i++) for (int k = 0; k < 6; k++) ms[i][k] = mono(S[i], k);
    for (int i = 0; i < N; i++) for (int k = 0; k < 6; k++) mp[i][k] = mono(PT[i], k);
    int best = 0, bestall = 0; long nbest = 0; int c[6];
    long total = 0;
    for (int lead = 0; lead < 6; lead++) {
        int free = 5 - lead; long cnt = 1; for (int k = 0; k < free; k++) cnt *= q;
        for (long t = 0; t < cnt; t++) {
            for (int k = 0; k < lead; k++) c[k] = 0; c[lead] = 1; long r = t;
            for (int k = lead + 1; k < 6; k++) { c[k] = r % q; r /= q; }
            int h = 0;
            for (int i = 0; i < n; i++) {
                int v = 0; for (int k = 0; k < 6; k++) if (c[k]) v = A(v, M(c[k], ms[i][k]));
                if (!v) h++;
            }
            total++;
            if (h > bestall) bestall = h;
            if (h < best || h < 3) continue;
            /* nondegeneracy: exactly q+1 points in the plane, not all collinear */
            int np = 0, pts[3], k3 = 0;
            for (int i = 0; i < N && np <= q + 1; i++) {
                int v = 0; for (int k = 0; k < 6; k++) if (c[k]) v = A(v, M(c[k], mp[i][k]));
                if (!v) { if (k3 < 3) pts[k3++] = i; np++; }
            }
            if (np != q + 1 || k3 < 3) continue;
            int ln[3]; cross(PT[pts[0]], PT[pts[1]], ln);
            if (!dot(ln, PT[pts[2]])) continue;  /* first three collinear => double line (q+1 collinear) */
            if (h > best) { best = h; nbest = 1; } else nbest++;
        }
    }
    printf("q %d n %d conics %ld best_nondeg %d count_best %ld best_any %d\n", q, n, total, best, nbest, bestall);
    return 0;
}
