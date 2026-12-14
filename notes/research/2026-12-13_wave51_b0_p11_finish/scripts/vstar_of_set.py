"""Pencil profiles and V (W45-vstar) of a given (1..4)-set of PG(2,q), over all points O.
usage: vstar_of_set.py q FILE   (FILE: one point 'a b c' per line, '#' comments)"""
import sys
from fractions import Fraction as Fr
from collections import Counter
q = int(sys.argv[1])
S = {tuple(int(t) % q for t in l.split()) for l in open(sys.argv[2]) if l.strip() and not l.startswith("#")}
def norm(P):
    for i in range(3):
        if P[i] % q:
            inv = pow(P[i], q - 2, q); return tuple(x * inv % q for x in P)
pts = [(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
S = {norm(P) for P in S}
inc = [[P for P in pts if sum(a * b for a, b in zip(P, L)) % q == 0] for L in pts]
loads = [sum(P in S for P in Lp) for Lp in inc]
print(f"|S| = {len(S)}, line loads {dict(sorted(Counter(loads).items()))}")
assert min(loads) >= 1 and max(loads) <= 4
prof = Counter()
for O in pts:
    a = [0] * 4
    for j, Lp in enumerate(inc):
        if O in Lp:
            a[loads[j] - 1] += 1
    mu = Fr(sum((k + 1) * a[k] for k in range(4)), q + 1)
    prof[(sum(a[k] * (k + 1 - mu) ** 2 for k in range(4)), int(O in S), tuple(a))] += 1
for (V, sg, a), n in sorted(prof.items())[:8]:
    print(f"V = {V} ({float(V):.3f})  sigma = {sg}  a = {a}  #points = {n}")
print("min V over all O:", min(prof)[0])
