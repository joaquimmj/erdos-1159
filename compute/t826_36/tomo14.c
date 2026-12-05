/* Tomography search over all p+1 directions of AG(2,p) (p prime <= 13): find affine sets A, |A| = N, such that for
   every direction d (d = 0..p-1: slope m = d, lines {b - m a = c}; d = p: vertical, lines {a = c}) the size vector
   n_d(c) = |A cap line_c| is an arrangement of one of the allowed profiles of d (profile = tag + counts of sizes 0..4),
   and the multiset of the p+1 chosen tags equals one of the allowed multisets.
   Pruning lemma: F_k(x,y) = sum_{(a,b) in A} (x b + y a)^k is a binary form of degree k; direction d has the
   representative z_d = (1,-m) (slope m) or (0,1) (vertical), and sum_c n_d(c) c^k = F_k(z_d). A binary form of degree
   k is fixed by its values at k+1 distinct projective points (projective Lagrange: F(z) = sum_j F(z_j) prod_{i!=j}
   [z,z_i]/[z_j,z_i], [z,w] = z0 w1 - z1 w0). With d directions chosen, F_1..F_{d-1} are predicted at every other
   direction from the first k+1 chosen ones. A node is cut when some open direction has no candidate with the
   predicted moments, or the partial tag multiset fits under no allowed multiset.
   Normalisation (maps (a,b) -> (beta a + g, beta b + h) fix every direction): direction n1 restricted to configs
   that are lex-min under c -> beta c + e, direction n2 to lex-min translates (n1 = -1 / n2 = -1: none).
   Leaf: A rebuilt (P in A iff sum over the p+1 lines through P of n = N + p, else must be N), every line checked.
   input: p N ntags / for d = 0..p: nprof, nprof lines "tag c0 c1 c2 c3 c4" / nms, nms lines of ntags counts / n1 n2
   usage: tomo14 [maxprint [chunk chunks]] < input */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MP 13
#define ND (MP + 1)
#define MT 32
typedef struct { unsigned char v[MP], mo[MP], tag; } Cfg;      /* mo[k-1] = moment k, k = 1..p-1 */
static int p, N, ntags, PW[MP][MP + 1], INV[MP], z[ND][2];
static Cfg *cand[ND]; static int ncand[ND];
static int nms, ms[4096][MT], n1 = -1, n2 = -1;
static long long nodes[ND + 2], sols; static int maxprint = 20, chunk = 0, chunks = 1;
static int progress;
static int used[ND], order[ND], pick[ND], tagc[MT];
static void add(int d, unsigned char *v, int tag) {
    if ((ncand[d] & (ncand[d] - 1)) == 0) cand[d] = realloc(cand[d], sizeof(Cfg) * (2 * ncand[d] + 1));
    Cfg *c = &cand[d][ncand[d]++]; memcpy(c->v, v, p); c->tag = tag;
    for (int k = 1; k < p; k++) { int s = 0; for (int x = 0; x < p; x++) s += v[x] * PW[x][k]; c->mo[k - 1] = s % p; }
}
static int lexlt(unsigned char *a, unsigned char *b) { for (int x = 0; x < p; x++) if (a[x] != b[x]) return a[x] < b[x]; return 0; }
static int keep(int d, unsigned char *v) {
    unsigned char w[MP];
    if (d == n1) { for (int be = 1; be < p; be++) for (int e = 0; e < p; e++) {
        for (int c = 0; c < p; c++) w[(be * c + e) % p] = v[c];
        if (lexlt(w, v)) return 0; } }
    if (d == n2) { for (int e = 1; e < p; e++) { for (int c = 0; c < p; c++) w[(c + e) % p] = v[c]; if (lexlt(w, v)) return 0; } }
    return 1;
}
static int cnt[5]; static unsigned char cur[MP];
static void gen(int d, int pos, int tag) {
    if (pos == p) { if (keep(d, cur)) add(d, cur, tag); return; }
    for (int s = 0; s < 5; s++) if (cnt[s]) { cnt[s]--; cur[pos] = s; gen(d, pos + 1, tag); cnt[s]++; }
}
static int cmpc(const void *a, const void *b) { return memcmp(((Cfg *)a)->mo, ((Cfg *)b)->mo, p - 1); }
static void range(int d, unsigned char *pre, int K, int *lo, int *hi) {
    int l = 0, h = ncand[d];
    while (l < h) { int mid = (l + h) / 2; if (memcmp(cand[d][mid].mo, pre, K) < 0) l = mid + 1; else h = mid; }
    *lo = l; h = ncand[d];
    while (l < h) { int mid = (l + h) / 2; if (memcmp(cand[d][mid].mo, pre, K) <= 0) l = mid + 1; else h = mid; }
    *hi = l;
}
static int br(int a, int b) { return ((z[a][0] * z[b][1] - z[a][1] * z[b][0]) % p + p) % p; }
static int tags_ok(void) {
    for (int i = 0; i < nms; i++) { int ok = 1; for (int t = 0; t < ntags && ok; t++) if (tagc[t] > ms[i][t]) ok = 0; if (ok) return 1; }
    return 0;
}
static void leaf(void) {
    static int in[MP][MP]; int n = 0;
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) {
        int s = cand[p][pick[p]].v[a];
        for (int m = 0; m < p; m++) s += cand[m][pick[m]].v[((b - m * a) % p + p) % p];
        if (s == N + p) { in[a][b] = 1; n++; } else if (s == N) in[a][b] = 0; else return;
    }
    if (n != N) return;
    for (int c = 0; c < p; c++) { int s = 0; for (int b = 0; b < p; b++) s += in[c][b]; if (s != cand[p][pick[p]].v[c]) return; }
    for (int m = 0; m < p; m++) for (int c = 0; c < p; c++) { int s = 0;
        for (int a = 0; a < p; a++) s += in[a][(m * a + c) % p];
        if (s != cand[m][pick[m]].v[c]) return; }
    sols++;
    if (sols <= maxprint) { printf("SOL"); for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) if (in[a][b]) printf(" %d,%d", a, b);
        printf(" tags"); for (int d = 0; d <= p; d++) printf(" %d", cand[d][pick[d]].tag); printf("\n"); fflush(stdout); }
}
/* pred[d][k-1]: predicted moment k of direction d (valid for k <= depth - 1) */
static long long tick;
static void rec(int dep, unsigned char pred[ND][MP]) {
    nodes[dep]++;
    if (progress && (++tick & ((1 << 22) - 1)) == 0) { fprintf(stderr, "nodes:"); for (int e = 0; e <= p + 1; e++) fprintf(stderr, " %lld", nodes[e]); fprintf(stderr, "\n"); }
    if (dep == p + 1) { if (tags_ok()) leaf(); return; }
    int K = dep - 1 < p - 1 ? dep - 1 : p - 1; if (K < 0) K = 0;
    int best = -1, blo = 0, bhi = 0;
    for (int d = 0; d <= p; d++) if (!used[d]) {
        int lo, hi; range(d, pred[d], K, &lo, &hi);
        if (lo == hi) return;
        if (best < 0 || hi - lo < bhi - blo) { best = d; blo = lo; bhi = hi; }
    }
    if (dep == 0) { if (n1 >= 0) { range(n1, pred[n1], 0, &blo, &bhi); best = n1; } }
    used[best] = 1; order[dep] = best;
    unsigned char np[ND][MP];
    for (int i = blo; i < bhi; i++) {
        if (dep == 0 && (i - blo) % chunks != chunk) continue;
        Cfg *c = &cand[best][i];
        tagc[c->tag]++;
        if (tags_ok()) {
            pick[best] = i;
            memcpy(np, pred, sizeof(np));
            int k = dep;                     /* moment k now predictable from order[0..k] */
            if (k >= 1 && k <= p - 1) {
                int val[ND];
                for (int j = 0; j <= k; j++) val[j] = cand[order[j]][pick[order[j]]].mo[k - 1];
                for (int d = 0; d <= p; d++) if (!used[d]) {
                    int s = 0;
                    for (int j = 0; j <= k; j++) { int num = 1, den = 1;
                        for (int i2 = 0; i2 <= k; i2++) if (i2 != j) { num = num * br(d, order[i2]) % p; den = den * br(order[j], order[i2]) % p; }
                        s = (s + val[j] * num % p * INV[den]) % p; }
                    np[d][k - 1] = s;
                }
            }
            rec(dep + 1, np);
        }
        tagc[c->tag]--;
        if (dep == 0 && progress) { fprintf(stderr, "branch %d/%d done:", i - blo, bhi - blo); for (int e = 0; e <= p + 1; e++) fprintf(stderr, " %lld", nodes[e]); fprintf(stderr, "\n"); }
    }
    used[best] = 0;
}
int main(int argc, char **argv) {
    if (argc > 1) maxprint = atoi(argv[1]);
    progress = getenv("PROGRESS") != NULL;
    if (argc > 3) { chunk = atoi(argv[2]); chunks = atoi(argv[3]); }
    if (scanf("%d %d %d", &p, &N, &ntags) != 3 || p > MP || ntags > MT) return 1;
    for (int x = 0; x < p; x++) { PW[x][0] = 1; for (int k = 1; k <= p; k++) PW[x][k] = PW[x][k - 1] * x % p; }
    for (int x = 1; x < p; x++) for (int y = 1; y < p; y++) if (x * y % p == 1) INV[x] = y;
    for (int m = 0; m < p; m++) { z[m][0] = 1; z[m][1] = (p - m) % p; } z[p][0] = 0; z[p][1] = 1;
    static int prof[ND][256][6], nprof[ND];
    for (int d = 0; d <= p; d++) { if (scanf("%d", &nprof[d]) != 1) return 1;
        for (int i = 0; i < nprof[d]; i++) for (int s = 0; s < 6; s++) if (scanf("%d", &prof[d][i][s]) != 1) return 1; }
    if (scanf("%d", &nms) != 1 || nms > 4096) return 1;
    for (int i = 0; i < nms; i++) for (int t = 0; t < ntags; t++) if (scanf("%d", &ms[i][t]) != 1) return 1;
    if (scanf("%d %d", &n1, &n2) != 2) return 1;
    for (int d = 0; d <= p; d++) {
        for (int i = 0; i < nprof[d]; i++) { int t = 0; for (int s = 0; s < 5; s++) { cnt[s] = prof[d][i][s + 1]; t += cnt[s]; }
            if (t != p) { fprintf(stderr, "bad profile\n"); return 1; } gen(d, 0, prof[d][i][0]); }
        qsort(cand[d], ncand[d], sizeof(Cfg), cmpc);
        fprintf(stderr, "direction %d: %d candidates\n", d, ncand[d]);
    }
    unsigned char pred[ND][MP]; memset(pred, 0, sizeof(pred));
    rec(0, pred);
    printf("nodes"); for (int d = 0; d <= p + 1; d++) printf(" %lld", nodes[d]); printf("\nleaves %lld sols %lld\n", nodes[p + 1], sols);
    return 0;
}
