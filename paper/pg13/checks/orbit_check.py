#!/usr/bin/env python3
"""Independent orbit check for the 1,711 frame configurations of Lemma t3frame (q = 13).

Input: compute/lemmaT25/canon3.txt (one configuration per line: ID, slope triple T, three root sets R).
For every configuration the program applies all 1,872 elements (x,y) -> (alpha x, gamma x + delta y) of G_0,
recomputes slope and intercept of each image line from the images of two of its points, and collects the
orbit.  It asserts that each configuration has three distinct slopes and three 3-element root sets with zero
sum, and prints the number of configurations, the sum of the orbit sizes, and the number of overlaps between
orbits.  Completeness of the list holds iff overlaps = 0 and the orbit-size sum equals 286 * 22^3 = 3,045,328.
"""
import sys
p = 13
inv = {x: pow(x, p - 2, p) for x in range(1, p)}
cfgs = []
for line in open(sys.argv[1]):
    a = line.split()
    T = tuple(int(x) for x in a[1][2:].split(','))
    R = [tuple(int(x) for x in r.split(',')) for r in a[2][2:].split('/')]
    cfgs.append((T, R))
def line_through(P, Q):
    (a1, b1), (a2, b2) = P, Q
    m = (b2 - b1) * inv[(a2 - a1) % p] % p
    return m, (b1 - m * a1) % p
G = [(al, ga, de) for al in range(1, p) for ga in range(p) for de in range(1, p)]
assert len(G) == 1872
seen = set(); total = 0; bad = 0
for T, R in cfgs:
    assert len(set(T)) == 3
    for r in R:
        assert len(set(r)) == 3 and sum(r) % p == 0
    orbit = set()
    for al, ga, de in G:
        f = lambda pt: ((al * pt[0]) % p, (ga * pt[0] + de * pt[1]) % p)
        img = []
        for m, r in zip(T, R):
            nm = None; nr = set()
            for c in r:
                mm, cc = line_through(f((0, c)), f((1, (m + c) % p)))
                assert nm is None or nm == mm
                nm = mm; nr.add(cc)
            img.append((nm, frozenset(nr)))
        orbit.add(frozenset(img))
    bad += len(orbit & seen); seen |= orbit; total += len(orbit)
print("configs", len(cfgs), "orbit-size-sum", total, "overlaps", bad)
print("expected", 286 * 22 ** 3)
