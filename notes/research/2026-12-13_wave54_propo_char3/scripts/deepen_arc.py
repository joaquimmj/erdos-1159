"""Arc variant of the C = 6 transversal (odd r): E: y^2 = x^3 + x, A = {P in E(F_q) affine, P != (0,0) :
x(P) a non-square} (2-descent coset; checked below to be an arc, i.e. no 3 collinear).  Greedy transversal:
for each tangent image gM (random order) take its E-point if it is in A and fits the caps, else a fitting
fallback point (up to K random points of gM); report yield = #E-points used.
Usage: nice -n 19 python3 deepen_arc.py r C K NG"""
import random
import sys
import time

import numpy as np

from w54 import *
from deepen_transversal2 import setup

rng = random.Random(11)
r, C, K, NG = [int(a) for a in sys.argv[1:5]]
F, P, CO, Tidx, E = setup(r)
q = F.q
Es = set(int(e) for e in E)
sq = set(int(F.mul[x, x]) for x in range(1, q))
A = [int(e) for e in E if CO[e][0] == 1 and CO[e][1] != 0 and int(CO[e][1]) not in sq]
LA = loads_idx(P, np.array(A), CO)
print('q=%d |E|=%d |A|=%d, max line load of A = %d (arc iff <= 2)' % (q, len(E), len(A), LA.max()))
As = set(A)
L = loads_idx(P, Tidx, CO)
t = int(P.index(P.normv(np.array([(1, 1, 1)])))[0])
tans = tangent_lines(P, L, CO, t)
sec = [int(next(x for x in P.lines_through(tuple(CO[M])) if x != t)) for M in tans]
O = int(P.index(P.normv(np.array([(0, 1, 0)])))[0])
Ofix = set(int(l) for l in P.lines_through(tuple(CO[O])))
for gi in range(NG):
    t0 = time.time()
    g = random_map(F, rng, tuple(int(c) for c in CO[t]), tuple(int(c) for c in CO[O]))
    gT = apply_idx(P, CO, g, Tidx)
    gTs = set(int(x) for x in gT) - {O}
    cur = loads_idx(P, np.array(sorted(gTs)), CO)
    img = apply_idx(P, CO, g, sec)
    J = cross_index(P, np.repeat(CO[O][None, :], len(img), axis=0), CO[img])
    lines = [int(j) for j in J]
    rng.shuffle(lines)
    D, y, inA, fail = [], 0, 0, 0
    for j in lines:
        pts = [int(x) for x in P.lines_through(tuple(CO[j])) if int(x) != O]
        e = [x for x in pts if x in Es][0]
        inA += e in As
        cands = ([e] if e in As else []) + rng.sample([x for x in pts if x not in Es], K)
        ok = None
        for x in cands:
            ls = [int(l) for l in P.lines_through(tuple(CO[x])) if int(l) not in Ofix]
            if all(cur[l] + 1 <= C for l in ls):
                ok = x
                break
        if ok is None:
            fail += 1
            continue
        D.append(ok)
        y += ok in Es
        for l in P.lines_through(tuple(CO[ok])):
            if int(l) not in Ofix:
                cur[int(l)] += 1
    if fail == 0:
        S = np.array(sorted(gTs | set(D)))
        L2 = loads_idx(P, S, CO)
        assert L2.min() >= 1 and L2.max() <= C
        nE, nE1, kd = ess_profile(P, CO, set(int(x) for x in S), L2, Es)
        print('  g%d: k=%d, e_M in A: %d; greedy: valid (1..%d)-set, yield %d (%.3fq), ess E-points %d [%.0fs]' % (
            gi, len(lines), inA, L2.max(), y, y / q, nE, time.time() - t0))
    else:
        print('  g%d: k=%d, e_M in A: %d; greedy failed on %d lines (no fitting point among K=%d); partial yield %d'
              ' [%.0fs]' % (gi, len(lines), inA, fail, K, y, time.time() - t0))
    sys.stdout.flush()
