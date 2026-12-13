#!/usr/bin/env python3
"""Two-curve torus-invariant sets at q = 9, 27, 243 and at small primes (Section 8 of note.md).

Sets (all with the three vertices V added):
  H13 : {y = x^3} u {y = -x^3}          invariant under H_{1,3} = {diag(a, a^3, 1)}
  H15 : {y = x^5} u {y = -x^5}          invariant under H_{1,5}
  H25 : {y^2 = x^5} u {y^2 = -x^5}      invariant under H_{2,5}
For each q: size, invariance check, histogram of all line loads, generic-line load law,
factorial moments M_1..M_4 of generic loads versus mu^j (mu = |S_0|/(q-1)), and for the
two curves separately the joint law of (points on curve 1, points on curve 2) on generic lines.
Usage: python3 q3r_examples.py [q ...]   (default: 9 27 31 37 41 43 243)
"""
import sys
from collections import Counter
import numpy as np
from gf import GF, line_loads, all_lines, is_generic

V = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def field_for(q):
    for p in [2, 3, 5, 7]:
        r, x = 0, q
        while x % p == 0:
            x //= p
            r += 1
        if x == 1 and r >= 1:
            return GF(p, r)
    return GF(q, 1)


def curve(F, s, t, c):
    """torus points of y^s = c x^t"""
    pts = []
    for x in F.nonzero():
        rhs = F.mul[c, F.power(x, t)]
        for y in F.nonzero():
            if F.power(y, s) == rhs:
                pts.append((x, y, 1))
    return pts


def ffact(x, j):
    v = np.ones_like(x, dtype=float)
    for r in range(j):
        v *= (x - r)
    return v


def run(q):
    F = field_for(q)
    one = 1
    m1 = int(F.neg[1])
    out = []
    lines = all_lines(F)
    gen_mask = np.array([is_generic(l) for l in lines])
    for name, (s, t) in [('H13', (1, 3)), ('H15', (1, 5)), ('H25', (2, 5))]:
        C1 = curve(F, s, t, one)
        C2 = curve(F, s, t, m1)
        S0 = set(C1) | set(C2)
        S = S0 | set(V)
        # invariance under diag(g^s, g^t, 1)
        gs, gt = F.g(s), F.g(t)
        img = {(F.mul[gs, x], F.mul[gt, y], 1) for (x, y, z) in S0}
        inv = (img == S0)
        _, loads = line_loads(F, S, lines)
        _, l1 = line_loads(F, set(C1), lines)
        _, l2 = line_loads(F, set(C2), lines)
        hist_all = Counter(loads.tolist())
        g = loads[gen_mask]
        hist_gen = Counter(g.tolist())
        n = q - 1
        mu = len(S0) / n
        M = [ffact(g, j).mean() for j in range(1, 5)]
        joint = Counter(zip(l1[gen_mask].tolist(), l2[gen_mask].tolist()))
        empty = int((loads == 0).sum())
        cap = int(loads.max())
        tag = '(1..%d)-set' % cap if empty == 0 else 'NOT blocking (%d empty lines)' % empty
        out.append('q=%d %s: |C1|=%d |C2|=%d |S|=%d invariant=%s  %s' % (q, name, len(C1), len(C2), len(S), inv, tag))
        out.append('   all-line loads %s' % dict(sorted(hist_all.items())))
        out.append('   generic loads  %s' % dict(sorted(hist_gen.items())))
        out.append('   mu=%.4f  M_1..M_4 = %s   mu^j = %s' % (mu, ' '.join('%.3f' % x for x in M),
                                                         ' '.join('%.3f' % mu ** j for j in range(1, 5))))
        out.append('   joint (pts on curve1, pts on curve2) on generic lines: %s' % dict(sorted(joint.items())))
    return out


if __name__ == '__main__':
    qs = [int(a) for a in sys.argv[1:]] or [9, 27, 31, 37, 41, 43, 243]
    for q in qs:
        for line in run(q):
            print(line, flush=True)
