/* Config-level (tomography) search for an affine set A in AG(2,p) with prescribed column sizes ncol[x] and, for every
   slope m = 0..p-1, a list of allowed size multisets ("profiles") of the p lines y = m x + c.
   Implied constraint used for pruning (proof in NOTE_t640.md): P_k(m) = sum_c n_m(c) c^k = sum_A (b - m a)^k, and
   Q_k(m) = P_k(m) - (-m)^k Sigma_k, Sigma_k = sum_x ncol[x] x^k, has degree <= k-1 in m (k = 1..p-1).
   Normalisation: slope s0 (if s0 >= 0) is restricted to lex-min translates (y -> y + delta shifts every intercept).
   At a leaf (all p slopes chosen) A is rebuilt (point (a,b) is in A iff ncol[a] + sum_m n_m(b - m a) = N + p, where
   N = |A|; every point must give N or N + p) and every line size is checked; surviving sets are printed.
   input (stdin): p N / ncol[0..p-1] / s0 / for m = 0..p-1: nprof, then nprof lines of 5 counts (sizes 0..4).
   output: nodes per depth, leaves, "SOL" lines.  usage: tomod [maxprint [chunk chunks]] < input */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXP 13
typedef struct { unsigned char v[MAXP], mo[MAXP]; } Cfg;     /* mo[k-1] = P_k, k = 1..p-1 */
static int p, N, ncol[MAXP], s0, PW[MAXP][MAXP + 1], INV[MAXP], Sig[MAXP];
static Cfg *cand[MAXP]; static int ncand[MAXP];
static long long nodes[MAXP + 2], leaves, sols;
static int chosen[MAXP], order[MAXP], cfgidx[MAXP], used[MAXP];
static int prof[MAXP][64][5], nprof[MAXP];
static void add(int m, unsigned char *v) {
    if ((ncand[m] & (ncand[m] - 1)) == 0) cand[m] = realloc(cand[m], sizeof(Cfg) * (2 * ncand[m] + 1));
    Cfg *c = &cand[m][ncand[m]++]; memcpy(c->v, v, p);
    for (int k = 1; k < p; k++) { int s = 0; for (int x = 0; x < p; x++) s += v[x] * PW[x][k]; c->mo[k - 1] = s % p; }
}
static int cnt[5]; static unsigned char cur[MAXP];
static void gen(int m, int pos) {
    if (pos == p) {
        if (m == s0) {      /* keep only lex-min translate */
            for (int d = 1; d < p; d++) { int cmp = 0;
                for (int x = 0; x < p && !cmp; x++) cmp = (int)cur[(x + d) % p] - (int)cur[x];
                if (cmp < 0) return; }
        }
        add(m, cur); return;
    }
    for (int z = 0; z < 5; z++) if (cnt[z]) { cnt[z]--; cur[pos] = z; gen(m, pos + 1); cnt[z]++; }
}
static int cmpc(const void *a, const void *b) { return memcmp(((Cfg *)a)->mo, ((Cfg *)b)->mo, p - 1); }
/* range of candidates of slope m whose first d moments equal pre[0..d-1] */
static void range(int m, unsigned char *pre, int d, int *lo, int *hi) {
    int l = 0, h = ncand[m];
    while (l < h) { int mid = (l + h) / 2; if (memcmp(cand[m][mid].mo, pre, d) < 0) l = mid + 1; else h = mid; }
    *lo = l; h = ncand[m];
    while (l < h) { int mid = (l + h) / 2; if (memcmp(cand[m][mid].mo, pre, d) <= 0) l = mid + 1; else h = mid; }
    *hi = l;
}
static int maxprint, chunk = 0, chunks = 1;
static void leaf(void) {
    leaves++;
    static int inA[MAXP][MAXP]; int n = 0;
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) {
        int s = ncol[a];
        for (int m = 0; m < p; m++) s += cand[m][cfgidx[m]].v[((b - m * a) % p + p) % p];
        if (s == N) inA[a][b] = 0; else if (s == N + p) { inA[a][b] = 1; n++; } else return;
    }
    if (n != N) return;
    for (int a = 0; a < p; a++) { int s = 0; for (int b = 0; b < p; b++) s += inA[a][b]; if (s != ncol[a]) return; }
    for (int m = 0; m < p; m++) for (int c = 0; c < p; c++) { int s = 0;
        for (int a = 0; a < p; a++) s += inA[a][(m * a + c) % p];
        if (s != cand[m][cfgidx[m]].v[c]) return; }
    sols++;
    if (sols <= maxprint) { printf("SOL"); for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) if (inA[a][b]) printf(" %d,%d", a, b); printf("\n"); fflush(stdout); }
}
/* pred[m][k-1] = predicted P_k(m) for k <= d */
static void rec(int d, unsigned char pred[MAXP][MAXP]) {
    nodes[d]++;
    if (d == p) { leaf(); return; }
    int best = -1, blo = 0, bhi = 0;
    for (int m = 0; m < p; m++) if (!used[m]) {
        int lo, hi; range(m, pred[m], d < p - 1 ? d : p - 1, &lo, &hi);
        if (lo == hi) return;
        if (best < 0 || hi - lo < bhi - blo) { best = m; blo = lo; bhi = hi; }
    }
    used[best] = 1; order[d] = best;
    unsigned char np[MAXP][MAXP];
    for (int i = blo; i < bhi; i++) {
        if (d == 0 && (i - blo) % chunks != chunk) continue;
        cfgidx[best] = i;
        int k = d + 1;                                   /* Q_k now determined by order[0..k-1] */
        memcpy(np, pred, sizeof(np));
        if (k <= p - 1) {
            int q[MAXP];
            /* Q_k(t) = P_k(t) - (-t)^k Sigma_k */
            for (int j = 0; j < k; j++) { int t = order[j]; int mt = (p - t) % p;
                q[j] = (((int)cand[t][cfgidx[t]].mo[k - 1] - PW[mt][k] * Sig[k]) % p + p * p) % p; }
            for (int m = 0; m < p; m++) if (!used[m]) {
                int val = 0;
                for (int j = 0; j < k; j++) { int num = 1, den = 1;
                    for (int i2 = 0; i2 < k; i2++) if (i2 != j) {
                        num = num * ((m - order[i2] + p) % p) % p; den = den * ((order[j] - order[i2] + p) % p) % p; }
                    val = (val + q[j] * num % p * INV[den]) % p; }
                int mm = (p - m) % p;
                np[m][k - 1] = (val + PW[mm][k] * Sig[k]) % p;
            }
        }
        rec(d + 1, np);
    }
    used[best] = 0;
}
int main(int argc, char **argv) {
    maxprint = argc > 1 ? atoi(argv[1]) : 20;
    if (argc > 3) { chunk = atoi(argv[2]); chunks = atoi(argv[3]); }   /* depth-0 branches i with i mod chunks == chunk */
    if (scanf("%d %d", &p, &N) != 2) return 1;
    for (int x = 0; x < p; x++) scanf("%d", &ncol[x]);
    scanf("%d", &s0);
    for (int x = 0; x < p; x++) { PW[x][0] = 1; for (int k = 1; k <= p; k++) PW[x][k] = PW[x][k - 1] * x % p; }
    for (int x = 1; x < p; x++) for (int y = 1; y < p; y++) if (x * y % p == 1) INV[x] = y;
    for (int k = 1; k < p; k++) { int s = 0; for (int x = 0; x < p; x++) s += ncol[x] * PW[x][k]; Sig[k] = s % p; }
    for (int m = 0; m < p; m++) {
        scanf("%d", &nprof[m]);
        for (int i = 0; i < nprof[m]; i++) { for (int z = 0; z < 5; z++) scanf("%d", &prof[m][i][z]);
            memcpy(cnt, prof[m][i], sizeof(cnt)); gen(m, 0); }
        qsort(cand[m], ncand[m], sizeof(Cfg), cmpc);
        fprintf(stderr, "slope %d: %d candidates\n", m, ncand[m]);
    }
    unsigned char pred[MAXP][MAXP]; memset(pred, 0, sizeof(pred));
    rec(0, pred);
    printf("nodes"); for (int d = 0; d <= p; d++) printf(" %lld", nodes[d]); printf("\nleaves %lld sols %lld\n", nodes[p], sols);
    return 0;
}
