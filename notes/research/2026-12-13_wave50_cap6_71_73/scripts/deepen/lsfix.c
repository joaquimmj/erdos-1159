/* lsfix: copy of compute/lsinv/lsinv.c (wave-50 deepen) with two extra env options:
 *   FIX=o1,o2,..  orbits forced into the set (never flipped)   EXCL=o1,..  orbits forced out.
 * Everything else is unchanged.
 * Original header follows.
 * lsinv: search for a G-invariant blocking set of PG(2,p) with cap K, over an orbit-incidence instance.
 *
 * Problem: 0/1 variables x_o (one per point orbit); for every row r (one per line orbit):
 *              1 <= sum_o w_ro x_o <= K
 *          where w_ro = number of points of orbit o on a representative line of orbit r.
 *
 * usage: lsinv instance K seed maxsec [ls [init]]       weighted tabu local search (default), init = initial
 *                                                        density in percent (default 25)
 *        lsinv instance K seed maxsec dfs maxsel         complete branching search over sets of at most maxsel
 *                                                        orbits (maxsel = 0: no limit)
 *        lsinv instance K seed maxsec count maxsel       same, but counts the solutions reached as leaves of the
 *                                                        branching: a LOWER BOUND on the number of invariant
 *                                                        solutions (a solution strictly containing a leaf is not
 *                                                        counted); exact only for existence (zero vs nonzero)
 * Output (first line):
 *   SOL o1 o2 ...            orbit ids (0-based, in instance order) of a solution
 *   TRIVIAL_UNSAT row=r      some line orbit meets only orbits that put > K points on it: no invariant solution
 *   NOSOL best=.. ...        local search: time limit reached (no evidence of anything)
 *   EXHAUSTED maxsel=s ...   dfs finished: no invariant solution with <= s orbits (s = 0: none at all)
 *   DFS_TIMEOUT ...          dfs: time limit reached (no evidence of anything)
 *   COUNT nsol=.. / COUNT_TIMEOUT nsol=..   count mode (nsol is a lower bound, see above)
 * followed by a line "STAT ..." with iterations/nodes and time.
 * Instance format: comment lines starting with 'c'; "nP nR"; nP lines "x y z size"; nR lines "k o1 w1 ... ok wk".
 * The local search is a cleaned copy of the wave-22 tabu search (ls2.c), with incremental bookkeeping.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static unsigned long long rs;
static inline unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }

static int nP, nR, K;
static int *rs_, *ro, *rw;        /* rows: CSR */
static int *cs, *cr, *cw;         /* columns: CSR */
static int *bad;                  /* orbit puts > K points on some line */
static double t0, maxs;

static void die(const char *m) { fprintf(stderr, "lsinv: %s\n", m); exit(2); }

static void read_instance(const char *fn) {
    FILE *f = fopen(fn, "r"); if (!f) die("cannot open instance");
    char buf[4096];
    for (;;) {
        if (!fgets(buf, sizeof buf, f)) die("empty instance");
        if (buf[0] == 'c' || buf[0] == '#' || buf[0] == '\n') continue;
        if (sscanf(buf, "%d %d", &nP, &nR) != 2) die("bad header");
        break;
    }
    for (int o = 0; o < nP; o++) { long x, y, z, s; if (fscanf(f, "%ld %ld %ld %ld", &x, &y, &z, &s) != 4) die("bad orbit line"); }
    rs_ = malloc((nR + 1) * sizeof(int));
    long cap = 1 << 20, nz = 0; ro = malloc(cap * sizeof(int)); rw = malloc(cap * sizeof(int));
    for (int r = 0; r < nR; r++) {
        int k; if (fscanf(f, "%d", &k) != 1) die("bad row");
        rs_[r] = (int)nz;
        for (int j = 0; j < k; j++) {
            if (nz >= cap) { cap *= 2; ro = realloc(ro, cap * sizeof(int)); rw = realloc(rw, cap * sizeof(int)); }
            if (fscanf(f, "%d %d", &ro[nz], &rw[nz]) != 2) die("bad row entry");
            if (ro[nz] < 0 || ro[nz] >= nP) die("orbit id out of range");
            nz++;
        }
    }
    rs_[nR] = (int)nz;
    fclose(f);
    cs = calloc(nP + 1, sizeof(int));
    for (long i = 0; i < nz; i++) cs[ro[i] + 1]++;
    for (int o = 0; o < nP; o++) cs[o + 1] += cs[o];
    int *pos = malloc(nP * sizeof(int)); memcpy(pos, cs, nP * sizeof(int));
    cr = malloc(nz * sizeof(int)); cw = malloc(nz * sizeof(int));
    for (int r = 0; r < nR; r++) for (int i = rs_[r]; i < rs_[r + 1]; i++) { int o = ro[i]; cr[pos[o]] = r; cw[pos[o]] = rw[i]; pos[o]++; }
    free(pos);
    bad = calloc(nP, sizeof(int));
    for (long i = 0; i < nz; i++) if (rw[i] > K) bad[ro[i]] = 1;
}

static void print_sol(const int *x, const char *stat) {
    printf("SOL");
    for (int o = 0; o < nP; o++) if (x[o] > 0) printf(" %d", o);
    printf("\n%s\n", stat);
}

/* ---------------- weighted tabu local search ---------------- */
static int *x, *L, *viol, *vpos; static long long *wt, *tabu; static int nv, cost;
static inline int pen(int l) { return (l < 1 ? 1 : 0) + (l > K ? l - K : 0); }
static inline void vadd(int r) { if (vpos[r] < 0) { vpos[r] = nv; viol[nv++] = r; } }
static inline void vdel(int r) { if (vpos[r] >= 0) { int j = vpos[r], last = viol[--nv]; viol[j] = last; vpos[last] = j; vpos[r] = -1; } }
static long long delta(int o) {
    long long d = 0; int s = x[o] ? -1 : 1;
    for (int i = cs[o]; i < cs[o + 1]; i++) { int r = cr[i], l = L[r]; d += wt[r] * (pen(l + s * cw[i]) - pen(l)); }
    return d;
}
static void flip(int o) {
    int s = x[o] ? -1 : 1; x[o] ^= 1;
    for (int i = cs[o]; i < cs[o + 1]; i++) {
        int r = cr[i], l0 = L[r], l1 = l0 + s * cw[i];
        cost += pen(l1) - pen(l0); L[r] = l1;
        if (pen(l1)) vadd(r); else vdel(r);
    }
}
static int local_search(int init) {
    x = calloc(nP, sizeof(int)); L = calloc(nR, sizeof(int)); viol = malloc(nR * sizeof(int)); vpos = malloc(nR * sizeof(int));
    wt = malloc(nR * sizeof(long long)); tabu = calloc(nP, sizeof(long long));
    for (int r = 0; r < nR; r++) { wt[r] = 1; vpos[r] = -1; }
    nv = 0; cost = 0;
    for (int r = 0; r < nR; r++) { cost += 1; vadd(r); }  /* all loads 0 */
    { const char *e = getenv("FIX"); if (e && *e) { char *b = strdup(e), *t = strtok(b, ","); while (t) { int o = atoi(t); if (!x[o]) flip(o); bad[o] = 1; t = strtok(NULL, ","); } free(b); } }
    { const char *e = getenv("EXCL"); if (e && *e) { char *b = strdup(e), *t = strtok(b, ","); while (t) { bad[atoi(t)] = 1; t = strtok(NULL, ","); } free(b); } }
    for (int o = 0; o < nP; o++) if (!bad[o] && (int)(rnd() % 100) < init) flip(o);
    long long it = 0; int best = cost;
    for (;;) {
        if (cost < best) best = cost;
        if (cost == 0) {
            char st[200]; snprintf(st, sizeof st, "STAT mode=ls iters=%lld time=%.2f", it, now() - t0);
            print_sol(x, st); return 0;
        }
        if ((it & 1023) == 0 && now() - t0 > maxs) {
            printf("NOSOL best=%d\nSTAT mode=ls iters=%lld time=%.2f\n", best, it, now() - t0); return 0;
        }
        int r = viol[rnd() % nv];
        int want = L[r] < 1 ? 0 : 1;  /* under-covered: add an orbit; over-covered: remove one */
        int bo = -1, nb = 0; long long bd = 1LL << 60;
        if (rnd() % 100 < 3) {  /* random walk step */
            int cnt = 0;
            for (int i = rs_[r]; i < rs_[r + 1]; i++) { int o = ro[i]; if (x[o] == want && !bad[o]) cnt++; }
            if (cnt) { int t = rnd() % cnt; for (int i = rs_[r]; i < rs_[r + 1]; i++) { int o = ro[i]; if (x[o] == want && !bad[o] && !t--) { bo = o; break; } } }
            bd = 0;
        } else {
            for (int i = rs_[r]; i < rs_[r + 1]; i++) {
                int o = ro[i]; if (x[o] != want || bad[o] || tabu[o] > it) continue;
                long long d = delta(o);
                if (d < bd) { bd = d; bo = o; nb = 1; } else if (d == bd && rnd() % (++nb) == 0) bo = o;
            }
        }
        if (bo < 0) { it++; continue; }
        if (bd >= 0) {  /* local minimum: bump the weights of the violated rows, rarely decay */
            for (int j = 0; j < nv; j++) wt[viol[j]]++;
            if (rnd() % 1000 == 0) for (int q = 0; q < nR; q++) if (wt[q] > 1) wt[q]--;
        }
        flip(bo); tabu[bo] = it + 5 + rnd() % 10; it++;
    }
}

/* ---------------- complete branching search ----------------
 * state: st[o] = 1 chosen, -1 excluded, 0 open; load[r]; avail[r] = number of open orbits on row r.
 * Branch on an unblocked row with fewest open orbits: choose o1, or exclude o1 and choose o2, ...
 * Open orbits that no longer fit (some load would exceed K) are excluded (loads only grow along a branch). */
static int *st, *load, *avail; static long long nodes, nsol; static int maxsel, timed_out, count_all;
static int fits(int o) { for (int i = cs[o]; i < cs[o + 1]; i++) if (load[cr[i]] + cw[i] > K) return 0; return 1; }
static int setx(int o, int v) {  /* open -> v; returns 0 if some unblocked row lost its last open orbit */
    int ok = 1; st[o] = v;
    for (int i = cs[o]; i < cs[o + 1]; i++) {
        int r = cr[i]; avail[r]--;
        if (v > 0) load[r] += cw[i];
        else if (load[r] == 0 && avail[r] == 0) ok = 0;
    }
    return ok;
}
static void unsetx(int o) {
    int v = st[o]; st[o] = 0;
    for (int i = cs[o]; i < cs[o + 1]; i++) { int r = cr[i]; avail[r]++; if (v > 0) load[r] -= cw[i]; }
}
static int dfs(int depth) {
    nodes++;
    if ((nodes & 4095) == 0 && now() - t0 > maxs) { timed_out = 1; return 0; }
    int br = -1, ba = 1 << 30;
    for (int r = 0; r < nR; r++) if (load[r] == 0 && avail[r] < ba) { ba = avail[r]; br = r; }
    if (br < 0) { nsol++; return !count_all; }  /* every row blocked, all loads <= K by construction */
    if (ba == 0) return 0;
    if (maxsel && depth >= maxsel) return 0;
    int *cand = malloc((rs_[br + 1] - rs_[br]) * sizeof(int)), nc = 0;
    for (int i = rs_[br]; i < rs_[br + 1]; i++) if (st[ro[i]] == 0) cand[nc++] = ro[i];
    int *undo = malloc(nc * sizeof(int)), nu = 0, found = 0;
    for (int j = 0; j < nc && !found && !timed_out; j++) {
        int o = cand[j];
        if (st[o] != 0) continue;
        if (fits(o)) {
            setx(o, 1);
            if (dfs(depth + 1)) { found = 1; break; }
            unsetx(o);
        }
        int ok = setx(o, -1); undo[nu++] = o;
        if (!ok) break;
    }
    if (!found) while (nu) unsetx(undo[--nu]);
    free(cand); free(undo);
    return found;
}
static int complete_search(void) {
    st = calloc(nP, sizeof(int)); load = calloc(nR, sizeof(int)); avail = calloc(nR, sizeof(int));
    for (int r = 0; r < nR; r++) for (int i = rs_[r]; i < rs_[r + 1]; i++) avail[r]++;
    for (int o = 0; o < nP; o++) if (bad[o]) setx(o, -1);
    for (int r = 0; r < nR; r++) if (avail[r] == 0) { printf("TRIVIAL_UNSAT row=%d\nSTAT mode=dfs nodes=0 time=%.2f\n", r, now() - t0); return 0; }
    nodes = 0; timed_out = 0;
    int f = dfs(0);
    char stt[200]; snprintf(stt, sizeof stt, "STAT mode=dfs maxsel=%d nodes=%lld time=%.2f", maxsel, nodes, now() - t0);
    if (count_all) { printf("%s nsol=%lld maxsel=%d\n%s\n", timed_out ? "COUNT_TIMEOUT" : "COUNT", nsol, maxsel, stt); return 0; }
    if (f) { print_sol(st, stt); return 0; }
    if (timed_out) printf("DFS_TIMEOUT maxsel=%d\n%s\n", maxsel, stt);
    else printf("EXHAUSTED maxsel=%d\n%s\n", maxsel, stt);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: lsinv instance K seed maxsec [ls [init%%] | dfs maxsel]\n"); return 2; }
    t0 = now();
    K = atoi(argv[2]); rs = 88172645463325252ULL ^ ((unsigned long long)atoll(argv[3]) * 2654435761ULL); maxs = atof(argv[4]);
    for (int i = 0; i < 10; i++) rnd();
    const char *mode = argc > 5 ? argv[5] : "ls";
    read_instance(argv[1]);
    if (!strcmp(mode, "count")) { count_all = 1; mode = "dfs"; }
    if (!strcmp(mode, "dfs")) { maxsel = argc > 6 ? atoi(argv[6]) : 0; return complete_search(); }
    /* local search: report the trivial case first */
    for (int r = 0; r < nR; r++) {
        int ok = 0; for (int i = rs_[r]; i < rs_[r + 1]; i++) if (!bad[ro[i]]) ok = 1;
        if (!ok) { printf("TRIVIAL_UNSAT row=%d\nSTAT mode=ls iters=0 time=%.2f\n", r, now() - t0); return 0; }
    }
    return local_search(argc > 6 ? atoi(argv[6]) : 25);
}
