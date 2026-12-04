/* tomv.c: independent tomography search (written from DISPATCH.md steps 3-5 only, not from tomod.c / tomo2d.c).
   A in AG(2,p), column sizes ncol[x] given; for each slope m the line-size vector n_m (indexed by intercept c,
   line y = m x + c) has one of the allowed count-vectors (multiset of sizes).
   Necessary condition used for pruning (checked numerically in test_lemma.py):
     P_k(m) = sum_c n_m(c) c^k = sum_{(a,b) in A} (b - m a)^k  (mod p), and
     Q_k(m) = P_k(m) - (-m)^k Sigma_k, Sigma_k = sum_x ncol(x) x^k, has degree <= k-1 in m  (1 <= k <= p-1).
   Slopes are fixed in the order ORD; after d slopes Q_1..Q_d are determined (Lagrange through the first k chosen
   slopes) and the next slope's vector must have P_1..P_d equal to the interpolated values: candidates of each slope
   are sorted by signature (P_1..P_{p-1}) and the matching range is found by binary search on the prefix.
   Normalisation (optional, NORM=1): (a,b) -> (a,b+delta) shifts every P_1 by |A| delta, so if p does not divide |A|
   one may assume P_1(ORD[0]) = 0.  Leaf: R(a,b) = ncol(a) + sum_m n_m(b - m a) must be |A| or |A| + p; A is rebuilt
   and every projection re-checked.  Input (stdin): p N norm / ncol[0..p-1] / for each slope m in 0..p-1: L, then L
   count-vectors of length p+1.  Optional argv[1] = J, argv[2] = NJ: only first-slope candidates with index = J mod NJ. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXP 13
static int p, N, norm, ncol[MAXP], ORD[MAXP], Sig[MAXP + 1], pw[MAXP][MAXP + 1];
typedef struct { unsigned char n[MAXP], s[MAXP]; } Cand;   /* s[k-1] = P_k, k = 1..p-1 */
static Cand *cand[MAXP]; static long ncand[MAXP], cap[MAXP];
static int lag[MAXP + 1][MAXP][MAXP];   /* lag[k][i][m]: Lagrange basis over the first k slopes of ORD, at m */
static int Q[MAXP + 1][MAXP];           /* Q[k][i] = Q_k at ORD[i] */
static int chosen[MAXP];                 /* index of chosen candidate for slope ORD[d] */
static long long nodes[MAXP + 1], leaves, sols;
static int J = 0, NJ = 1;

static int md(int x) { x %= p; return x < 0 ? x + p : x; }
static int inv(int x) { for (int y = 1; y < p; y++) if (x * y % p == 1) return y; abort(); }

static void addcand(int m, unsigned char *n) {
    if (ncand[m] == cap[m]) { cap[m] = cap[m] ? 2 * cap[m] : 1024; cand[m] = realloc(cand[m], cap[m] * sizeof(Cand)); }
    Cand *c = &cand[m][ncand[m]++];
    memcpy(c->n, n, p);
    for (int k = 1; k < p; k++) { int s = 0; for (int x = 0; x < p; x++) s += n[x] * pw[x][k]; c->s[k - 1] = s % p; }
}
static void gen(int m, int *cnt, unsigned char *n, int pos) {     /* all vectors with size multiset cnt */
    if (pos == p) { addcand(m, n); return; }
    for (int v = 0; v <= p; v++) if (cnt[v]) { cnt[v]--; n[pos] = v; gen(m, cnt, n, pos + 1); cnt[v]++; }
}
static int cmpc(const void *a, const void *b) { return memcmp(((Cand *)a)->s, ((Cand *)b)->s, p - 1); }

/* first index in [lo,hi) with s[0..len) >= key */
static long lowb(Cand *c, long lo, long hi, unsigned char *key, int len) {
    while (lo < hi) { long mid = (lo + hi) / 2; if (memcmp(c[mid].s, key, len) < 0) lo = mid + 1; else hi = mid; }
    return lo;
}

static void leaf(void) {
    leaves++;
    int R[MAXP][MAXP], cntA = 0;
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) {
        int r = ncol[a];
        for (int d = 0; d < p; d++) { int m = ORD[d]; r += cand[m][chosen[d]].n[md(b - m * a)]; }
        if (r == N + p) R[a][b] = 1, cntA++; else if (r == N) R[a][b] = 0; else return;
    }
    if (cntA != N) return;
    for (int a = 0; a < p; a++) { int s = 0; for (int b = 0; b < p; b++) s += R[a][b]; if (s != ncol[a]) return; }
    for (int d = 0; d < p; d++) { int m = ORD[d];
        for (int c = 0; c < p; c++) { int s = 0; for (int a = 0; a < p; a++) s += R[a][md(m * a + c)];
            if (s != cand[m][chosen[d]].n[c]) return; } }
    sols++;
    printf("SOL");
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) if (R[a][b]) printf(" %d,%d", a, b);
    printf("\n"); fflush(stdout);
}

static void dfs(int d) {
    nodes[d]++;
    if (d == p) { leaf(); return; }
    int m = ORD[d];
    unsigned char key[MAXP]; int len = d < p - 1 ? d : p - 1;
    for (int k = 1; k <= len; k++) {          /* Q_k determined by the first k chosen slopes */
        int q = 0; for (int i = 0; i < k; i++) q += Q[k][i] * lag[k][i][m];
        key[k - 1] = md(q + (k % 2 ? -1 : 1) * pw[m][k] * Sig[k]);
    }
    long lo = 0, hi = ncand[m];
    if (d == 0 && norm) { key[0] = 0; len = 1; }
    if (len) { long l2 = lowb(cand[m], lo, hi, key, len); key[len - 1]++;
               /* key[len-1] may become p: still a valid upper bound since stored values are < p */
               hi = lowb(cand[m], l2, hi, key, len); key[len - 1]--; lo = l2; }
    for (long i = lo; i < hi; i++) {
        if (d == 0 && (i - lo) % NJ != J) continue;
        Cand *c = &cand[m][i];
        chosen[d] = i;
        /* record Q_k(m) for k with this slope among the first k (k >= d+1), and verify k <= d via the key match */
        for (int k = d + 1; k < p; k++) Q[k][d] = md(c->s[k - 1] - (k % 2 ? -1 : 1) * pw[m][k] * Sig[k]);
        dfs(d + 1);
    }
}

int main(int argc, char **argv) {
    if (argc > 2) { J = atoi(argv[1]); NJ = atoi(argv[2]); }
    if (scanf("%d %d %d", &p, &N, &norm) != 3) return 2;
    for (int x = 0; x < p; x++) { pw[x][0] = 1; for (int k = 1; k <= p; k++) pw[x][k] = pw[x][k - 1] * x % p; }
    for (int x = 0; x < p; x++) if (scanf("%d", &ncol[x]) != 1) return 2;
    for (int k = 1; k < p; k++) { int s = 0; for (int x = 0; x < p; x++) s += ncol[x] * pw[x][k]; Sig[k] = s % p; }
    for (int m = 0; m < p; m++) {
        int L; if (scanf("%d", &L) != 1) return 2;
        for (int l = 0; l < L; l++) {
            int cnt[MAXP + 1], tot = 0;
            for (int v = 0; v <= p; v++) { if (scanf("%d", &cnt[v]) != 1) return 2; tot += cnt[v]; }
            if (tot != p) return 3;
            unsigned char n[MAXP]; gen(m, cnt, n, 0);
        }
        qsort(cand[m], ncand[m], sizeof(Cand), cmpc);
    }
    /* slope order: fewest candidates first (ties by slope) */
    for (int m = 0; m < p; m++) ORD[m] = m;
    for (int i = 0; i < p; i++) for (int j = i + 1; j < p; j++)
        if (ncand[ORD[j]] < ncand[ORD[i]]) { int t = ORD[i]; ORD[i] = ORD[j]; ORD[j] = t; }
    for (int k = 1; k <= p; k++) for (int i = 0; i < k && i < p; i++) for (int m = 0; m < p; m++) {
        int num = 1, den = 1;
        for (int j = 0; j < k; j++) if (j != i) { num = num * md(m - ORD[j]) % p; den = den * md(ORD[i] - ORD[j]) % p; }
        lag[k][i][m] = num * inv(den) % p;
    }
    if (norm && N % p == 0) return 4;
    dfs(0);
    printf("DONE p=%d N=%d norm=%d job=%d/%d leaves=%lld sols=%lld nodes=", p, N, norm, J, NJ, leaves, sols);
    for (int d = 0; d <= p; d++) printf("%lld%c", nodes[d], d < p ? ',' : '\n');
    return 0;
}
