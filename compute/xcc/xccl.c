/* xccl: exact-cover search over the affine column picture of an item, emitting an LRAT refutation of the
   item's DIRECT CNF (compute/xcc/NOTE.md).  Cleaned copy of the exploration program xccl.c (same branching,
   same proof steps); xccl is NOT part of the trust base: lrat-check verifies its output against the CNF file.

   Affine picture (ENCODING.md §5 normal form): P0 = (0,0,1), L0 = {x = 0} tangent at P0.  The affine point (1,mu,z)
   is variable X(mu,z) = mu*p + z + 1 (mu, z in F_p, p*p variables).  Column mu = the line y = mu x through P0 minus P0.
   Item description: p, column sizes c[mu] in 0..3, fixed points (in S), forbidden points (not in S).

   CANONICAL DIRECT CNF (the clause order is part of the definition; dcnf.py builds the same file independently):
     line 1   c xccl-item p=<p> c=<c0,...,c_{p-1}> fix=<mu:z,...> forb=<mu:z,...>    ('-' for an empty list)
     line 2   p cnf <p*p> <number of clauses>
     1. one positive unit per fixed point, in the listed order
     2. one negative unit per forbidden point, in the listed order
     3. for a = 0..p-1, b = 0..p-1 (the line z = a mu + b, points X(mu, a mu + b), mu = 0..p-1):
          ALO  X(0,b) X(1,a+b) ... X(p-1, a(p-1)+b)                        (mu ascending)
          AMO  for every 5-subset m1<..<m5 of {0..p-1} in colex order: -X(m1,.) ... -X(m5,.)
     4. for mu = 0..p-1 (column mu):
          AM   if c+1 <= p: for every (c+1)-subset z1<..<z_{c+1} of {0..p-1}, colex order: -X(mu,z1) ... -X(mu,z_{c+1})
          AL   if c >= 1:  for every (p+1-c)-subset, colex order: X(mu,z1) ... X(mu,z_{p+1-c})
     clause text: literals separated by one space, then " 0" (a unit: "<lit> 0").
   colex order of r-subsets: s precedes s' iff at the largest index i with s_i != s'_i, s_i < s'_i.

   usage:  xccl ITEM.cnf          read ITEM.cnf, rebuild the canonical CNF from its header comment and compare it
                                  clause by clause with the file (exit 5 on any difference), then search; LRAT proof
                                  on stdout (pipe it into: lrat-check ITEM.cnf).
           xccl -n ITEM.cnf       the same check, no search
           xccl -w OUT.cnf [-n] < item.in   read an item in the xcc input format (p k / c[0..p-1] / nf pairs / ne pairs
                                  [/ v4, ignored]), write its canonical CNF to OUT.cnf, then search (unless -n)
           xccl --version
   proof: one lemma per search node = negation of its decision path, with RUP hints; the root lemma is the empty
   clause; a node's children are deleted after the node.  If the search reaches a model of the direct CNF, xccl
   prints "c SOL mu,z ..." on stdout and "RELAXED-SAT SOL mu,z ..." on stderr and stops (the proof is then incomplete).
   exit codes: 0 refuted (empty clause emitted), 4 RELAXED-SAT, 1 usage/input error, 2 internal error,
               3 contradictory units (no proof), 5 CNF differs from the canonical CNF, 6 clause id overflow. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define XCCL_VERSION "xccl 1.0 (compute/xcc, canonical direct CNF v1)"
#define MP 17
#define MAXID 2000000000LL /* lrat-check stores clause ids in int */
int p, c[MP];
int nf, fx[MP * MP][2], ne, ex[MP * MP][2];
long long nodes = 0, nextid;
typedef struct {
  signed char st[MP][MP], cnt[MP][MP], blk[MP][MP], placed[MP], alive[MP][MP], colc[MP], linc[MP][MP], zl[MP];
  int src[MP][MP]; /* unit clause id for fixed/forbidden points, 0 for decisions */
} State;
State S;
long long lineAL[MP][MP], lineAM[MP][MP], colAM[MP], colAL[MP];
long long binom[MP + 2][MP + 2];
static void die(int code, const char *msg) { fprintf(stderr, "xccl: %s\n", msg); exit(code); }
static inline int lb(int a, int mu, int z) { int v = (z - a * mu) % p; return v < 0 ? v + p : v; }
static inline int X(int mu, int z) { return mu * p + z + 1; }
static inline void setalive(int mu, int z, int v) {
  if (S.alive[mu][z] == v) return;
  int d = v ? 1 : -1; S.alive[mu][z] = v; S.colc[mu] += d;
  for (int a = 0; a < p; a++) S.linc[a][lb(a, mu, z)] += d;
}
static void setex(int mu, int z, int src) { S.st[mu][z] = 2; S.src[mu][z] = src; setalive(mu, z, 0); }
static void setin(int mu, int z, int src) {
  S.st[mu][z] = 1; S.src[mu][z] = src; setalive(mu, z, 0); S.placed[mu]++;
  if (S.placed[mu] == c[mu]) for (int w = 0; w < p; w++) setalive(mu, w, 0);
  for (int a = 0; a < p; a++) {
    int b = lb(a, mu, z);
    if (S.cnt[a][b] == 0) S.zl[a]--;
    if (++S.cnt[a][b] == 4) for (int m2 = 0; m2 < p; m2++) { int z2 = (a * m2 + b) % p; S.blk[m2][z2]++; setalive(m2, z2, 0); }
  }
}
/* colex rank of a sorted subset */
static long long rank(int *s, int n) { long long r = 0; for (int i = 0; i < n; i++) r += binom[s[i]][i + 1]; return r; }

/* ---------------- buffered proof output ---------------- */
static char obuf[1 << 20]; static int opos = 0;
static void oflush(void) { if (opos && fwrite(obuf, 1, opos, stdout) != (size_t)opos) die(2, "write error on proof stream"); opos = 0; }
static inline void oc(char ch) { if (opos >= (int)sizeof obuf - 32) oflush(); obuf[opos++] = ch; }
static inline void onum(long long v) {
  char t[24]; int n = 0;
  if (opos >= (int)sizeof obuf - 32) oflush();
  if (v < 0) { obuf[opos++] = '-'; v = -v; }
  do { t[n++] = '0' + v % 10; v /= 10; } while (v);
  while (n) obuf[opos++] = t[--n];
}
static void ostr(const char *s) { while (*s) oc(*s++); }

/* ---------------- proof bookkeeping ---------------- */
int path[4096], np = 0;
int stamp[MP * MP + 2], curstamp = 1, val[MP * MP + 2];
#define MAXH 8192
long long hints[MAXH]; int nh;
static inline void hint(long long id) { if (nh >= MAXH) die(2, "too many hints"); hints[nh++] = id; }
static void ensure_true(int mu, int z) {
  int v = X(mu, z);
  if (S.st[mu][z] != 1) die(2, "ensure_true on a point not in S");
  if (S.src[mu][z] == 0 || stamp[v] == curstamp) return;
  hint(S.src[mu][z]); stamp[v] = curstamp; val[v] = 1;
}
static void ensure_false(int mu, int z) {
  int v = X(mu, z);
  if (stamp[v] == curstamp) { if (val[v] != -1) die(2, "conflicting stamp"); return; }
  if (S.st[mu][z] == 2) { if (S.src[mu][z]) hint(S.src[mu][z]); stamp[v] = curstamp; val[v] = -1; return; }
  if (S.st[mu][z] == 1 || S.alive[mu][z]) die(2, "ensure_false on an in/alive point");
  if (S.blk[mu][z]) { /* a full line through it: AMO clause of that line on its 4 points and this one */
    for (int a = 0; a < p; a++) { int b = lb(a, mu, z); if (S.cnt[a][b] == 4) {
      int s[5], n = 0;
      for (int m2 = 0; m2 < p; m2++) { int z2 = (a * m2 + b) % p; if (S.st[m2][z2] == 1) ensure_true(m2, z2); }
      for (int m2 = 0; m2 < p; m2++) { int z2 = (a * m2 + b) % p; if (S.st[m2][z2] == 1 || m2 == mu) s[n++] = m2; }
      if (n != 5) die(2, "bad full line");
      hint(lineAM[a][b] + rank(s, 5)); stamp[v] = curstamp; val[v] = -1; return; } }
    die(2, "blocked point without a full line");
  }
  if (S.placed[mu] >= c[mu]) { /* full column: AM clause of the column */
    int s[MP], n = 0;
    for (int w = 0; w < p; w++) if (S.st[mu][w] == 1) ensure_true(mu, w);
    for (int w = 0; w < p; w++) if (S.st[mu][w] == 1 || w == z) s[n++] = w;
    if (n != c[mu] + 1) die(2, "bad full column");
    hint(colAM[mu] + rank(s, n)); stamp[v] = curstamp; val[v] = -1; return;
  }
  die(2, "no reason for a dead point");
}
static void begin_lemma(void) {
  curstamp++; nh = 0;
  for (int i = 0; i < np; i++) { int l = path[i], v = abs(l); stamp[v] = curstamp; val[v] = l > 0 ? 1 : -1; }
}
static long long emit_lemma(long long *kids, int nk) {
  long long id = nextid++;
  if (id > MAXID) { oflush(); die(6, "clause id overflow (lrat-check uses int ids)"); }
  onum(id);
  for (int i = 0; i < np; i++) { oc(' '); onum(-path[i]); }
  ostr(" 0");
  for (int i = 0; i < nh; i++) { oc(' '); onum(hints[i]); }
  ostr(" 0\n");
  if (nk) { onum(id); ostr(" d"); for (int i = 0; i < nk; i++) { oc(' '); onum(kids[i]); } ostr(" 0\n"); }
  return id;
}
/* column conflict: p+1-c non-S points of column mu are false; hint the AL clause on them */
static void col_finish(int mu, int pre[][2], int npre) {
  int s[MP], n = 0, need = p + 1 - c[mu];
  int used[MP] = {0};
  for (int i = 0; i < npre && n < need; i++) { used[pre[i][1]] = 1; s[n++] = pre[i][1]; }
  for (int w = 0; w < p && n < need; w++) if (!used[w] && S.st[mu][w] != 1 && !S.alive[mu][w]) { ensure_false(mu, w); s[n++] = w; }
  if (n != need) die(2, "column finish: not enough false points");
  for (int i = 1; i < n; i++) for (int j = i; j > 0 && s[j] < s[j - 1]; j--) { int t = s[j]; s[j] = s[j - 1]; s[j - 1] = t; }
  hint(colAL[mu] + rank(s, n));
}
static void line_finish(int a, int b) {
  for (int mu = 0; mu < p; mu++) { int z = (a * mu + b) % p; if (stamp[X(mu, z)] != curstamp || val[X(mu, z)] != -1) ensure_false(mu, z); }
  hint(lineAL[a][b]);
}
/* returns the lemma id (> 0) or -1 if a model of the direct CNF was found */
static long long search(void) {
  nodes++;
  int typ = -1, x1 = 0, x2 = 0, best = 1 << 30, any = 0, cf = 0, cfa = 0, cfb = 0;
  for (int mu = 0; mu < p && !cf; mu++) { int need = c[mu] - S.placed[mu]; if (need > 0) {
    any = 1; if (S.colc[mu] < need) { cf = 1; cfa = mu; break; }
    int w = S.colc[mu] - need + 1; if (w < best) { best = w; typ = 0; x1 = mu; } } }
  if (!cf) for (int a = 0; a < p && !cf; a++) if (S.zl[a]) for (int b = 0; b < p; b++) if (S.cnt[a][b] == 0) {
    any = 1; int n = S.linc[a][b]; if (n == 0) { cf = 2; cfa = a; cfb = b; break; }
    if (n < best) { best = n; typ = 1; x1 = a; x2 = b; } }
  if (cf) {
    begin_lemma();
    if (cf == 1) col_finish(cfa, NULL, 0); else line_finish(cfa, cfb);
    return emit_lemma(NULL, 0);
  }
  if (!any) { /* every column full, every line met: a model of the direct CNF */
    ostr("c SOL"); fprintf(stderr, "RELAXED-SAT SOL");
    for (int mu = 0; mu < p; mu++) for (int z = 0; z < p; z++) if (S.st[mu][z] == 1) {
      oc(' '); onum(mu); oc(','); onum(z); fprintf(stderr, " %d,%d", mu, z); }
    oc('\n'); fprintf(stderr, "\n");
    return -1;
  }
  int lst[MP][2], nl = 0;
  if (typ == 0) { for (int z = 0; z < p; z++) if (S.alive[x1][z]) { lst[nl][0] = x1; lst[nl][1] = z; nl++; } }
  else for (int mu = 0; mu < p; mu++) { int z = (x1 * mu + x2) % p; if (S.alive[mu][z]) { lst[nl][0] = mu; lst[nl][1] = z; nl++; } }
  int need = typ == 0 ? c[x1] - S.placed[x1] : 1, lim = nl - need + 1;
  State save = S; int np0 = np;
  long long kids[MP];
  if (np + 2 >= (int)(sizeof path / sizeof path[0])) die(2, "path too deep");
  for (int i = 0; i < lim; i++) {
    State mid = S;
    path[np++] = X(lst[i][0], lst[i][1]);
    setin(lst[i][0], lst[i][1], 0);
    long long id = search();
    if (id < 0) return -1;
    kids[i] = id;
    S = mid; np--;
    setex(lst[i][0], lst[i][1], 0); path[np++] = -X(lst[i][0], lst[i][1]);
  }
  S = save; np = np0;
  begin_lemma();
  for (int i = 0; i < lim; i++) { hint(kids[i]); int v = X(lst[i][0], lst[i][1]); stamp[v] = curstamp; val[v] = -1; }
  if (typ == 0) col_finish(x1, lst, lim); else line_finish(x1, x2);
  return emit_lemma(kids, lim);
}

/* ---------------- canonical CNF: generation and comparison ---------------- */
static FILE *cf_out = NULL, *cf_in = NULL;
static long long ccount = 0;
static int is_prime(int n) { if (n < 2) return 0; for (int d = 2; d * d <= n; d++) if (n % d == 0) return 0; return 1; }
static void header(char *buf, size_t n) {
  size_t o = 0;
  o += snprintf(buf + o, n - o, "c xccl-item p=%d c=", p);
  for (int mu = 0; mu < p; mu++) o += snprintf(buf + o, n - o, mu ? ",%d" : "%d", c[mu]);
  o += snprintf(buf + o, n - o, " fix=");
  if (!nf) o += snprintf(buf + o, n - o, "-");
  for (int i = 0; i < nf; i++) o += snprintf(buf + o, n - o, i ? ",%d:%d" : "%d:%d", fx[i][0], fx[i][1]);
  o += snprintf(buf + o, n - o, " forb=");
  if (!ne) o += snprintf(buf + o, n - o, "-");
  for (int i = 0; i < ne; i++) o += snprintf(buf + o, n - o, i ? ",%d:%d" : "%d:%d", ex[i][0], ex[i][1]);
}
/* deliver one canonical clause: write it, or compare it with the next clause of the input file */
static void clause(int *lits, int n) {
  ccount++;
  if (cf_out) { for (int i = 0; i < n; i++) fprintf(cf_out, "%d ", lits[i]); fprintf(cf_out, "0\n"); return; }
  if (cf_in) {
    for (int i = 0; i <= n; i++) {
      int v;
      if (fscanf(cf_in, "%d", &v) != 1) { fprintf(stderr, "xccl: CNF ends early at clause %lld\n", ccount); exit(5); }
      if (v != (i < n ? lits[i] : 0)) { fprintf(stderr, "xccl: CNF differs from the canonical CNF at clause %lld\n", ccount); exit(5); }
    }
  }
}
static void gen_clauses(void) {
  int s[MP], l[MP];
#define UNRANK(n, r, R) { long long rr = (R); for (int i = (r) - 1, top = (n) - 1; i >= 0; i--) { while (binom[top][i + 1] > rr) top--; s[i] = top; rr -= binom[top][i + 1]; top--; } }
  for (int i = 0; i < nf; i++) { l[0] = X(fx[i][0], fx[i][1]); clause(l, 1); }
  for (int i = 0; i < ne; i++) { l[0] = -X(ex[i][0], ex[i][1]); clause(l, 1); }
  for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) {
    for (int mu = 0; mu < p; mu++) l[mu] = X(mu, (a * mu + b) % p);
    clause(l, p);
    for (long long r = 0; r < binom[p][5]; r++) { UNRANK(p, 5, r); for (int i = 0; i < 5; i++) l[i] = -X(s[i], (a * s[i] + b) % p); clause(l, 5); }
  }
  for (int mu = 0; mu < p; mu++) {
    if (c[mu] + 1 <= p) for (long long r = 0; r < binom[p][c[mu] + 1]; r++) { UNRANK(p, c[mu] + 1, r); for (int i = 0; i <= c[mu]; i++) l[i] = -X(mu, s[i]); clause(l, c[mu] + 1); }
    if (c[mu] >= 1) for (long long r = 0; r < binom[p][p + 1 - c[mu]]; r++) { UNRANK(p, p + 1 - c[mu], r); for (int i = 0; i < p + 1 - c[mu]; i++) l[i] = X(mu, s[i]); clause(l, p + 1 - c[mu]); }
  }
}
static void validate_item(void) {
  if (p < 2 || p > MP || !is_prime(p)) die(1, "p must be a prime <= 17");
  for (int mu = 0; mu < p; mu++) if (c[mu] < 0 || c[mu] > 3) die(1, "column sizes must be in 0..3");
  static int seen[MP][MP];
  memset(seen, 0, sizeof seen);
  for (int i = 0; i < nf; i++) { int mu = fx[i][0], z = fx[i][1]; if (mu < 0 || mu >= p || z < 0 || z >= p || seen[mu][z]) die(1, "bad or repeated fixed point"); seen[mu][z] = 1; }
  for (int i = 0; i < ne; i++) { int mu = ex[i][0], z = ex[i][1]; if (mu < 0 || mu >= p || z < 0 || z >= p || seen[mu][z]) die(1, "bad or repeated forbidden point"); seen[mu][z] = 1; }
}
/* parse "c xccl-item p=.. c=.. fix=.. forb=.." */
static int parse_pairs(const char *s, int out[][2], int max) {
  int n = 0;
  if (!strcmp(s, "-")) return 0;
  while (*s) {
    int a, b, used;
    if (n >= max || sscanf(s, "%d:%d%n", &a, &b, &used) != 2) die(1, "bad point list in header");
    out[n][0] = a; out[n][1] = b; n++; s += used;
    if (*s == ',') s++; else if (*s) die(1, "bad point list in header");
  }
  return n;
}
static void read_header(FILE *f) {
  char line[8192], cs[1024], fs[4096], es[4096];
  if (!fgets(line, sizeof line, f)) die(1, "empty CNF");
  if (sscanf(line, "c xccl-item p=%d c=%1023s fix=%4095s forb=%4095s", &p, cs, fs, es) != 4) die(1, "first line is not a 'c xccl-item' header");
  if (p < 2 || p > MP) die(1, "p out of range");
  const char *q = cs;
  for (int mu = 0; mu < p; mu++) { int v, used; if (sscanf(q, "%d%n", &v, &used) != 1) die(1, "bad c= list"); c[mu] = v; q += used; if (mu < p - 1) { if (*q != ',') die(1, "bad c= list"); q++; } }
  if (*q) die(1, "bad c= list");
  nf = parse_pairs(fs, fx, MP * MP); ne = parse_pairs(es, ex, MP * MP);
  validate_item();
  char want[8192]; header(want, sizeof want);
  line[strcspn(line, "\r\n")] = 0;
  if (strcmp(line, want)) die(5, "header comment is not in canonical form");
}
static void assign_ids(void) {
  long long id = 1;
  id += nf; id += ne;
  for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) { lineAL[a][b] = id++; lineAM[a][b] = id; id += binom[p][5]; }
  for (int mu = 0; mu < p; mu++) {
    colAM[mu] = id; if (c[mu] + 1 <= p) id += binom[p][c[mu] + 1];
    colAL[mu] = id; if (c[mu] >= 1) id += binom[p][p + 1 - c[mu]];
  }
  nextid = id;
}
int main(int argc, char **argv) {
  const char *wout = NULL, *cnfin = NULL; int nosearch = 0;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--version")) {
      printf("%s; compiler %s\n", XCCL_VERSION,
#ifdef __VERSION__
             __VERSION__
#else
             "?"
#endif
      );
      return 0;
    } else if (!strcmp(argv[i], "-n")) nosearch = 1;
    else if (!strcmp(argv[i], "-w") && i + 1 < argc) wout = argv[++i];
    else if (argv[i][0] != '-' && !cnfin) cnfin = argv[i];
    else die(1, "usage: xccl [-n] ITEM.cnf | xccl -w OUT.cnf [-n] < item.in | xccl --version");
  }
  if (!!wout == !!cnfin) die(1, "usage: xccl [-n] ITEM.cnf | xccl -w OUT.cnf [-n] < item.in | xccl --version");
  for (int n = 0; n <= MP + 1; n++) { binom[n][0] = 1; for (int r = 1; r <= MP + 1; r++) binom[n][r] = n ? binom[n - 1][r - 1] + binom[n - 1][r] : 0; }
  clock_t t0 = clock();
  if (wout) { /* xcc input format on stdin */
    int k;
    if (scanf("%d %d", &p, &k) != 2) die(1, "bad input (p k)");
    if (p < 2 || p > MP) die(1, "p out of range");
    for (int mu = 0; mu < p; mu++) if (scanf("%d", &c[mu]) != 1) die(1, "bad input (c)");
    if (scanf("%d", &nf) != 1 || nf < 0 || nf > MP * MP) die(1, "bad input (nf)");
    for (int i = 0; i < nf; i++) if (scanf("%d %d", &fx[i][0], &fx[i][1]) != 2) die(1, "bad input (fixed)");
    if (scanf("%d", &ne) != 1 || ne < 0 || ne > MP * MP) die(1, "bad input (ne)");
    for (int i = 0; i < ne; i++) if (scanf("%d %d", &ex[i][0], &ex[i][1]) != 2) die(1, "bad input (forbidden)");
    validate_item();
    assign_ids();
    cf_out = fopen(wout, "w"); if (!cf_out) die(1, "cannot write the CNF");
    char h[8192]; header(h, sizeof h);
    fprintf(cf_out, "%s\np cnf %d %lld\n", h, p * p, nextid - 1);
    gen_clauses();
    if (fclose(cf_out)) die(2, "write error on the CNF");
    cf_out = NULL;
  } else {
    cf_in = fopen(cnfin, "r"); if (!cf_in) die(1, "cannot open the CNF");
    read_header(cf_in);
    assign_ids();
    int nv; long long nc;
    if (fscanf(cf_in, " p cnf %d %lld", &nv, &nc) != 2) die(5, "missing 'p cnf' line");
    if (nv != p * p || nc != nextid - 1) die(5, "'p cnf' line differs from the canonical CNF");
    gen_clauses();
    int extra; if (fscanf(cf_in, "%d", &extra) == 1) die(5, "CNF has extra clauses");
    if (!feof(cf_in)) { int ch; while ((ch = fgetc(cf_in)) != EOF) if (ch != ' ' && ch != '\n' && ch != '\t' && ch != '\r') die(5, "trailing garbage in CNF"); }
    fclose(cf_in); cf_in = NULL;
    fprintf(stderr, "xccl: CNF matches the canonical CNF (%lld clauses)\n", ccount);
  }
  if (nosearch) return 0;
  /* initial state: fixed points in, forbidden points out */
  memset(&S, 0, sizeof S);
  for (int a = 0; a < p; a++) S.zl[a] = p;
  for (int mu = 0; mu < p; mu++) for (int z = 0; z < p; z++) setalive(mu, z, c[mu] > 0);
  for (int i = 0; i < nf; i++) {
    int mu = fx[i][0], z = fx[i][1];
    if (S.st[mu][z] || S.placed[mu] >= c[mu]) die(3, "fixed point in a full column");
    for (int a = 0; a < p; a++) if (S.cnt[a][lb(a, mu, z)] >= 4) die(3, "fixed points: a line with more than 4");
    setin(mu, z, 1 + i);
  }
  for (int i = 0; i < ne; i++) {
    int mu = ex[i][0], z = ex[i][1];
    if (S.st[mu][z] == 1) die(3, "a point both fixed and forbidden");
    if (!S.st[mu][z]) setex(mu, z, 1 + nf + i);
  }
  long long r = search();
  oflush(); fflush(stdout);
  double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
  fprintf(stderr, "xccl: nodes %lld %s cpu %.1f s\n", nodes, r < 0 ? "RELAXED-SAT (proof incomplete)" : "refuted (empty clause emitted)", secs);
  return r < 0 ? 4 : 0;
}
