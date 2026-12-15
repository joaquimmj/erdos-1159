"""Write points/lines of PG(n,p), p prime, as a line-incidence file: first line 'npts nlines', then one line per
projective line listing its point indices. Usage: python3 -I gen.py n p > out.txt"""
import sys, itertools
n, p = int(sys.argv[1]), int(sys.argv[2])
def norm(v):
    for c in v:
        if c % p:
            inv = pow(c, p-2, p); return tuple((x*inv) % p for x in v)
pts = sorted({norm(v) for v in itertools.product(range(p), repeat=n+1) if any(v)})
ix = {v: i for i, v in enumerate(pts)}
lines = set()
for a, b in itertools.combinations(pts, 2):
    L = frozenset(ix[norm([(s*x + t*y) % p for x, y in zip(a, b)])] for s in range(p) for t in range(p) if s or t)
    lines.add(L)
print(len(pts), len(lines))
for L in sorted(lines, key=sorted):
    print(*sorted(L))
