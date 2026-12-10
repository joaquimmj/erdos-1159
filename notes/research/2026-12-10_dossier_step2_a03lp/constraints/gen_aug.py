#!/usr/bin/env python3
"""Augmented direct CNF of an allt4q item: dcnf.py's canonical CNF + the two counting constraints.

usage: gen_aug.py VARIANT [--p P] K S TYPE M T B2 B3 t Z > out.cnf
VARIANT: plain | a | b | ab | defs
  plain : dcnf.py text unchanged (the xccl header line is kept as a comment)
  defs  : plain + line indicators d_l (full equivalence d_l <-> |l cap S| in {2,3}); no constraint on them (control)
  a     : defs + cardinality  sum_l d_l = W(s) - #(lines through P0 of load 2/3)   (counting window, exact)
  b     : plain + d_l -> load in {2,3} (one direction) + mod-3 clauses
  ab    : defs + cardinality + mod-3 clauses
Variables: 1..p^2 = affine points (dcnf numbering X(mu,z) = mu p + z + 1); p^2 + 1 + a p + b = d of line z = a mu + b;
then totalizer auxiliaries (pysat CardEnc.equals, totalizer).
"""
import sys, os, itertools
sys.path.insert(0, '/home/user/erdos-1159/compute/xcc')
import dcnf
from pysat.card import CardEnc, EncType


def build(variant, p, k, s, ty, M, T, B2, B3, t, Z):
    text = dcnf.build(p, k, s, ty, M, T, B2, B3, t, Z)
    if variant == 'plain':
        return text, {}
    c, fix, forb = dcnf.item(p, k, s, ty, M, T, B2, B3, t, Z)
    lines = text.split('\n')
    assert lines[1].startswith('p cnf')
    body = '\n'.join(lines[2:])
    nv = p * p
    X = lambda mu, z: mu * p + z + 1
    D = lambda a, b: nv + 1 + a * p + b
    top = nv + p * p
    extra = []
    full = variant in ('defs', 'a', 'ab')
    for a in range(p):
        for b in range(p):
            pts = [X(mu, (a * mu + b) % p) for mu in range(p)]
            d = D(a, b)
            # d -> load >= 2
            for i in range(p):
                extra.append([-d] + [pts[j] for j in range(p) if j != i])
            # d -> load <= 3
            for sub in itertools.combinations(pts, 4):
                extra.append([-d] + [-x for x in sub])
            if full:
                # load == 2 -> d ; load == 3 -> d
                for r in (2, 3):
                    for sub in itertools.combinations(range(p), r):
                        extra.append([d] + [-pts[j] for j in sub] + [pts[j] for j in range(p) if j not in sub])
    ncard = 0
    info = {}
    q = p
    N = q * q + q + 1
    W2 = -(s * s - (4 * q + 5) * s + 4 * N)
    assert W2 % 2 == 0 and W2 >= 0
    W = W2 // 2
    P0def = sum(1 for mu in range(p) if c[mu] in (1, 2))  # columns of load 2 or 3; L0 has load 1
    R = W - P0def
    info['W'] = W; info['R'] = R
    if variant in ('a', 'ab'):
        enc = CardEnc.equals(lits=[D(a, b) for a in range(p) for b in range(p)], bound=R, top_id=top,
                             encoding=EncType.totalizer)
        extra.extend(enc.clauses)
        top = max(top, enc.nv)
        ncard = len(enc.clauses)
    nmod = 0
    if variant in ('b', 'ab'):
        outside = (s - (q + 1)) % 3 != 0
        inside = (s - 1) % 3 != 0
        info['outside'] = outside; info['inside'] = inside
        for mu in range(p):
            if c[mu] in (1, 2):
                continue  # the column through P0 is itself a 2/3-secant
            for z in range(p):
                ds = [D(a, (z - a * mu) % p) for a in range(p)]
                if outside:
                    extra.append([X(mu, z)] + ds); nmod += 1
                if inside:
                    extra.append([-X(mu, z)] + ds); nmod += 1
        if outside:  # points (0,1,a) of L0 minus P0, all outside S; L0 has load 1
            for a in range(p):
                extra.append([D(a, b) for b in range(p)]); nmod += 1
    info['ncard'] = ncard; info['nmod'] = nmod; info['nextra'] = len(extra)
    ncl = int(lines[1].split()[3]) + len(extra)
    out = [lines[0], f'p cnf {top} {ncl}', body.rstrip('\n')]
    out.append(''.join(' '.join(map(str, cl)) + ' 0\n' for cl in extra).rstrip('\n'))
    return '\n'.join(out) + '\n', info


if __name__ == '__main__':
    a = sys.argv[1:]
    variant = a[0]; a = a[1:]
    p = 13
    if a[0] == '--p':
        p = int(a[1]); a = a[2:]
    k, s = int(a[0]), int(a[1])
    txt, info = build(variant, p, k, s, *a[2:])
    sys.stdout.write(txt)
    print('INFO', info, file=sys.stderr)
