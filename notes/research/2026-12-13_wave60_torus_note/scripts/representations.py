#!/usr/bin/env python3
"""All representations H = H_{s',t'} of a cyclic torus group of order q-1 (note.md, Section 8).

The group <diag(g^s, g^t, 1)> of PGL(3,q) is described by the exponent triple (0, s, t) mod n = q-1,
up to (i) adding a constant to all three entries (scalars), (ii) permuting the coordinates,
(iii) multiplying by a unit mod n (change of generator).  A representation is (0, s', t') with
0 < s' < t' < n integers, gcd(s', t') = 1 (then a -> diag(a^s', a^t', 1) is injective).
For each listed (q, s, t) we print the representations with t' <= tmax, whether they are tame
(char p does not divide s' t' (t'-s')), and the least tame width.
Usage: python3 representations.py
"""
from math import gcd
from itertools import permutations


def reps(q, s, t, tmax=40):
    n = q - 1
    out = set()
    base = (0, s % n, t % n)
    for u in range(1, n):
        if gcd(u, n) != 1:
            continue
        tri = tuple((u * x) % n for x in base)
        for perm in permutations(tri):
            sh = [(x - perm[0]) % n for x in perm]
            a, b = sh[1], sh[2]
            if a == b or a == 0 or b == 0:
                continue
            sp, tp = min(a, b), max(a, b)
            # integer lifts t' + k n are larger; only the least lift matters for width
            if gcd(sp, tp) == 1:
                out.add((sp, tp))
    return sorted(out, key=lambda x: (x[1], x[0]))


def main():
    cases = [(27, 1, 3), (27, 1, 5), (27, 2, 5), (243, 1, 3), (243, 1, 5), (243, 2, 5), (9, 1, 3), (31, 1, 3), (31, 1, 5)]
    for q, s, t in cases:
        p = [r for r in (2, 3, 5, 7, 31) if q % r == 0][0]
        R = reps(q, s, t)
        tame = [(a, b) for a, b in R if (a * b * (b - a)) % p != 0]
        mins = R[:6]
        print('q=%d H_{%d,%d}: %d representations; smallest widths %s; least TAME width %s; char %d' % (
            q, s, t, len(R), mins, tame[0] if tame else None, p))


if __name__ == '__main__':
    main()
