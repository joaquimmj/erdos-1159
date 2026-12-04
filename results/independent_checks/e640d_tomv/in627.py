#!/usr/bin/env python3
"""tomv input for 6-27, t4 = 40, D-frame, orbit representative F number i (vectors derived in gen627.py terms)."""
import sys, itertools
from tomv_io import tomv_input
p = 13
seen, reps = set(), []
for F in itertools.combinations(range(p), 4):
    if F in seen: continue
    reps.append(F)
    for a in range(1, p):
        for g in range(p): seen.add(tuple(sorted((a * x + g) % p for x in F)))
assert len(seen) == 715 and len(reps) == 7
def vec(d):
    v = [0] * (p + 1)
    for k, n in d.items(): v[k] = n
    return tuple(v)
XYv = vec({0: 3, 1: 1, 2: 3, 3: 6})
REG = [vec({1: n1, 3: n3, 4: n4}) for n1, n3, n4 in [(9, 0, 4), (8, 3, 2), (7, 6, 0)]]
F = reps[int(sys.argv[1])]
sys.stdout.write(tomv_input(p, [4 if x in F else 1 for x in range(p)], [[XYv], [XYv]] + [REG] * (p - 2), 1))
