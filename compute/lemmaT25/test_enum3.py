#!/usr/bin/env python3
"""n = 3 copy of compute/n4h/test_enum4.py (sample 3 slopes, enum3). Completeness test of enum4.py: random H(X,Y) = X^3 - e1 X^2 + e2 X - e3 (deg e_j <= j, all coefficients random)
splitting with 3 distinct roots at 4 random slopes; the explicit collineations (a,b) -> (a+beta, -w u a + w b + eps)
then (a,b) -> (al a, al b) (they fix l and V) map its 4 root sets to a listed candidate.  usage: test_enum4.py cand4.txt [n [canon4.txt]]: with canon4.txt also checks that the orbit minimum is listed"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enum3 import canonT, tag, p, inv, images
C = {l.split(None, 1)[1].strip() for l in open(sys.argv[1])}
CC = {l.split(None, 1)[1].strip() for l in open(sys.argv[3])} if len(sys.argv) > 3 else None
n = int(sys.argv[2]) if len(sys.argv) > 2 else 300; random.seed(7); got = 0; tries = 0
ev = lambda c, y: sum(a * pow(y, i, p) for i, a in enumerate(c)) % p
while got < n:
    tries += 1
    e = [[random.randrange(p) for _ in range(j + 1)] for j in (1, 2, 3)]
    rs = {}
    for m in range(p):
        r = [x for x in range(p) if (x**3 - ev(e[0], m) * x * x + ev(e[1], m) * x - ev(e[2], m)) % p == 0]
        if len(r) == 3: rs[m] = r
    if len(rs) < 3: continue
    T = random.sample(sorted(rs), 3)
    Ts = canonT(T)
    for u, v in itertools.permutations(T, 2):
        w = inv((v - u) % p)
        if tuple(sorted((m - u) * w % p for m in T)) == Ts: break
    mp = {m: (m - u) * w % p for m in T}
    R1 = {mp[m]: [w * d % p for d in rs[m]] for m in T}   # beta = eps = 0 first
    # e1'(m') = sum of intercepts, linear in m': c0 + c1 m'; translation adds 3 eps - 3 m' beta
    s0 = sum(R1[0]) % p; s1 = sum(R1[1]) % p; c0, c1 = s0, (s1 - s0) % p
    eps = (-c0) * inv(3) % p; beta = c1 * inv(3) % p
    R2 = {m: [(d + eps - m * beta) % p for d in R1[m]] for m in R1}
    assert all(sum(R2[m]) % p == 0 for m in R2), 'e1 not linear?'
    al = min(range(1, p), key=lambda a: tuple(sorted(x * a % p for x in R2[0])))
    R3 = [tuple(sorted(x * al % p for x in R2[m])) for m in Ts]
    t = tag(Ts, R3)
    assert t in C, ('missing', T, rs, t)
    if CC is not None: assert tag(Ts, min(images(Ts, R3))) in CC, ('canonical missing', t)
    got += 1
print(f'OK: {got} random H (3 split slopes each, {tries} draws) all map to listed candidates')
