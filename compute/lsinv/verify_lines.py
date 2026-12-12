#!/usr/bin/env python3
"""Verifier (pure standard library, no code shared with the search): checks that a point set S of PG(2,p), p prime,
meets every line in between 1 and C points.

usage: python3 verify_lines.py FILE p C        (FILE: one point 'x y z' per line, '#' lines ignored)

Method: an explicit load table over all p^2+p+1 lines. For each point P of S, the p+1 lines through P are listed
(as the points of the dual line P^perp, from a basis of P^perp) and their loads incremented. Every line gets
checked; cost |S|(p+1) normalisations, so it is fast up to p ~ 1000 (src/verify.py, which scans all lines against
all points, is quadratic and becomes slow above p ~ 300).
Checks also: p prime, points nonzero and distinct, each pencil has p+1 distinct lines through P, and the incidence
double count sum(loads) = |S|(p+1).
"""
import sys
from math import isqrt


def main():
    path, p, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    assert p > 1 and all(p % r for r in range(2, isqrt(p) + 1)), 'p not prime'
    inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]

    def index(a, b, c):  # normalised index of the projective point / line (a:b:c)
        a %= p; b %= p; c %= p
        if c: i = inv[c]; return (a * i % p) * p + b * i % p
        if b: return p * p + a * inv[b] % p
        if a: return p * p + p
        raise ValueError('zero vector')

    S = []
    for ln in open(path):
        ln = ln.strip()
        if ln and not ln.startswith('#'):
            S.append(tuple(int(t) % p for t in ln.split()))
    keys = [index(*v) for v in S]
    assert len(set(keys)) == len(keys), 'duplicate points'
    N = p * p + p + 1
    load = [0] * N
    for (a, b, c) in S:
        # basis u, w of {L : L.P = 0}
        if c: u, w = (c, 0, -a), (0, c, -b)
        elif b: u, w = (b, -a, 0), (0, 0, 1)
        else: u, w = (0, 1, 0), (0, 0, 1)
        seen = set()
        for t in range(p):
            L = (u[0] + t * w[0], u[1] + t * w[1], u[2] + t * w[2])
            assert (L[0] * a + L[1] * b + L[2] * c) % p == 0
            seen.add(index(*L))
        seen.add(index(*w))
        assert len(seen) == p + 1, 'pencil not of size p+1'
        for j in seen: load[j] += 1
    assert sum(load) == len(S) * (p + 1)
    hist = {}
    for x in load: hist[x] = hist.get(x, 0) + 1
    ok = min(load) >= 1 and max(load) <= C
    print(f"PG(2,{p}) |S|={len(S)} lines={N} min={min(load)} max={max(load)} hist={dict(sorted(hist.items()))}")
    print('OK' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


main()
