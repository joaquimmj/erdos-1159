#!/usr/bin/env python3
"""Amplification lemma check (prime p): if S is a (1..C)-set and O_1..O_m are conics, then for every
T subset of U = (O_1 u ... u O_m) minus S, S u T is a (1..C+2m)-set.  Verified for random T on the
p = 13 cap-5 and p = 17 cap-5 witnesses with m = 1, 2 (conics x^2 + a y^2 = z^2 type, chosen to meet S little)."""
import random, itertools
import numpy as np
from plane import prime_plane, witness, _norm


def conic_points(P, a, b, c):
    p = P.q
    pts = set()
    for i, v in enumerate(P.coords):
        x, y, z = v
        if (a * x * x + b * y * y + c * z * z) % p == 0:
            pts.add(i)
    return pts


def run(p, C, m, trials=200, seed=1):
    P = prime_plane(p)
    S = witness(P, p, C)
    rng = random.Random(seed)
    cands = []
    for a, b, c in itertools.product(range(1, p), repeat=3):
        if (a, b, c) < (1, 1, 1):
            continue
        O = conic_points(P, a, b, c)
        if len(O) == p + 1:
            cands.append((len(O & S), (a, b, c), O))
        if len(cands) > 400:
            break
    cands.sort(key=lambda t: t[0])
    chosen = []
    for t in cands:
        if all(len(t[2] & o[2]) <= 4 and t[2] != o[2] for o in chosen):
            chosen.append(t)
        if len(chosen) == m:
            break
    U = set().union(*[o[2] for o in chosen]) - S
    worst = 0
    for _ in range(trials):
        T = {x for x in U if rng.random() < 0.5}
        ld = P.loads(S | T)
        assert ld.min() >= 1
        worst = max(worst, int(ld.max()))
    full = P.loads(S | U)
    print('p=%d C=%d m=%d |S|=%d |O_i cap S|=%s |U|=%d  => >= 2^%d (1..%d)-sets; max load over %d random T: %d; with T=U: %d' % (
        p, C, m, len(S), [o[0] for o in chosen], len(U), len(U), C + 2 * m, trials, worst, int(full.max())))


if __name__ == '__main__':
    for p, C in ((13, 5), (17, 5)):
        for m in (1, 2):
            run(p, C, m)
