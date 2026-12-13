"""q = 27 CUBIC cap-4 solutions: fit the absorber by an F_3-affine map a*x + b*x^3 + c*x^9 + d (all such maps).
usage: python3 scripts/fit27.py data/sols.txt"""
import sys
from itertools import product
sys.path.insert(0, "scripts")
from verify import Field
F = Field(27); q = 27
M = [[F.mul(a, b) for b in range(q)] for a in range(q)]
A = [[F.add(a, b) for b in range(q)] for a in range(q)]
for row in open(sys.argv[1]):
    if not row.startswith("q=27 mode=0 C=4"):
        continue
    ids = list(map(int, row.split("pts:")[1].split()))
    aff = [divmod(i, q) for i in ids if i < q * q]
    x3 = {x: M[M[x][x]][x] for x in range(q)}
    x9 = {x: M[M[x3[x]][x3[x]]][x3[x]] for x in range(q)}
    G = [(x, y) for (x, y) in aff if y != x3[x]]
    best = (0, None)
    for a, b, c in product(range(q), repeat=3):
        # d determined by the first point
        x0, y0 = G[0]
        base = A[A[M[a][x0]][M[b][x3[x0]]]][M[c][x9[x0]]]
        d = next(t for t in range(q) if A[base][t] == y0)
        hit = sum(1 for (x, y) in G if A[A[A[M[a][x]][M[b][x3[x]]]][M[c][x9[x]]]][d] == y)
        if hit > best[0]:
            best = (hit, (a, b, c, d))
    print(f"|G|={len(G)} best F_3-affine fit {best[0]}/{len(G)} coeffs (x, x^3, x^9, 1) = {best[1]}")
