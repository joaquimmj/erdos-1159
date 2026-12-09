#!/usr/bin/env python3
"""buildr: copy of build() of compute/n4h/cnf4.py (diff it: only the signature, the docstring and the |S cap l| count change).
Lean frame of Lemma T with |S minus l| = na (= 22), V in S, and nqlo..nqhi further points of l in S, so one CNF covers
|S| = 23 + nqlo .. 23 + nqhi at once (2..3: s = 25 and 26)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../n4h'))
from cnf4 import spec_units
from gen_cube import CNF

def buildr(p, na, spec, qset, nqlo, nqhi, v4lo=None, v4hi=None, tmin=None, bth=None, nb=None, allowed=None, inf_forbid=(), lean=False):
    """= cnf4.build with |S minus l| = na fixed and nqlo <= #(slope points of qset in S) <= nqhi (only the end differs)."""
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
    ga = cnf.counter([A(a, b) for a in range(p) for b in range(p)], na + 1); cnf.add([ga[na - 1]]); cnf.add([-ga[na]])
    if qset:
        gq = cnf.counter([qv[m] for m in qset], nqhi + 1)
        if nqlo: cnf.add([gq[nqlo - 1]])
        cnf.add([-gq[nqhi]])
    else: assert nqhi == 0
    cnf.G = G
    return cnf, qv, lit
