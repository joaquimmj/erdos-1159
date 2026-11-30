#!/usr/bin/env python3
"""DIMACS CNF generator: does PG(2,p), p prime, contain a point set S with
1 <= |S ∩ L| <= C for every line L ?

usage: python3 src/gen_cnf.py p C [--flag] [--minsize K] > out.cnf

Variables 1..N: x_j = 1 iff point j is in S (point order = sorted normalized triples,
written to stderr-free mapping file <out>.map if --map is given).

Encodings
- at least one: plain clause per line
- at most C: Sinz sequential counter per line
- --flag: symmetry break. Justification (to be written up in the proof):
  if a valid S exists, an inclusion-minimal blocking subset S' ⊆ S also has
  every line meeting it in 1..C points (subset keeps <= C, minimality keeps >= 1).
  In a minimal blocking set every point lies on a tangent line. PGL(3,p) is
  transitive on incident point-line pairs (flags), so WLOG P0=(0,0,1) ∈ S and the
  line L0 = {z-coordinate... } i.e. the line with dual coords (1,0,0) (x=0), which
  contains P0, is tangent at P0: all other points of L0 are excluded.
- --minsize K: cardinality |S| >= K (Sinz counter on the complement). For prime p,
  Blokhuis (1994): a nontrivial blocking set of PG(2,p) has >= 3(p+1)/2 points; S
  is nontrivial since C < p+1.
"""
import itertools, sys

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, p)
            return tuple(y * inv % p for y in v)

def plane(p):
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    idx = {P: i for i, P in enumerate(pts)}
    lines = [[idx[P] for P in pts if sum(a * b for a, b in zip(L, P)) % p == 0] for L in pts]
    return pts, idx, lines

class CNF:
    def __init__(self, nvars):
        self.n = nvars
        self.clauses = []
    def new(self):
        self.n += 1
        return self.n
    def add(self, c):
        self.clauses.append(c)
    def at_most(self, lits, k):
        """Sinz sequential counter: sum(lits) <= k. s[i][j] = 'at least j+1 of first i+1'."""
        n = len(lits)
        if k >= n:
            return
        if k == 0:
            for l in lits:
                self.add([-l])
            return
        s = [[self.new() for _ in range(k)] for _ in range(n - 1)]
        self.add([-lits[0], s[0][0]])
        for j in range(1, k):
            self.add([-s[0][j]])
        for i in range(1, n - 1):
            self.add([-lits[i], s[i][0]])
            self.add([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.add([-lits[i], -s[i - 1][j - 1], s[i][j]])
                self.add([-s[i - 1][j], s[i][j]])
            self.add([-lits[i], -s[i - 1][k - 1]])
        self.add([-lits[n - 1], -s[n - 2][k - 1]])

def build(p, C, flag=False, minsize=None):
    pts, idx, lines = plane(p)
    N = len(pts)
    cnf = CNF(N)
    var = lambda j: j + 1
    for L in lines:
        cnf.add([var(j) for j in L])
        cnf.at_most([var(j) for j in L], C)
    if flag:
        P0 = idx[(0, 0, 1)]
        L0 = [idx[P] for P in pts if P[0] == 0]  # line x = 0, contains (0,0,1)
        assert P0 in L0
        cnf.add([var(P0)])
        for j in L0:
            if j != P0:
                cnf.add([-var(j)])
    if minsize:
        # |S| >= K  <=>  |complement| <= N-K
        cnf.at_most([-var(j) for j in range(N)], N - minsize)
    return pts, cnf

def main():
    args = sys.argv[1:]
    p, C = int(args[0]), int(args[1])
    flag = "--flag" in args
    minsize = int(args[args.index("--minsize") + 1]) if "--minsize" in args else None
    pts, cnf = build(p, C, flag, minsize)
    out = sys.stdout
    out.write(f"c PG(2,{p}) cap {C} flag={flag} minsize={minsize}\n")
    out.write(f"c vars 1..{len(pts)} = points in sorted normalized order\n")
    out.write(f"p cnf {cnf.n} {len(cnf.clauses)}\n")
    for c in cnf.clauses:
        out.write(" ".join(map(str, c)) + " 0\n")

if __name__ == "__main__":
    main()
