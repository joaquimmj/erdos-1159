#!/usr/bin/env python3
"""Map the p = 571 cap-8 witness (results/lsinv/run_49002426202/p571_K8_singer_721_0.txt, 3 orbits of singer:721:0)
into the cyclic model Z_N, N = p^2+p+1, and read it as T + 453 Z_N with T a 3-subset of Z_453.
Point i of the model is the vector x^i in the basis (1, x, x^2) of GF(p^3) = F_p[x]/(x^3 - c x^2 - b x - a), with the
same (a, b, c) as compute/lsinv/groups.py (first primitive cubic, lexicographic search; here (2, 0, 5)); the companion
matrix of that cubic is the lsinv Singer matrix, so its order-721 subgroup is singer:721:0.
usage: python3 explain571.py <witness file>"""
import sys
from collections import Counter
p, (a, b, c) = 571, (2, 0, 5)
N = p * p + p + 1
m = 453


def norm(v):
    for x in v:
        if x % p:
            inv = pow(x, p - 2, p)
            return tuple(y * inv % p for y in v)


idx = {}
u = (1, 0, 0)
D = []
for i in range(N):
    idx[norm(u)] = i
    if u[2] == 0: D.append(i)
    t = u[2]
    u = (t * a % p, (u[0] + t * b) % p, (u[1] + t * c) % p)
assert len(D) == p + 1 and len(idx) == N
pts = [tuple(int(x) for x in l.split()) for l in open(sys.argv[1]) if l.strip()]
S = sorted(idx[norm(v)] for v in pts)
res = Counter(i % m for i in S)
print('|S| =', len(S), ' residues mod 453 with multiplicity:', dict(res))
T = sorted(res)
assert all(v == N // m for v in res.values()), 'not a union of cosets of the order-721 subgroup'
L = Counter(x % m for x in D)
Lf = [L.get(r, 0) for r in range(m)]
loads = [sum(Lf[(t - j) % m] for t in T) for j in range(m)]
H = Counter(loads)
print('T =', T, ' differences:', sorted({(x - y) % m for x in T for y in T if x != y}))
print('class load histogram (x721 = line histogram):', {k: v * (N // m) for k, v in sorted(H.items())})
print('L histogram:', dict(sorted(Counter(Lf).items())))
# translate / Frobenius normal form: is T a translate of {0,86,271} (ksearch output) or its image under x -> p x ?
for f in range(3):
    U = sorted(((pow(p, f, m) * x)) % m for x in T)
    for s in range(m):
        if sorted((x - s) % m for x in U) == [0, 86, 271]:
            print(f'T = p^{f} * ({{0,86,271}} + {s}) up to the order of operations: frobenius power {f}, shift {s}')
