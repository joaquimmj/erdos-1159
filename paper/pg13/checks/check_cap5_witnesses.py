#!/usr/bin/env python3
"""Check stored cap-5 blocking sets of PG(2,p), p in {23,29,31,37}.

Two input formats:
  coords  <p> <file>          : lines 'x y z' (comments '#'); all lines a.x = 0 of PG(2,p) are enumerated.
  singer  <p> <Dfile> <file>  : Dfile holds 'p N' and a perfect difference set D modulo N = p^2+p+1;
                                points are residues mod N, lines are the translates D + i.  The program checks that
                                D is a perfect difference set (every nonzero residue is a difference exactly once).
Prints |S|, the minimum and the maximum line intersection, and the line spectrum.
"""
import sys
from collections import Counter
def report(p, counts, n):
    c = Counter(counts)
    print(f"p={p} |S|={n} lines={len(counts)} min={min(counts)} max={max(counts)} spectrum={dict(sorted(c.items()))}")
mode, p = sys.argv[1], int(sys.argv[2])
if mode == 'coords':
    S = set()
    for ln in open(sys.argv[3]):
        if ln.strip() and not ln.startswith('#'):
            x, y, z = (int(t) % p for t in ln.split()); S.add((x, y, z))
    P = [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]
    # normalise S
    def norm(v):
        for c in v:
            if c:
                i = pow(c, p - 2, p); return tuple(a * i % p for a in v)
    S = {norm(v) for v in S}
    assert S <= set(P)
    counts = [sum(1 for v in S if (a[0]*v[0] + a[1]*v[1] + a[2]*v[2]) % p == 0) for a in P]
    report(p, counts, len(S))
else:
    toks = open(sys.argv[3]).read().split(); pp, N = int(toks[0]), int(toks[1]); D = [int(t) for t in toks[2:]]
    assert pp == p and N == p * p + p + 1 and len(D) == p + 1
    diffs = Counter((a - b) % N for a in D for b in D if a != b)
    assert len(diffs) == N - 1 and set(diffs.values()) == {1}
    S = {int(t) for t in open(sys.argv[4]).read().split()}
    Dset = set(D)
    counts = [sum(1 for x in S if (x - i) % N in Dset) for i in range(N)]
    report(p, counts, len(S))
