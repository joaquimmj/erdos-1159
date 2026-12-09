// la.c: small look-ahead cuber (own code, for the hard all-t4 items; compute/harditems/NOTE.md).
// Reads a DIMACS CNF, splits on decision variables chosen by failed-literal look-ahead, prints cubes "a l1 .. 0".
// Candidates: variables 1..NV (NV = 183 point variables of PG(2,13) by default: the split is on points of the plane).
// Score of v: (1 + n(v)) * (1 + n(-v)), n(l) = number of variables newly assigned by unit propagation of l.
// A failed literal l (propagation conflict) is printed as its own cube (path + l) and the search goes on with -l, so the
// cubes always form a complete decision tree and their negations alone are UNSAT (cover-pure, ENCODING.md §13.1 (b)).
// The cubes are a heuristic only: every run proves (a) each cube UNSAT with DRAT and (b) the cover (negated cubes UNSAT).
// Input is parsed strictly: a malformed header or body (bad token, literal beyond nv, clause count != header) exits 2.
// Candidates are clamped to min(NV, nv).  Output lines are "a <lits> 0"; "a 0" (the empty cube) only as the sole line.
// A CNF with an empty clause (and otherwise well formed) is trivially UNSAT: the output is the empty cube "a 0" alone.
// usage: la <cnf> <depth> [NV]     build: gcc -O2 -o la la.c
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int nv, nc, *cls, *cstart, *clen, **watch, *nwatch, *capw, *val, *trail, ntrail, NVc;
static void addw(int lit, int c) {
  int i = lit > 0 ? 2 * lit : -2 * lit + 1;
  if (nwatch[i] == capw[i]) { capw[i] = capw[i] ? 2 * capw[i] : 4; watch[i] = realloc(watch[i], capw[i] * sizeof(int)); }
  watch[i][nwatch[i]++] = c;
}
#define V(l) ((l) > 0 ? val[l] : -val[-(l)])
static int assign(int l) { if (V(l) == 1) return 1; if (V(l) == -1) return 0; if (l > 0) val[l] = 1; else val[-l] = -1; trail[ntrail++] = l; return 1; }
// propagate from position qh; returns 0 on conflict
static int propagate(int qh) {
  while (qh < ntrail) {
    int l = -trail[qh++]; int wi = l > 0 ? 2 * l : -2 * l + 1;  // clauses watching l (now false)
    int *w = watch[wi];
    for (int k = 0; k < nwatch[wi]; ) {
      int c = w[k]; int *C = cls + cstart[c]; int n = clen[c];
      if (C[0] == l) { C[0] = C[1]; C[1] = l; }
      if (V(C[0]) == 1) { k++; continue; }
      int found = 0;
      for (int j = 2; j < n; j++) if (V(C[j]) != -1) { int t = C[1]; C[1] = C[j]; C[j] = t; addw(C[1], c); w = watch[wi]; w[k] = w[--nwatch[wi]]; found = 1; break; }
      if (found) continue;
      if (V(C[0]) == -1) return 0;
      assign(C[0]); k++;
    }
  }
  return 1;
}
static void undo(int to) { while (ntrail > to) { int l = trail[--ntrail]; val[abs(l)] = 0; } }
static int units0 = 0;
static int path[4096], npath;
static void emit(void) { printf("a"); for (int i = 0; i < npath; i++) printf(" %d", path[i]); printf(" 0\n"); }
// node: current assignment = root + path; returns after printing all cubes below
static void node(int depth) {
  int base = ntrail;
  if (depth == 0) { emit(); return; }
  int best = 0; double bs = -1;
  for (int v = 1; v <= NVc; v++) {
    if (val[v]) continue;
    int s[2];
    for (int ph = 0; ph < 2; ph++) {
      int l = ph ? -v : v; int t = ntrail; assign(l);
      int ok = propagate(t); s[ph] = ok ? ntrail - t : -1; undo(t);
    }
    if (s[0] < 0 && s[1] < 0) { emit(); return; }       // node refuted by propagation: print as a cube
    if (s[0] < 0 || s[1] < 0) {                          // failed literal: force the other phase, stay at this node
      int fl = s[0] < 0 ? v : -v; path[npath++] = fl; emit(); npath--;   // failed branch: a cube refuted by propagation
      int l = -fl; path[npath++] = l; int t = ntrail; assign(l);
      if (!propagate(t)) { emit(); undo(t); npath--; return; }
      node(depth); undo(t); npath--; return;
    }
    double sc = (1.0 + s[0]) * (1.0 + s[1]);
    if (sc > bs) { bs = sc; best = v; }
  }
  if (!best) { emit(); return; }
  for (int ph = 0; ph < 2; ph++) {
    int l = ph ? -best : best; path[npath++] = l; int t = ntrail; assign(l);
    if (!propagate(t)) emit(); else node(depth - 1);
    undo(t); npath--;
  }
  (void)base;
}
static int fail(const char *m) { fprintf(stderr, "la: %s\n", m); exit(2); }
int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: la cnf depth [NV]\n"); return 1; }
  FILE *f = fopen(argv[1], "r"); if (!f) fail("cannot open input");
  int depth = atoi(argv[2]); NVc = argc > 3 ? atoi(argv[3]) : 183;
  // header: comment lines ('c ...', any length) until the first 'p cnf nv nc' line; anything else is an error
  char *line = NULL; size_t lcap = 0; ssize_t ln; int hdr = 0;
  while ((ln = getline(&line, &lcap, f)) > 0) {
    if (line[0] == 'c') continue;
    if (sscanf(line, "p cnf %d %d", &nv, &nc) == 2 && nv > 0 && nc >= 0) { hdr = 1; break; }
    fail("bad line before the p cnf header");
  }
  free(line);
  if (!hdr) fail("no p cnf header");
  if (NVc > nv) NVc = nv;                       // candidates are variables 1..min(NV, nv)
  int cap = 1 << 20, used = 0, c = 0, ncl = 0;  // ncl: clauses read (units included), must equal nc
  cls = malloc(cap * sizeof(int)); cstart = malloc((nc + 1) * sizeof(int)); clen = calloc(nc + 1, sizeof(int));
  watch = calloc(2 * nv + 2, sizeof(int *)); nwatch = calloc(2 * nv + 2, sizeof(int)); capw = calloc(2 * nv + 2, sizeof(int));
  val = calloc(nv + 1, sizeof(int)); trail = malloc((nv + 1) * sizeof(int));
  int lit, start = 0; cstart[0] = 0;
  int *unit = malloc((nc + 1) * sizeof(int)), nunit = 0;
  int r, hasempty = 0;
  while ((r = fscanf(f, "%d", &lit)) == 1) {
    if (lit > nv || lit < -nv) fail("literal out of range");
    if (used == cap) { cap *= 2; cls = realloc(cls, cap * sizeof(int)); }
    if (lit) { cls[used++] = lit; continue; }
    if (++ncl > nc) fail("more clauses than the header says");
    int n = used - start;
    if (n == 0) { hasempty = 1; continue; }
    if (n == 1) { unit[nunit++] = cls[start]; used = start; continue; }
    cstart[c] = start; clen[c] = n; c++; start = used;
  }
  if (r != EOF || !feof(f)) fail("unexpected token in the clause body");
  if (used != start) fail("last clause not terminated by 0");
  if (ncl != nc) fail("fewer clauses than the header says");
  if (hasempty) { printf("a 0\n"); return 0; }
  nc = c;
  for (int i = 0; i < nc; i++) { addw(cls[cstart[i]], i); addw(cls[cstart[i] + 1], i); }
  for (int i = 0; i < nunit; i++) if (!assign(unit[i])) { fprintf(stderr, "c root conflict\n"); emit(); return 0; }
  if (!propagate(0)) { fprintf(stderr, "c root conflict\n"); emit(); return 0; }
  units0 = ntrail;
  fprintf(stderr, "c root: %d assigned of %d\n", ntrail, nv);
  node(depth);
  return 0;
}
