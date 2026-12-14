#!/usr/bin/env python3
"""Structure of a gl2:d:f witness: orbits of mu_d (mixed torus, acting on AG(2,p) = F_{p^2} by multiplication,
O = (0,0,1) fixed, l_inf: z = 0) on S, split as {O}, points of l_inf, affine points; the norms N(xi) = xi^{p+1}
of the affine points (as elements of F_p^*, up to the subgroup N(mu_d)) and their 'angles'.

usage: describe.py FILE p d
Coordinates are interpreted in the basis (1, theta) of F_{p^2} used by mygroups.prim_quadratic: the affine point
(x, y, 1) is xi = x + y*theta.
"""
import sys, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mygroups as MG  # noqa: E402
from ginst import norm, expand  # noqa: E402


def main():
    fn, p, d = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    S = [norm(list(map(int, l.split())), p) for l in open(fn) if l.strip() and not l.startswith('#')]
    gens = MG.gens_for(f'gl2:{d}:0', p)
    seen, orbs = set(), []
    for P in S:
        if P in seen: continue
        o = expand(p, gens, [P]); seen |= set(o); orbs.append((P, len(o)))
    assert seen == set(S), 'S is not a union of orbits'
    a, b, M, pw = MG.prim_quadratic(p)
    # norm of x + y theta: (x + y theta)(x + y theta^p) = x^2 + a x y - b y^2   (theta + theta^p = a, theta^(p+1) = -b)
    nrm = lambda x, y: (x * x + a * x * y - b * y * y) % p
    O = (0, 0, 1)
    inf = [P for P in S if P[2] == 0]
    aff = [P for P in S if P[2] != 0 and P != O]
    print(f'|S| = {len(S)}; O in S: {O in set(S)}; points on l_inf: {len(inf)}; affine points != O: {len(aff)}')
    print('orbit sizes:', dict(Counter(s for _, s in orbs)), ' number of orbits:', len(orbs))
    norms = Counter(nrm(P[0], P[1]) for P in aff)
    print('norm classes of affine points (value: count):', dict(sorted(norms.items())))
    print(f'distinct norms: {len(norms)}  (x^2 + {a} x y - ({b}) y^2, theta^2 = {a} theta + {b})')


if __name__ == '__main__':
    main()
