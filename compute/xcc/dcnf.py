#!/usr/bin/env python3
"""Direct CNF of an allt4q item (compute/xcc/NOTE.md), built from the item row alone (independent of xccl.c).

Item row (compute/allt4q/mkcaseq.py k s): idx, P0 type v1,v2,v3, pencil M T B2 B3 (slopes 2..p-1 of the lines y = mu x
through P0 that are 4-, 1-, 2-, 3-secants; '-' = none), t (fourth point (1,0,t) of L1), Z (S on L2 besides P0).
Normal form (ENCODING.md §5, §9, §12.4, §20): P0 = (0,0,1); L0 = {x = 0} tangent at P0; L1 = {y = 0}, L2 = {y = x}
4-secants; Q1 = (1,0,0), R = (1,0,1), (1,0,t) in S; M1 = {z = 0} tangent at Q1; S on L2 = P0 + {(1,1,z) : z in Z}.

Variables: the affine point (1,mu,z) is variable mu*p + z + 1 (mu, z in 0..p-1).  The points of L0 are not variables
(L0 \\ {P0} is disjoint from S).  Clauses, in the canonical order (also in the header of xccl.c):
  1. fixed points, positive units: (0,0) = Q1, (0,1) = R, (0,t), then (1,z) for z in Z ascending
  2. forbidden points, negative units: (mu,0) for mu = 1..p-1 (the points of M1 other than Q1)
  3. every line z = a mu + b (a, b = 0..p-1; points (1,mu,a mu+b)): at least one point (mu ascending), and for every
     5-subset (colex order) not all five: 1 <= |line cap S| <= 4 (its point (0,1,a) at infinity lies on L0, not in S)
  4. every column mu (the line y = mu x minus P0): exactly c_mu points, c_mu = |S cap {y = mu x}| - 1 = 3 for
     mu in {0,1} u M, 0 for T, 1 for B2, 2 for B3: AtMost by all (c+1)-subsets (negative), AtLeast by all
     (p+1-c)-subsets (positive, only if c >= 1), colex order.
First line: 'c xccl-item p=.. c=.. fix=.. forb=..' (read by xccl), second line 'p cnf p*p N'.
colex order of r-subsets of 0..p-1: sort by the reversed tuple.

usage: dcnf.py [--p P] K S TYPE M T B2 B3 t Z > item.cnf     (one item row; TYPE = v1,v2,v3, Z = a,b,c)
       dcnf.py --idx K S IDX > item.cnf                      (row IDX of compute/allt4q/mkcaseq.py K S)
       add --sha to print only the sha256/16 of the CNF text"""
import hashlib, itertools, os, subprocess, sys
from functools import lru_cache

D = os.path.dirname(os.path.abspath(__file__))


def colex(n, r):
    return sorted(itertools.combinations(range(n), r), key=lambda s: s[::-1])


def cl(lits):
    return ' '.join(map(str, lits)) + ' 0\n'


@lru_cache(maxsize=None)
def line_block(p):
    X = lambda mu, z: mu * p + z + 1
    out = []
    subs = colex(p, 5)
    for a in range(p):
        for b in range(p):
            pts = [X(mu, (a * mu + b) % p) for mu in range(p)]
            out.append(cl(pts))
            out.extend(cl([-pts[m] for m in s]) for s in subs)
    return ''.join(out), len(out)


@lru_cache(maxsize=None)
def column_block(p, mu, c):
    X = lambda z: mu * p + z + 1
    out = []
    if c + 1 <= p:
        out.extend(cl([-X(z) for z in s]) for s in colex(p, c + 1))
    if c >= 1:
        out.extend(cl([X(z) for z in s]) for s in colex(p, p + 1 - c))
    return ''.join(out), len(out)


def slopes(w):
    return [] if w == '-' else [int(m) for m in w.split(',')]


def item(p, k, s, ty, M, T, B2, B3, t, Z):
    """column sizes, fixed and forbidden points of the item; asserts that the row is an item of case (k, s)"""
    v1, v2, v3 = map(int, ty.split(','))
    M, T, B2, B3 = slopes(M), slopes(T), slopes(B2), slopes(B3)
    t = int(t); Z = [int(z) for z in Z.split(',')]
    assert sorted(M + T + B2 + B3) == list(range(2, p)), 'pencil is not a partition of the slopes 2..p-1'
    assert len(M) == k - 2 and len(T) == v1 - 1 and len(B2) == v2 and len(B3) == v3, 'pencil does not match k and type'
    assert v1 >= 1 and v1 + v2 + v3 + k == p + 1 and v2 + 2 * v3 == s - 1 - 3 * k, 'type does not match (k, s)'
    assert 2 <= t <= p - 1, 't'
    assert len(Z) == 3 and Z == sorted(set(Z)) and all(1 <= z <= p - 1 for z in Z), 'Z'
    c = [None] * p
    for mu in [0, 1] + M: c[mu] = 3
    for mu in T: c[mu] = 0
    for mu in B2: c[mu] = 1
    for mu in B3: c[mu] = 2
    assert 1 + sum(c) == s
    fix = [(0, 0), (0, 1), (0, t)] + [(1, z) for z in Z]
    forb = [(mu, 0) for mu in range(1, p)]
    return c, fix, forb


def build(p, k, s, ty, M, T, B2, B3, t, Z):
    """the canonical direct CNF as a string"""
    c, fix, forb = item(p, k, s, ty, M, T, B2, B3, t, Z)
    X = lambda mu, z: mu * p + z + 1
    pairs = lambda L: ','.join(f'{a}:{b}' for a, b in L) or '-'
    body = [cl([X(*P)]) for P in fix] + [cl([-X(*P)]) for P in forb]
    n = len(body)
    lb, ln = line_block(p); n += ln
    cols = [column_block(p, mu, c[mu]) for mu in range(p)]; n += sum(m for _, m in cols)
    head = f"c xccl-item p={p} c={','.join(map(str, c))} fix={pairs(fix)} forb={pairs(forb)}\np cnf {p * p} {n}\n"
    return head + ''.join(body) + lb + ''.join(b for b, _ in cols)


def sha16(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def rows(k, s):
    """the rows of compute/allt4q/mkcaseq.py k s as lists of strings"""
    out = subprocess.run([sys.executable, os.path.join(D, '..', 'allt4q', 'mkcaseq.py'), str(k), str(s)],
                         capture_output=True, text=True, check=True).stdout
    return [l.split('\t') for l in out.split('\n') if l]


def main(a):
    sha = '--sha' in a; a = [x for x in a if x != '--sha']
    p = 13
    if a and a[0] == '--p': p = int(a[1]); a = a[2:]
    if a and a[0] == '--idx':
        k, s, i = int(a[1]), int(a[2]), int(a[3])
        r = rows(k, s)[i]; assert int(r[0]) == i
        args = r[1:]
    else:
        k, s = int(a[0]), int(a[1]); args = a[2:]
    assert len(args) == 7, __doc__
    text = build(p, k, s, *args)
    sys.stdout.write(sha16(text) + '\n' if sha else text)


if __name__ == '__main__':
    main(sys.argv[1:])
