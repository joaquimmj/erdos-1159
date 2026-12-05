#!/usr/bin/env python3
"""CNF for a cap-4 set S of PG(2,p) in the frame of a line l (= line at infinity) with V = (0,1,0) in S.
Affine point (a,b) -> var a*p+b+1; slope-m point (1,m,0) -> a var only if m in qset; V is always in S.
Constraints (Config fields):
  spec {m: [n_0..n_{p-1}]}: m not in S, line y = m x + c meets S in exactly n_c points;
  qset, nq: exactly nq slope points of qset are in S (the others of l are not), |S| = s;
  every line meets S in 1..4 points;
  S-point: v4 in [v4lo, v4hi], v1 >= tmin; exactly nb S-points have v1 < bth (if nb is not None);
  outside point (affine or at infinity): (v3, v4) in allowed; outside slope point not in spec: (v3,v4) not in inf_forbid.
6-24-36 use (case q=13, k=6, s=24, t4=36; justification in README): see c624(T, R)."""
import sys, os
REPO = os.environ.get('REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))); sys.path.insert(0, os.path.join(REPO, 'src'))
from gen_cube import CNF

def build(p, s, spec, qset, nq, v4lo=None, v4hi=None, tmin=None, bth=None, nb=None, allowed=None, inf_forbid=(), lean=False):
    """lean=True: no point-type constraints (only lines 1..4, spec, |S| = s, nq)."""
    cnf = CNF(p * p); TRUE = cnf.new(); cnf.add([TRUE])
    A = lambda a, b: a * p + b + 1
    qv = {m: cnf.new() for m in qset}
    lit = {}  # point key -> literal or None (= not in S)
    for a in range(p):
        for b in range(p): lit[('A', a, b)] = A(a, b)
    for m in range(p): lit[('I', m)] = qv.get(m)
    lit[('V',)] = TRUE
    lines = []  # (name, [point keys])
    for m in range(p):
        for c in range(p): lines.append((('L', m, c), [('A', a, (m * a + c) % p) for a in range(p)] + [('I', m)]))
    for c in range(p): lines.append((('X', c), [('A', c, b) for b in range(p)] + [('V',)]))
    lines.append((('l',), [('I', m) for m in range(p)] + [('V',)]))
    through = {k: [] for k in lit}; G = {}; Z1 = {}; Z3 = {}; Z4 = {}
    for name, pts in lines:
        for k in pts: through[k].append(name)
        ls = [lit[k] for k in pts if lit[k] is not None]
        g = cnf.counter(ls, 5); cnf.add([g[0]]); cnf.add([-g[4]]); G[name] = g
        Z1[name] = -g[1]; Z4[name] = g[3]
        z = cnf.new(); cnf.add([-z, g[2]]); cnf.add([-z, -g[3]]); cnf.add([z, -g[2], g[3]]); Z3[name] = z
    for m, ns in spec.items():
        assert m not in qset
        if ns is None: continue   # counts added later by spec_units (run4.py)
        for c, n in enumerate(ns):
            g = G[('L', m, c)]
            if n >= 1: cnf.add([g[n - 1]])
            if n <= 4: cnf.add([-g[n]])
    allowed = set(allowed or ()); KK = 8
    bl = []
    for k, x in (() if lean else lit.items()):
        assert len(through[k]) == p + 1
        c4 = cnf.counter([Z4[n] for n in through[k]], KK); c3 = cnf.counter([Z3[n] for n in through[k]], KK)
        c1 = cnf.counter([Z1[n] for n in through[k]], KK)
        if x is not None:  # can be in S
            if v4lo > 0: cnf.add([-x, c4[v4lo - 1]])
            cnf.add([-x, -c4[v4hi]])
            if tmin > 0: cnf.add([-x, c1[tmin - 1]])
            if nb is not None:
                d = cnf.new(); cnf.add([-d, x]); cnf.add([-d, -c1[bth - 1]]); cnf.add([d, -x, c1[bth - 1]]); bl.append(d)
        if x != TRUE:  # can be outside
            out = [] if x is None else [x]
            forb = set(inf_forbid) if (k[0] == 'I' and k[1] not in spec) else set()
            assert max(i for i, j in allowed) < KK and max(j for i, j in allowed) < KK
            cnf.add(out + [-c3[KK - 1]]); cnf.add(out + [-c4[KK - 1]])
            for i in range(KK):
                for j in range(KK):
                    if (i, j) in allowed and (i, j) not in forb: continue
                    cl = list(out)
                    if i: cl.append(-c3[i - 1])
                    cl.append(c3[i]); 
                    if j: cl.append(-c4[j - 1])
                    cl.append(c4[j]); cnf.add(cl)
    if nb is not None and not lean:
        gb = cnf.counter(bl, nb + 1)
        if nb: cnf.add([gb[nb - 1]])
        cnf.add([-gb[nb]])
    na = s - 1 - nq
    ga = cnf.counter([A(a, b) for a in range(p) for b in range(p)], na + 1); cnf.add([ga[na - 1]]); cnf.add([-ga[na]])
    if qset:
        gq = cnf.counter([qv[m] for m in qset], nq + 1)
        if nq: cnf.add([gq[nq - 1]])
        cnf.add([-gq[nq]])
    else: assert nq == 0
    cnf.G = G
    return cnf, qv, lit

def spec_units(G, m, ns):
    u = []
    for c, n in enumerate(ns):
        g = G[('L', m, c)]
        if n >= 1: u.append([g[n - 1]])
        if n <= 4: u.append([-g[n]])
    return u

ALLOWED624 = {(2, 0), (3, 0), (4, 0), (0, 2), (5, 0), (1, 2), (2, 2), (0, 3)}   # (v3,v4) of the outside types of the 6 survivors
def c624(T, R, p=13):
    spec = {m: [4 if c in r else 1 for c in range(p)] for m, r in zip(T, R)}
    qset = [m for m in range(p) if m not in T]
    return build(p, 24, spec, qset, 1, 6, 6, 4, 5, 3, ALLOWED624, inf_forbid={(0, 3)})

def lean624(T, R, p=13):   # Theorem T4 instance: only cap-4, |S| = 24, l = {V, one slope point not in T}, T triple
    spec = {m: [4 if c in r else 1 for c in range(p)] for m, r in zip(T, R)}
    return build(p, 24, spec, [m for m in range(p) if m not in T], 1, lean=True)

def dimacs(cnf, comment=''):
    return f'c {comment}\np cnf {cnf.n} {len(cnf.cl)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl)

if __name__ == '__main__':   # usage: cnf4.py 'CAND T=.. R=..' > f.cnf
    f = sys.argv[1].split()[-2:]  # add --lean for the type-free CNF
    T = list(map(int, f[0][2:].split(','))); R = [set(map(int, r.split(','))) for r in f[1][2:].split('/')]
    cnf, _, _ = (lean624 if '--lean' in sys.argv else c624)(T, R); sys.stdout.write(dimacs(cnf, ' '.join(f)))
