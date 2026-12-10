/* xccl: exact-cover search over the affine column picture of an item, emitting an LRAT refutation of the
   item's DIRECT CNF (compute/xcc/NOTE.md).  Cleaned copy of the exploration program xccl.c.
   v1.1: branching heuristics in search(): MRV tie-break by kill + cover, children ordered by weighted cover.
   v1.2: shortened lemmas (only the path literals the derivation uses; backjump when a child's lemma does not contain
   its branch literal), root-reduced clauses (aux lemmas), line/point tables.
   v1.3: folded forced chains: one lemma per search FRAME instead of per node (a forced node and the last child of
   every node continue in the frame; see 'proof bookkeeping'), forced nodes take the first forced constraint; light
   state replay; unmet-line bitmasks.  Same search space, same CNF check, same guards; about 3x fewer lemmas.
   xccl is NOT part of the trust base: lrat-check verifies its output against the CNF file.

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
   proof: one lemma per search frame (a run of nodes in which forced points and every node's last child are followed
   without recursion) = negation of the path literals its RUP derivation uses (a subset of the path at the frame's
   top), with RUP hints; the root lemma is the empty clause; the child lemmas a frame's lemma rests on are deleted after
   it.  If a child's lemma does not contain the child's branch literal it already refutes the frame: the remaining
   siblings are skipped (backjump) and the frame's lemma is derived from that child and the facts it needs.
   Before the search: one unit lemma per point dead at the root that is not a CNF unit (root units); during the
   search, a CNF clause used as a hint that contains literals false at the root (fixed points / root-dead points) is
   replaced by an aux lemma = the clause without them (hints: their units, then the clause), written at first use.
   Root units and aux lemmas are deleted after the root lemma.  'nodes N' on stderr counts ALL lemmas (search lemmas +
   aux lemmas + root units; reported separately as search-lemmas=, with search-nodes= and forced= for the search); every lemma but the root is
   deleted exactly once, so run_item.sh's count guard (added - CNF = N, deleted = N - 1) holds literally.  If the search reaches a model of the direct CNF, xccl
   prints "c SOL mu,z ..." on stdout and "RELAXED-SAT SOL mu,z ..." on stderr and stops (the proof is then incomplete).
   exit codes: 0 refuted (empty clause emitted), 4 RELAXED-SAT, 1 usage/input error, 2 internal error,
               3 contradictory units (no proof), 5 CNF differs from the canonical CNF, 6 clause id overflow. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define XCCL_VERSION "xccl 1.3 (compute/xcc, canonical direct CNF v1)"
#define MP 19
#ifndef FORCEDFAST
#define FORCEDFAST 1
#endif
#define MAXID 2000000000LL /* lrat-check stores clause ids in int */
int p, c[MP];
int nf, fx[MP * MP][2], ne, ex[MP * MP][2];
long long nodes = 0, nextid;
typedef struct {
  signed char st[MP][MP], cnt[MP][MP], blk[MP][MP], placed[MP], alive[MP][MP], colc[MP], linc[MP][MP];
  unsigned int um[MP]; /* um[a] bit b: line (a,b) not yet met (cnt 0) */
} State;
State S;
long long lineAL[MP][MP], lineAM[MP][MP], colAM[MP], colAL[MP];
long long binom[MP + 2][MP + 2];
static void die(int code, const char *msg) { fprintf(stderr, "xccl: %s\n", msg); exit(code); }
int SRC[MP][MP]; /* unit clause id for fixed/forbidden points (set at the root only), 0 otherwise */
unsigned char LBt[MP][MP][MP], LZt[MP][MP][MP]; /* LBt[mu][z][a] = b of the line of slope a through (mu, z); LZt[a][b][mu] = z */
static inline int lb(int a, int mu, int z) { return LBt[mu][z][a]; }
static void init_tables(void) {
  for (int a = 0; a < p; a++) for (int mu = 0; mu < p; mu++) for (int z = 0; z < p; z++) {
    int v = (z - a * mu) % p; LBt[mu][z][a] = v < 0 ? v + p : v; LZt[a][z][mu] = (a * mu + z) % p; }
}
static inline int X(int mu, int z) { return mu * p + z + 1; }
static inline void setalive(int mu, int z, int v) {
  if (S.alive[mu][z] == v) return;
  int d = v ? 1 : -1; S.alive[mu][z] = v; S.colc[mu] += d;
  for (int a = 0; a < p; a++) S.linc[a][lb(a, mu, z)] += d;
}
static void setex(int mu, int z, int src) { S.st[mu][z] = 2; if (src) SRC[mu][z] = src; setalive(mu, z, 0); }
static void setin(int mu, int z, int src) {
  S.st[mu][z] = 1; if (src) SRC[mu][z] = src; setalive(mu, z, 0); S.placed[mu]++;
  if (S.placed[mu] == c[mu]) for (int w = 0; w < p; w++) setalive(mu, w, 0);
  for (int a = 0; a < p; a++) {
    int b = lb(a, mu, z);
    if (S.cnt[a][b] == 0) S.um[a] &= ~(1u << b);
    if (++S.cnt[a][b] == 4) for (int m2 = 0; m2 < p; m2++) { int z2 = LZt[a][b][m2]; S.blk[m2][z2]++; setalive(m2, z2, 0); }
  }
}
/* alive <=> not decided, no full line through it, column not full (the invariant setalive maintains); the proof replay
   uses only st / placed / cnt / blk (setin_r, setex_r) and this predicate */
static inline int isalive(int mu, int z) { return S.st[mu][z] == 0 && S.blk[mu][z] == 0 && S.placed[mu] < c[mu]; }
static void setex_r(int mu, int z) { S.st[mu][z] = 2; }
static void setin_r(int mu, int z) {
  S.st[mu][z] = 1; S.placed[mu]++;
  for (int a = 0; a < p; a++) { int b = lb(a, mu, z); if (++S.cnt[a][b] == 4) for (int m2 = 0; m2 < p; m2++) S.blk[m2][LZt[a][b][m2]]++; }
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
  static const char d2[] = "00010203040506070809101112131415161718192021222324252627282930313233343536373839404142434445464748495051525354555657585960616263646566676869707172737475767778798081828384858687888990919293949596979899";
  while (v >= 100) { int r = v % 100; v /= 100; t[n++] = d2[2 * r + 1]; t[n++] = d2[2 * r]; }
  if (v >= 10) { t[n++] = d2[2 * v + 1]; t[n++] = d2[2 * v]; } else t[n++] = '0' + v;
  while (n) obuf[opos++] = t[--n];
}
static void ostr(const char *s) { while (*s) oc(*s++); }

/* ---------------- proof bookkeeping ----------------
   v1.3 (folded forced chains): a search node with a single child (a line not yet met with one alive point, or a column
   whose alive points are exactly the points it still needs) emits no lemma of its own: the forced point is put into S
   and the search continues in the same frame.  Only the top of such a chain emits a lemma; its derivation re-derives the
   forced points of the chain by unit propagation (one ALO / AL hint each) and then does the derivation of the chain's
   last node (children's lemmas + the finishing clause, or the conflict).  The derivation is built from FACTS (one hint
   each: a dead point's reason, a forced point's ALO/AL clause, a child lemma, the final clause), each recording the
   path literals and the earlier facts it uses; only the facts the final one needs (transitively) are written, so the
   lemma is the negation of the path literals those facts use. */
int path[4096], np = 0;
int stamp[MP * MP + 2], curstamp = 1, val[MP * MP + 2], origin[MP * MP + 2];
int pmark[MP * MP + 2], used[MP * MP + 2];
typedef struct { unsigned long long w[(MP * MP + 2 + 63) / 64]; } VS;
static inline int vs_has(const VS *m, int v) { return (m->w[v >> 6] >> (v & 63)) & 1; }
VS lastmask;
#define MAXH 8192
long long hints[MAXH]; int nh;
/* facts (only while factmode: during the search) */
int factmode = 0, curf = -1, nfact = 0, capf = 0, ndep = 0, capd = 0;
long long *fhint; int *fdep0, *fdep1, *depbuf; VS *fpath; char *fneed;
static void fgrow(void) {
  capf = capf ? 2 * capf : 4096;
  fhint = realloc(fhint, capf * sizeof *fhint); fdep0 = realloc(fdep0, capf * sizeof *fdep0); fdep1 = realloc(fdep1, capf * sizeof *fdep1);
  fpath = realloc(fpath, capf * sizeof *fpath); fneed = realloc(fneed, capf);
  if (!fhint || !fdep0 || !fdep1 || !fpath || !fneed) die(2, "out of memory (facts)");
}
static int fopen_(void) {
  if (nfact >= capf) fgrow();
  int f = nfact++; fhint[f] = 0; fdep0[f] = fdep1[f] = ndep; memset(&fpath[f], 0, sizeof fpath[f]); fneed[f] = 0;
  curf = f; return f;
}
static void fclose_(int f) { if (curf != f || !fhint[f]) die(2, "fact without its hint"); fdep1[f] = ndep; curf = -1; }
static inline void touch(int v) {
  if (!factmode) { if (pmark[v] == curstamp) used[v] = curstamp; return; }
  if (curf < 0 || stamp[v] != curstamp) return;
  if (pmark[v] == curstamp) fpath[curf].w[v >> 6] |= 1ULL << (v & 63);
  else if (origin[v] >= 0) { if (ndep >= capd) { capd = capd ? 2 * capd : 65536; depbuf = realloc(depbuf, capd * sizeof *depbuf); if (!depbuf) die(2, "out of memory (deps)"); } depbuf[ndep++] = origin[v]; }
}
static void touch_vs(const VS *m, int skip) {
  for (int k = 0; k < (int)(sizeof m->w / sizeof m->w[0]); k++) { unsigned long long x = m->w[k];
    while (x) { int v = k * 64 + __builtin_ctzll(x); x &= x - 1; if (v != skip) touch(v); } }
}
static inline void hint(long long id) {
  if (factmode) { if (curf < 0 || fhint[curf]) die(2, "hint outside a fact or second hint"); fhint[curf] = id; return; }
  if (nh >= MAXH) die(2, "too many hints");
  hints[nh++] = id;
}
static inline void setstamp(int v, int value, int org) { stamp[v] = curstamp; val[v] = value; origin[v] = org; }
/* ROOT-REDUCED CLAUSES.  rootf[v] = 1 for a fixed point, -1 for a point dead at the root (forbidden, tangent column,
   column or line filled by fixed points), with runit[v] the id of a unit clause asserting it (a CNF unit, or a root unit
   lemma written before the search).  Once aux_on, a CNF clause used as a hint that has literals false at the root is
   replaced by the aux lemma 'clause minus those literals' (hints: their units, then the clause), written on first use;
   root facts then need no hints.  Aux lemmas and root unit lemmas are deleted after the root (empty clause). */
signed char rootf[MP * MP + 2]; long long runit[MP * MP + 2];
int aux_on = 0; long long *auxid, naux = 0, nrunit = 0, *dlist, ndl = 0;
static long long newid(void) {
  long long id = nextid++;
  if (id > MAXID) { oflush(); die(6, "clause id overflow (lrat-check uses int ids)"); }
  return id;
}
static void hint_cnf(long long id, const int *lits, int n) {
  if (aux_on) {
    if (auxid[id] < 0) { hint(id); return; } /* known: no literal false at the root */
    int red = 0;
    if (!auxid[id]) for (int i = 0; i < n; i++) if (rootf[abs(lits[i])] == (lits[i] > 0 ? -1 : 1)) red = 1;
    if (!auxid[id] && !red) { auxid[id] = -1; hint(id); return; }
    {
      if (!auxid[id]) {
        long long a = newid(); onum(a);
        for (int i = 0; i < n; i++) if (rootf[abs(lits[i])] != (lits[i] > 0 ? -1 : 1)) { oc(' '); onum(lits[i]); }
        ostr(" 0");
        for (int i = 0; i < n; i++) if (rootf[abs(lits[i])] == (lits[i] > 0 ? -1 : 1)) { oc(' '); onum(runit[abs(lits[i])]); }
        oc(' '); onum(id); ostr(" 0\n");
        auxid[id] = a; dlist[ndl++] = a; naux++;
      }
      hint(auxid[id]); return;
    }
  }
  hint(id);
}
static void ensure_true(int mu, int z) {
  int v = X(mu, z);
  if (S.st[mu][z] != 1) die(2, "ensure_true on a point not in S");
  if (stamp[v] == curstamp) { if (val[v] != 1) die(2, "conflicting stamp"); touch(v); return; }
  if (aux_on && rootf[v] == 1) { setstamp(v, 1, -1); return; }
  if (SRC[mu][z] == 0) die(2, "decision not on the path");
  hint(SRC[mu][z]); setstamp(v, 1, -1);
}
/* derive 'point (mu,z) not in S' (a fact of its own) unless already known; the caller touches it afterwards */
static void ensure_false(int mu, int z) {
  int v = X(mu, z);
  if (stamp[v] == curstamp) { if (val[v] != -1) die(2, "conflicting stamp"); touch(v); return; }
  if (aux_on && rootf[v] == -1) { setstamp(v, -1, -1); return; }
  int pf = curf, f = -1;
  if (S.st[mu][z] == 2) {
    if (!SRC[mu][z]) die(2, "excluded point not on the path");
    if (factmode) f = fopen_();
    hint(SRC[mu][z]);
    if (factmode) fclose_(f);
    setstamp(v, -1, f); curf = pf; return;
  }
  if (S.st[mu][z] == 1 || isalive(mu, z)) die(2, "ensure_false on an in/alive point");
  if (S.blk[mu][z]) { /* a full line through it: AMO clause of that line on its 4 points and this one */
    for (int a = 0; a < p; a++) { int b = lb(a, mu, z); if (S.cnt[a][b] == 4) {
      int s[5], n = 0;
      if (factmode) f = fopen_();
      for (int m2 = 0; m2 < p; m2++) { int z2 = LZt[a][b][m2]; if (S.st[m2][z2] == 1) ensure_true(m2, z2); }
      for (int m2 = 0; m2 < p; m2++) { int z2 = LZt[a][b][m2]; if (S.st[m2][z2] == 1 || m2 == mu) s[n++] = m2; }
      if (n != 5) die(2, "bad full line");
      int L[5]; for (int i = 0; i < 5; i++) L[i] = -X(s[i], LZt[a][b][s[i]]);
      hint_cnf(lineAM[a][b] + rank(s, 5), L, 5);
      if (factmode) fclose_(f);
      setstamp(v, -1, f); curf = pf; return; } }
    die(2, "blocked point without a full line");
  }
  if (S.placed[mu] >= c[mu]) { /* full column: AM clause of the column */
    int s[MP], n = 0;
    if (factmode) f = fopen_();
    for (int w = 0; w < p; w++) if (S.st[mu][w] == 1) ensure_true(mu, w);
    for (int w = 0; w < p; w++) if (S.st[mu][w] == 1 || w == z) s[n++] = w;
    if (n != c[mu] + 1) die(2, "bad full column");
    int L[MP]; for (int i = 0; i < n; i++) L[i] = -X(mu, s[i]);
    hint_cnf(colAM[mu] + rank(s, n), L, n);
    if (factmode) fclose_(f);
    setstamp(v, -1, f); curf = pf; return;
  }
  die(2, "no reason for a dead point");
}
static void begin_lemma(void) {
  curstamp++; nh = 0; nfact = 0; ndep = 0; curf = -1;
  for (int i = 0; i < np; i++) { int l = path[i], v = abs(l); setstamp(v, l > 0 ? 1 : -1, -1); pmark[v] = curstamp; }
}
/* write the lemma of the facts the last fact needs; the clause is the negation of the path literals they use */
static long long emit_lemma(long long *kids, int nk) {
  if (nfact < 1) die(2, "lemma without facts");
  VS m; memset(&m, 0, sizeof m);
  fneed[nfact - 1] = 1;
  for (int f = nfact - 1; f >= 0; f--) if (fneed[f]) {
    for (int k = 0; k < (int)(sizeof m.w / sizeof m.w[0]); k++) m.w[k] |= fpath[f].w[k];
    for (int d = fdep0[f]; d < fdep1[f]; d++) { if (depbuf[d] >= f) die(2, "forward fact dependency"); fneed[depbuf[d]] = 1; }
  }
  long long id = newid();
  onum(id);
  for (int i = 0; i < np; i++) { int v = abs(path[i]); if (vs_has(&m, v)) { oc(' '); onum(-path[i]); } }
  lastmask = m;
  ostr(" 0");
  for (int f = 0; f < nfact; f++) if (fneed[f]) { oc(' '); onum(fhint[f]); }
  ostr(" 0\n");
  if (nk) { onum(id); ostr(" d"); for (int i = 0; i < nk; i++) { oc(' '); onum(kids[i]); } ostr(" 0\n"); }
  nodes++;
  return id;
}
/* column clause AL on p+1-c points of column mu that are false, plus the point xz if xz >= 0 (forced point: the clause
   is then unit).  pre: points already known false (children), used first. */
static void col_clause(int mu, int pre[][2], int npre, int xz) {
  int s[MP], n = 0, need = p + 1 - c[mu] - (xz >= 0);
  int usd[MP] = {0};
  if (xz >= 0) usd[xz] = 1;
  for (int i = 0; i < npre && n < need; i++) { usd[pre[i][1]] = 1; s[n++] = pre[i][1]; }
  if (aux_on) for (int w = 0; w < p && n < need; w++) if (!usd[w] && rootf[X(mu, w)] == -1) { usd[w] = 1; s[n++] = w; }
  for (int w = 0; w < p && n < need; w++) if (!usd[w] && S.st[mu][w] != 1 && !isalive(mu, w)) { ensure_false(mu, w); s[n++] = w; }
  if (n != need) die(2, "column clause: not enough false points");
  if (xz >= 0) s[n++] = xz;
  for (int i = 1; i < n; i++) for (int j = i; j > 0 && s[j] < s[j - 1]; j--) { int t = s[j]; s[j] = s[j - 1]; s[j - 1] = t; }
  int f = fopen_();
  for (int i = 0; i < n; i++) if (s[i] != xz) { int v = X(mu, s[i]); if (stamp[v] != curstamp) setstamp(v, -1, -1); touch(v); }
  int L[MP]; for (int i = 0; i < n; i++) L[i] = X(mu, s[i]);
  hint_cnf(colAL[mu] + rank(s, n), L, n);
  fclose_(f);
  if (xz >= 0) setstamp(X(mu, xz), 1, f);
}
/* line clause ALO of line (a,b): all points false but the point of column xmu (if xmu >= 0: forced, unit) */
static void line_clause(int a, int b, int xmu) {
  int L[MP];
  for (int mu = 0; mu < p; mu++) if (mu != xmu) ensure_false(mu, LZt[a][b][mu]);
  int f = fopen_();
  for (int mu = 0; mu < p; mu++) { int z = LZt[a][b][mu]; L[mu] = X(mu, z); if (mu != xmu) touch(L[mu]); }
  hint_cnf(lineAL[a][b], L, p);
  fclose_(f);
  if (xmu >= 0) setstamp(X(xmu, LZt[a][b][xmu]), 1, f);
}
/* ---------------- branching heuristics (they only choose; the proof steps are unchanged) ----------------
   Per search node, for an alive point (mu,z): kill = number of alive points that putting it into S kills (the rest of its
   column if that column becomes full, the rest of every line through it with 3 points of S), cov = number of lines
   through it not yet met (cnt 0), covw = sum over those lines of 720 / (alive points on the line).  Memoised per node. */
static const int inv720[MP + 1] = {0, 720, 360, 240, 180, 144, 120, 102, 90, 80, 72, 65, 60, 55, 51, 48, 45, 42};
extern long long snodes;
long long pstamp[MP][MP]; int ptie[MP][MP], pval[MP][MP];
static inline void pinfo(int mu, int z) {
  if (pstamp[mu][z] == snodes) return;
  pstamp[mu][z] = snodes;
  int k = 0, cv = 0, cw = 0;
  if (S.placed[mu] + 1 == c[mu]) k += S.colc[mu] - 1;
  for (int a = 0; a < p; a++) { int b = lb(a, mu, z), n = S.cnt[a][b];
    if (n == 0) { cv++; cw += inv720[(int)S.linc[a][b]]; } else if (n == 3) k += S.linc[a][b] - 1; }
  ptie[mu][z] = k + cv; pval[mu][z] = cw;
}
/* tie key of a constraint (column typ 0 / line typ 1): sum of kill + cov over its alive points; larger is preferred */
static int tiekey(int typ, int x1, int x2) {
  int s = 0;
  if (typ == 0) { for (int z = 0; z < p; z++) if (S.alive[x1][z]) { pinfo(x1, z); s += ptie[x1][z]; } }
  else for (int mu = 0; mu < p; mu++) { int z = LZt[x1][x2][mu]; if (S.alive[mu][z]) { pinfo(mu, z); s += ptie[mu][z]; } }
  return s;
}
/* returns the lemma id (> 0) or -1 if a model of the direct CNF was found.
   Branching: (1) minimum number of children over all columns that still need points (children = alive - need + 1)
   and all lines not yet met (children = alive points); (2) among those, the largest tie key, first found (columns mu
   ascending, then lines (a,b) lexicographic) on equality; (3) children in decreasing covw of their point (stable).
   FOLDING.  A search frame runs a sequence of nodes: a node with one child (forced point) continues in the frame; a
   node with lim > 1 children searches the first lim - 1 children recursively (each returns a lemma), and then its last
   child, forced once the others are excluded, also continues in the frame.  The frame ends at a conflict or when a
   child's lemma does not contain the child's point (backjump).  Only the frame emits a lemma: it replays its events
   (forced points by their ALO / AL clause, children by their lemmas) and keeps the facts its end needs.
   snodes counts all search nodes. */
long long snodes = 0, nforced = 0;
typedef struct { signed char kind, typ, x1, x2, mu, z, npre; long long id; VS km; } Ev; /* kind 0 forced, 1 child lemma */
Ev *evs; int nev = 0, capev = 0;
static Ev *evpush(void) {
  if (nev >= capev) { capev = capev ? 2 * capev : 65536; evs = realloc(evs, capev * sizeof *evs); if (!evs) die(2, "out of memory (events)"); }
  return &evs[nev++];
}
static long long search(void) {
  State save = S; int np0 = np, ev0 = nev;
  int typ = -1, x1 = 0, x2 = 0, cf = 0, cfa = 0, cfb = 0, nl = 0, lim = 0, need = 0, kconf = -1;
  int lst[MP][2];
  for (;;) {
    snodes++;
    int best = 1 << 30, any = 0; typ = -1; cf = 0;
    for (int mu = 0; mu < p && !cf; mu++) { int nd = c[mu] - S.placed[mu]; if (nd > 0) {
      any = 1; if (S.colc[mu] < nd) { cf = 1; cfa = mu; break; }
      int w = S.colc[mu] - nd + 1; if (w < best) best = w; } }
    if (!cf) for (int a = 0; a < p && !cf; a++) for (unsigned int m = S.um[a]; m; m &= m - 1) { int b = __builtin_ctz(m);
      any = 1; int n = S.linc[a][b]; if (n == 0) { cf = 2; cfa = a; cfb = b; break; }
      if (n < best) best = n; }
    if (cf) break;
    if (!any) { /* every column full, every line met: a model of the direct CNF */
      ostr("c SOL"); fprintf(stderr, "RELAXED-SAT SOL");
      for (int mu = 0; mu < p; mu++) for (int z = 0; z < p; z++) if (S.st[mu][z] == 1) {
        oc(' '); onum(mu); oc(','); onum(z); fprintf(stderr, " %d,%d", mu, z); }
      oc('\n'); fprintf(stderr, "\n");
      return -1;
    }
    int bt = -1;
    if (best == 1 && FORCEDFAST) { /* forced: first forced constraint, no tie key (the unit propagation fixpoint does not depend on it) */
      for (int mu = 0; mu < p && typ < 0; mu++) { int nd = c[mu] - S.placed[mu]; if (nd > 0 && S.colc[mu] == nd) { typ = 0; x1 = mu; } }
      for (int a = 0; a < p && typ < 0; a++) for (unsigned int m = S.um[a]; m; m &= m - 1) { int b = __builtin_ctz(m); if (S.linc[a][b] == 1) { typ = 1; x1 = a; x2 = b; break; } }
    } else {
    for (int mu = 0; mu < p; mu++) { int nd = c[mu] - S.placed[mu]; if (nd > 0 && S.colc[mu] - nd + 1 == best) {
      int t = tiekey(0, mu, 0); if (t > bt) { bt = t; typ = 0; x1 = mu; } } }
    for (int a = 0; a < p; a++) for (unsigned int m = S.um[a]; m; m &= m - 1) { int b = __builtin_ctz(m); if (S.linc[a][b] == best) {
      int t = tiekey(1, a, b); if (t > bt) { bt = t; typ = 1; x1 = a; x2 = b; } } }
    }
    if (typ < 0) die(2, "no branching constraint");
    nl = 0;
    if (typ == 0) { for (int z = 0; z < p; z++) if (S.alive[x1][z]) { lst[nl][0] = x1; lst[nl][1] = z; nl++; } }
    else for (int mu = 0; mu < p; mu++) { int z = LZt[x1][x2][mu]; if (S.alive[mu][z]) { lst[nl][0] = mu; lst[nl][1] = z; nl++; } }
    need = typ == 0 ? c[x1] - S.placed[x1] : 1; lim = nl - need + 1;
    if (nl > 1 && lim > 1) { /* value order: decreasing covw, stable insertion sort */
      int key[MP];
      for (int i = 0; i < nl; i++) { pinfo(lst[i][0], lst[i][1]); key[i] = pval[lst[i][0]][lst[i][1]]; }
      for (int i = 1; i < nl; i++) for (int j = i; j > 0 && key[j] > key[j - 1]; j--) {
        int t = key[j]; key[j] = key[j - 1]; key[j - 1] = t;
        int t0 = lst[j][0], t1 = lst[j][1]; lst[j][0] = lst[j - 1][0]; lst[j][1] = lst[j - 1][1]; lst[j - 1][0] = t0; lst[j - 1][1] = t1; }
    }
    if (np + 2 >= (int)(sizeof path / sizeof path[0])) die(2, "path too deep");
    for (int i = 0; i < lim - 1; i++) { /* children but the last: recursive, one lemma each */
      State mid = S;
      path[np++] = X(lst[i][0], lst[i][1]);
      setin(lst[i][0], lst[i][1], 0);
      long long id = search();
      if (id < 0) return -1;
      S = mid; np--;
      Ev *e = evpush(); e->kind = 1; e->mu = lst[i][0]; e->z = lst[i][1]; e->id = id; e->km = lastmask;
      if (!vs_has(&lastmask, X(lst[i][0], lst[i][1]))) { kconf = nev - 1; break; } /* backjump */
      setex(lst[i][0], lst[i][1], 0); path[np++] = -X(lst[i][0], lst[i][1]);
      if (np + 2 >= (int)(sizeof path / sizeof path[0])) die(2, "path too deep");
    }
    if (kconf >= 0) break;
    /* the last child is forced: fold */
    Ev *e = evpush(); e->kind = 0; e->typ = typ; e->x1 = x1; e->x2 = x2; e->mu = lst[lim - 1][0]; e->z = lst[lim - 1][1]; e->npre = lim - 1;
    nforced++;
    path[np++] = X(lst[lim - 1][0], lst[lim - 1][1]);
    setin(lst[lim - 1][0], lst[lim - 1][1], 0);
  }
  /* the frame's lemma: replay the events from the top state */
  S = save; np = np0;
  begin_lemma();
  long long kids[MP * MP]; int nk = 0, pre[MP][2];
  for (int j = ev0; j < nev; j++) {
    Ev *e = &evs[j]; int v = X(e->mu, e->z);
    if (e->kind == 1) {
      if (nk >= MP * MP) die(2, "too many children in a frame");
      kids[nk++] = e->id;
      int f = fopen_(); touch_vs(&e->km, v); hint(e->id); fclose_(f);
      if (j == kconf) break;
      setstamp(v, -1, f); setex_r(e->mu, e->z);
    } else {
      for (int i = 0; i < e->npre; i++) { pre[i][0] = evs[j - e->npre + i].mu; pre[i][1] = evs[j - e->npre + i].z; }
      if (e->typ == 0) col_clause(e->mu, pre, e->npre, e->z);
      else line_clause(e->x1, e->x2, e->mu);
      setin_r(e->mu, e->z);
    }
  }
  if (kconf < 0) { if (cf == 1) col_clause(cfa, NULL, 0, -1); else line_clause(cfa, cfb, -1); }
  nev = ev0;
  long long id = emit_lemma(kids, nk);
  S = save;
  return id;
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
  init_tables();
  memset(&S, 0, sizeof S);
  for (int a = 0; a < p; a++) S.um[a] = (1u << p) - 1;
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
  /* root facts (see ROOT-REDUCED CLAUSES) */
  auxid = calloc(nextid + 1, sizeof *auxid); dlist = malloc((nextid + p * p + 1) * sizeof *dlist);
  if (!auxid || !dlist) die(2, "out of memory");
  for (int mu = 0; mu < p; mu++) for (int z = 0; z < p; z++) {
    int v = X(mu, z);
    if (S.st[mu][z] == 1) { rootf[v] = 1; runit[v] = SRC[mu][z]; continue; }
    if (S.alive[mu][z]) continue;
    rootf[v] = -1;
    curstamp++; nh = 0; ensure_false(mu, z);
    if (nh == 1) runit[v] = hints[0]; /* a unit clause of the CNF */
    else { long long id = newid(); onum(id); oc(' '); onum(-v); ostr(" 0"); for (int i = 0; i < nh; i++) { oc(' '); onum(hints[i]); }
      ostr(" 0\n"); runit[v] = id; dlist[ndl++] = id; nrunit++; }
  }
  aux_on = 1; factmode = 1;
  long long r = search();
  if (r > 0 && ndl) { onum(r); ostr(" d"); for (long long i = 0; i < ndl; i++) { oc(' '); onum(dlist[i]); } ostr(" 0\n"); }
  oflush(); fflush(stdout);
  double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
  /* 'nodes' = number of lemmas in the proof (run_item.sh's count guard: added - CNF = nodes, deleted = nodes - 1) */
  fprintf(stderr, "xccl: nodes %lld %s cpu %.1f s (search-lemmas=%lld search-nodes=%lld forced=%lld aux=%lld root-units=%lld)\n", nodes + naux + nrunit,
          r < 0 ? "RELAXED-SAT (proof incomplete)" : "refuted (empty clause emitted)", secs, nodes, snodes, nforced, naux, nrunit);
  return r < 0 ? 4 : 0;
}
