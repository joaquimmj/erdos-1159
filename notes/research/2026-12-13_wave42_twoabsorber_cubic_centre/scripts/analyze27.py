"""Structure of solved CUBIC sets at q = 27 (and q = 9) and of prime CUBIC solutions.
For each solution of mode 0: column profile, |I|, and the best fit of the absorber points by a
'linearised' function a*x^3 + b*x + c (q = 27, F_3-affine maps) or by a cubic a x^3 + b x^2 + c x + d (primes).
usage: python3 scripts/analyze27.py data/sols.txt"""
import sys
from collections import Counter
from itertools import product
sys.path.insert(0, "scripts")
from verify import Field

for row in open(sys.argv[1]):
    if not row.startswith("q="):
        continue
    head, pts = row.split("pts:")
    kv = dict(t.split("=") for t in head.split())
    q, mode, C = int(kv["q"]), int(kv["mode"]), int(kv["C"])
    if mode != 0 or q not in (9, 27, 41, 43, 47, 53):
        continue
    F = Field(q)
    M = [[F.mul(a, b) for b in range(q)] for a in range(q)]
    A = [[F.add(a, b) for b in range(q)] for a in range(q)]
    ids = list(map(int, pts.split()))
    aff = [divmod(i, q) for i in ids if i < q * q]
    I = [i - q * q for i in ids if i >= q * q]
    cube = {x: M[M[x][x]][x] for x in range(q)}
    G = [(x, y) for (x, y) in aff if y != cube[x]]
    prof = Counter(Counter(x for x, _ in aff).values())
    best = (0, None)
    if q in (9, 27):
        for a, b, c in product(range(q), repeat=3):
            hit = sum(1 for (x, y) in G if A[A[M[a][cube[x]]][M[b][x]]][c] == y)
            if hit > best[0]:
                best = (hit, (a, b, c))
    print(f"q={q} C={C} |S|={len(ids)} |G|={len(G)} |I|={len(I)} column profile {dict(prof)} "
          f"best a*x^3+b*x+c fit {best[0]}/{len(G)} {best[1] if q in (9, 27) else ''}")
