/* pencil.c — pencil-periodicity defect (necessary condition for split-torus almost-invariance).
 * For a vertex V and two side lines L0, L1 through V, the other q-1 lines through V are indexed by
 * log(lambda), lambda = cross ratio (in Z/(q-1)).  f = loads of S on these lines (V itself removed).
 * If S is eta-almost invariant under H = H_{s,t}^{(e)} with vertex V and sides L0, L1, then
 * (Lemma R) f is within L1-distance (C+1)^2/C * eta * |S| of a function of period P = index of the
 * image subgroup, P | q-1, P <= e*t.  dist_P(f) = sum over classes mod P of sum |f - median|.
 * Output, for each divisor P of q-1 with P <= Pmax: D_P = min over all V and side pairs of dist_P,
 * the mean of dist_P over all (V, pair), and an argmin.
 * usage: pencil input.txt Pmax
 */
#include "common.h"
#include "plane.h"
int main(int argc, char **argv) {
    read_input(argv[1]); int Pmax = atoi(argv[2]);
    build_points(); compute_loads();
    int Ss[1 << 16]; memset(Ss, 0, sizeof Ss);
    char *inS = calloc(N, 1); for (int i = 0; i < n; i++) inS[CODE2PT[code_of(S[i])]] = 1;
    int divs[64], nd = 0; for (int P = 1; P <= Pmax && P <= q - 1; P++) if ((q - 1) % P == 0) divs[nd++] = P;
    long best[64]; double sum[64]; long cntpairs = 0; int arg[64][3];
    for (int k = 0; k < nd; k++) { best[k] = 1L << 40; sum[k] = 0; }
    int *f = malloc(sizeof(int) * (q + 1)); int maxv = 0;
    for (int L = 0; L < N; L++) if (LOAD[L] > maxv) maxv = LOAD[L];
    int V1 = maxv + 2;
    int *cnt = malloc(sizeof(int) * (Pmax + 1) * V1);
    int *lg = malloc(sizeof(int) * (q + 1));
    for (int v = 0; v < N; v++) {
        const int *Vp = PT[v];
        /* reference line coordinate j with V[j] != 0: points with X_j = 0 */
        int j = Vp[0] ? 0 : (Vp[1] ? 1 : 2);
        int Ab[3] = {0,0,0}, Bb[3] = {0,0,0};
        Ab[(j+1)%3] = 1; Bb[(j+2)%3] = 1;   /* R(u) = A + u B, R(q) = B */
        for (int u = 0; u <= q; u++) {
            int R[3], ln[3];
            if (u < q) { for (int i = 0; i < 3; i++) R[i] = A(Ab[i], M(u, Bb[i])); }
            else { for (int i = 0; i < 3; i++) R[i] = Bb[i]; }
            cross(Vp, R, ln);
            f[u] = LOAD[CODE2PT[code_of(ln)]] - inS[v];
        }
        for (int u0 = 0; u0 <= q; u0++) for (int u1 = u0 + 1; u1 <= q; u1++) {
            /* lambda(u) = det(R(u),R(u0)) / det(R(u),R(u1)); 2D coords (u,1) or (1,0) */
            int a0 = u0 < q ? u0 : 1, b0 = u0 < q ? 1 : 0, a1 = u1 < q ? u1 : 1, b1 = u1 < q ? 1 : 0;
            for (int k = 0; k < nd; k++) memset(cnt + 0, 0, 0);
            long dist[64];
            for (int k = 0; k < nd; k++) {
                int P = divs[k];
                memset(cnt, 0, sizeof(int) * P * V1);
                if (k == 0) {
                    for (int u = 0; u <= q; u++) {
                        if (u == u0 || u == u1) { lg[u] = -1; continue; }
                        int a = u < q ? u : 1, b = u < q ? 1 : 0;
                        int n0 = SUB(M(a, b0), M(b, a0)), n1 = SUB(M(a, b1), M(b, a1));
                        lg[u] = (LOG[n0] - LOG[n1] + (q - 1)) % (q - 1);
                    }
                }
                for (int u = 0; u <= q; u++) if (lg[u] >= 0) cnt[(lg[u] % P) * V1 + f[u]]++;
                long d = 0; int half = (q - 1) / P;
                for (int c = 0; c < P; c++) {
                    int *h = cnt + c * V1, acc = 0, med = 0;
                    for (int x = 0; x < V1; x++) { acc += h[x]; if (2 * acc >= half) { med = x; break; } }
                    for (int x = 0; x < V1; x++) d += (long)h[x] * (x > med ? x - med : med - x);
                }
                dist[k] = d;
            }
            cntpairs++;
            for (int k = 0; k < nd; k++) {
                sum[k] += dist[k];
                if (dist[k] < best[k]) { best[k] = dist[k]; arg[k][0] = v; arg[k][1] = u0; arg[k][2] = u1; }
            }
        }
    }
    printf("q %d n %d Pmax %d\n", q, n, Pmax);
    for (int k = 0; k < nd; k++)
        printf("P %d D %ld Dfrac %.4f mean %.2f meanfrac %.4f argV %d,%d,%d\n", divs[k], best[k], (double)best[k] / n,
               sum[k] / cntpairs, sum[k] / cntpairs / n, PT[arg[k][0]][0], PT[arg[k][0]][1], PT[arg[k][0]][2]);
    return 0;
}
