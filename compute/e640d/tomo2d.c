/* Second, independent implementation of the config-level search of tomod.c (same input format).
   Fixed slope order s0, s0+1, ..., s0+p-1 (mod p); slope s0 restricted to lex-min translates.
   Pruning: Q_k(m) = P_k(m) - (-m)^k Sigma_k has degree <= k-1, i.e. its k-th forward difference vanishes; with the
   slopes taken consecutively, the next value is Q_k(m) = -sum_{j=0}^{k-1} (-1)^(k-j) C(k,j) Q_k(m-k+j) (k <= #chosen).
   Candidates are bucketed by (P_1, P_2, P_3) and filtered linearly on P_4.. P_d. No forward checking.
   Leaf: A rebuilt from all line sizes and checked against every line (columns and all slopes).
   usage: tomo2d [maxprint [chunk chunks]] < input   (input as tomod.c) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define P 13
static int p, N, ncol[P], s0, pw[P][P + 1], Sig[P], Ck[P + 1][P + 1];
typedef struct { unsigned char v[P]; unsigned char mo[P]; } C;
static C *cs[P]; static int nc[P];
static int *bk[P]; static int *bstart[P];       /* bucket by (P1,P2,P3) */
static long long nodes[P + 2], sols; static int maxprint, chunk = 0, chunks = 1; static long long br0 = 0;
static int pick[P];             /* index of chosen config of the i-th slope in the order */
static int Qv[P][P];            /* Qv[k][i] = Q_k at the i-th slope of the order */
static int slope(int i) { return (s0 + i) % p; }
static int cnt[5], buf[P];
static void push(int m) {
    if (m == s0) for (int d = 1; d < p; d++) for (int x = 0; x < p; x++) {
        int a = buf[(x + d) % p], b = buf[x]; if (a < b) return; if (a > b) break; }
    if (nc[m] % 4096 == 0) cs[m] = realloc(cs[m], sizeof(C) * (nc[m] + 4096));
    C *c = &cs[m][nc[m]++];
    for (int x = 0; x < p; x++) c->v[x] = buf[x];
    for (int k = 1; k < p; k++) { long s = 0; for (int x = 0; x < p; x++) s += buf[x] * pw[x][k]; c->mo[k] = s % p; }
}
static void gen(int m, int i) {
    if (i == p) { push(m); return; }
    for (int z = 0; z < 5; z++) if (cnt[z] > 0) { cnt[z]--; buf[i] = z; gen(m, i + 1); cnt[z]++; }
}
static int key3(const C *c) { return (c->mo[1] * p + (p > 2 ? c->mo[2] : 0)) * p + (p > 3 ? c->mo[3] : 0); }
static void check_leaf(void) {
    int in[P][P], tot = 0;
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) {
        int s = ncol[a];
        for (int i = 0; i < p; i++) { int m = slope(i); s += cs[m][pick[i]].v[(((b - m * a) % p) + p) % p]; }
        if (s != N && s != N + p) return;
        in[a][b] = (s == N + p); tot += in[a][b];
    }
    if (tot != N) return;
    for (int a = 0; a < p; a++) { int s = 0; for (int b = 0; b < p; b++) s += in[a][b]; if (s != ncol[a]) return; }
    for (int i = 0; i < p; i++) { int m = slope(i);
        for (int c = 0; c < p; c++) { int s = 0; for (int a = 0; a < p; a++) s += in[a][(m * a + c) % p];
            if (s != cs[m][pick[i]].v[c]) return; } }
    sols++;
    if (sols <= maxprint) { printf("SOL"); for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) if (in[a][b]) printf(" %d,%d", a, b); printf("\n"); }
}
static void dfs(int i) {         /* slopes 0..i-1 of the order chosen */
    nodes[i]++;
    if (i == p) { check_leaf(); return; }
    int m = slope(i), want[P], kmax = i < p - 1 ? i : p - 1;
    for (int k = 1; k <= kmax; k++) {          /* predicted P_k(m) from the k previous consecutive Q_k values */
        long q = 0;
        for (int j = 0; j < k; j++) { long t = (long)Ck[k][j] * Qv[k][i - k + j] % p; q += ((k - j) % 2) ? t : -t; }
        q = ((q % p) + p) % p;                 /* sum_{j<=k} (-1)^(k-j) C(k,j) Q(m-k+j) = 0 -> Q(m) = sum_{j<k} (-1)^(k-j+1) C(k,j) Q(..) */
        int mk = pw[(p - m) % p][k];
        want[k] = (q + (long)mk * Sig[k]) % p;
    }
    int lo, hi, *list;
    static int all[P][1];
    if (kmax >= 3 && p > 3) { int key = (want[1] * p + want[2]) * p + want[3]; lo = bstart[m][key]; hi = bstart[m][key + 1]; list = bk[m]; }
    else { lo = 0; hi = nc[m]; list = NULL; }
    (void)all;
    for (int t = lo; t < hi; t++) {
        int id = list ? list[t] : t; C *c = &cs[m][id]; int ok = 1;
        for (int k = 1; k <= kmax && ok; k++) if (c->mo[k] != want[k]) ok = 0;
        if (!ok) continue;
        if (i == 0 && (br0++) % chunks != chunk) continue;     /* depth-0 branches (slope s0 configs) split by index */
        pick[i] = id;
        for (int k = 1; k < p; k++) Qv[k][i] = ((c->mo[k] - (long)pw[(p - m) % p][k] * Sig[k]) % p + p) % p;
        dfs(i + 1);
    }
}
int main(int argc, char **argv) {
    maxprint = argc > 1 ? atoi(argv[1]) : 20;
    if (argc > 3) { chunk = atoi(argv[2]); chunks = atoi(argv[3]); }
    if (scanf("%d %d", &p, &N) != 2) return 1;
    for (int x = 0; x < p; x++) if (scanf("%d", &ncol[x]) != 1) return 1;
    if (scanf("%d", &s0) != 1) return 1;
    for (int x = 0; x < p; x++) { pw[x][0] = 1; for (int k = 1; k <= p; k++) pw[x][k] = pw[x][k - 1] * x % p; }
    for (int n = 0; n <= p; n++) { Ck[n][0] = 1; for (int k = 1; k <= n; k++) Ck[n][k] = (Ck[n - 1][k - 1] + (k < n ? Ck[n - 1][k] : 0)) % p; }
    for (int k = 1; k < p; k++) { long s = 0; for (int x = 0; x < p; x++) s += ncol[x] * pw[x][k]; Sig[k] = s % p; }
    for (int m = 0; m < p; m++) {
        int np; if (scanf("%d", &np) != 1) return 1;
        for (int t = 0; t < np; t++) { for (int z = 0; z < 5; z++) if (scanf("%d", &cnt[z]) != 1) return 1; gen(m, 0); }
        int nb = p * p * p; bstart[m] = calloc(nb + 1, sizeof(int)); bk[m] = malloc(sizeof(int) * (nc[m] + 1));
        int *fill = calloc(nb, sizeof(int));
        for (int t = 0; t < nc[m]; t++) bstart[m][key3(&cs[m][t]) + 1]++;
        for (int b = 0; b < nb; b++) bstart[m][b + 1] += bstart[m][b];
        for (int t = 0; t < nc[m]; t++) { int k = key3(&cs[m][t]); bk[m][bstart[m][k] + fill[k]++] = t; }
        free(fill);
    }
    dfs(0);
    printf("nodes"); for (int i = 0; i <= p; i++) printf(" %lld", nodes[i]); printf("\nleaves %lld sols %lld\n", nodes[p], sols);
    return 0;
}
