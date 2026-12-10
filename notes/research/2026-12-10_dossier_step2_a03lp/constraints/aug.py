#!/usr/bin/env python3
"""Augmented direct CNF: compute/xcc/dcnf.py (unchanged, imported read-only) plus implied constraints.

usage: aug.py VARIANT [--p P] K S TYPE M T B2 B3 t Z > out.cnf
VARIANT: plain | defs | A | B | AB | B2 | AB2
  defs : per line l not through P0 (169 lines z = a mu + b): g2_l <-> |l cap S| >= 2, g4_l <-> |l cap S| >= 4,
         d_l <-> g2_l & ~g4_l  (= load in {2,3}, as load in 1..4).  Direct encoding, no further aux vars.
  A    : defs + sum_l d_l = D,  D = (t2+t3)(s) - (v2+v3)(P0),  (t2+t3)(s) = -(s^2-(4p+5)s+4N)/2  (totalizer)
  B    : defs + mod-3 clauses: if s != p+1 (mod 3) every point outside S is on a 2/3-secant;
         if s != 1 (mod 3) every point of S is on a 2/3-secant (lines through P0: loads known from the pencil).
  B2   : defs + exact local mod-3 profile (not used: see report) -- not implemented
Variables 1..p*p are the point variables of dcnf.py (same numbering); aux vars follow.  The dcnf.py clauses come
first, unchanged and in the same order."""
import sys, itertools
sys.path.insert(0, '/home/user/erdos-1159/compute/xcc')
import dcnf
from pysat.card import CardEnc, EncType


def main(a):
    var = a[0]; a = a[1:]
    p = 13
    if a[0] == '--p': p = int(a[1]); a = a[2:]
    k, s = int(a[0]), int(a[1]); args = a[2:]
    base = dcnf.build(p, k, s, *args)
    c, fix, forb = dcnf.item(p, k, s, *args)
    lines = base.split('\n')
    hdr = lines[1].split(); assert hdr[:2] == ['p', 'cnf']
    nv = p * p
    body = [l for l in lines[2:] if l]
    if var == 'plain':
        sys.stdout.write(base); return
    X = lambda mu, z: mu * p + z + 1
    extra = []
    top = nv
    def new():
        nonlocal top; top += 1; return top
    d = {}
    for aa in range(p):
        for b in range(p):
            pts = [X(mu, (aa * mu + b) % p) for mu in range(p)]
            g2, g4, dl = new(), new(), new()
            for i in range(p):
                extra.append([-g2] + [pts[j] for j in range(p) if j != i])
            for x, y in itertools.combinations(pts, 2):
                extra.append([-x, -y, g2])
            for T in itertools.combinations(pts, p - 3):
                extra.append([-g4] + list(T))
            for Q in itertools.combinations(pts, 4):
                extra.append([-q for q in Q] + [g4])
            extra += [[-dl, g2], [-dl, -g4], [dl, -g2, g4]]
            d[aa, b] = dl
    N = p * p + p + 1
    t23 = -(s * s - (4 * p + 5) * s + 4 * N)
    assert t23 % 2 == 0 and t23 >= 0; t23 //= 2
    v2 = sum(1 for mu in range(p) if c[mu] == 1); v3 = sum(1 for mu in range(p) if c[mu] == 2)
    import os
    D = t23 - v2 - v3 + int(os.environ.get('DOFF', 0))  # DOFF: negative controls only
    info = f'c aug variant={var} t2+t3={t23} P0 v2={v2} v3={v3} D={D}'
    if 'A' in var:
        assert 0 <= D <= p * p, D
        enc = CardEnc.equals(lits=[d[k_] for k_ in sorted(d)], bound=D, top_id=top, encoding=EncType.totalizer)
        extra += enc.clauses; top = max(top, enc.nv)
    if 'T' in var:  # t4 window of the typeprune plan for this P0 type (min..max, gaps ignored): non-P0 4-secants
        ty = args[0].replace(',', '')
        R = None
        for l in open('/home/user/erdos-1159/compute/typeprune/plan_t4.txt'):
            w = l.split()
            if w and w[0] == f'{k}-{s}':
                for e in w[1:]:
                    a_, _, r_ = e.partition(':')
                    if a_ == ty:
                        R = [int(x) for part in r_.split(',') if part for x in part.split('-')]
        assert R, 'type not in plan'
        lo, hi = min(R) - k, max(R) - k
        g4s = [d[k_] - 1 for k_ in sorted(d)]  # g4 = d - 1 by construction order (g2, g4, d)
        e1 = CardEnc.atleast(lits=g4s, bound=lo, top_id=top, encoding=EncType.totalizer); extra += e1.clauses; top = max(top, e1.nv)
        e2 = CardEnc.atmost(lits=g4s, bound=hi, top_id=top, encoding=EncType.totalizer); extra += e2.clauses; top = max(top, e2.nv)
        info += f' t4window={min(R)}..{max(R)} nonP0-4sec={lo}..{hi}'
    if 'B' in var:
        out_ok = (s - (p + 1)) % 3 != 0 or os.environ.get('FORCEOUT') == '1'  # FORCEOUT: negative control only
        in_ok = (s - 1) % 3 != 0
        if in_ok: assert v2 + v3 >= 1, 'P0 itself violates the mod-3 lemma'
        nb = 0
        for mu in range(p):
            if c[mu] in (1, 2): continue  # column is a 2/3-secant through P0: clause satisfied
            for z in range(p):
                ls = [d[aa, (z - aa * mu) % p] for aa in range(p)]
                if out_ok: extra.append([X(mu, z)] + ls); nb += 1
                if in_ok: extra.append([-X(mu, z)] + ls); nb += 1
        if out_ok:
            for beta in range(p):  # L0 point (0,1,beta): lines z = beta mu + b, all b, and L0 (load 1)
                extra.append([d[beta, b] for b in range(p)]); nb += 1
        info += f' mod3: s%3={s%3} outside={out_ok} inside={in_ok} clauses={nb}'
    out = [lines[0], info, f'p cnf {top} {len(body) + len(extra)}'] + body
    sys.stdout.write('\n'.join(out) + '\n' + ''.join(' '.join(map(str, cl)) + ' 0\n' for cl in extra))


if __name__ == '__main__':
    main(sys.argv[1:])
