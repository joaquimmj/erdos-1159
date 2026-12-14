"""Exact SAT test: is there a (1..4)-set S of PG(2,p) containing the whole smooth cubic
E: y^2 = x^3 + a x + b (affine points plus (0:1:0))?  Variables are the points off E.
Solver verdicts only (no proof certificate kept).  If SAT, the model is re-verified
line by line and written out.

usage: python3 sat_cubic.py p a b timeout_s [--out FILE]
"""
import sys, time, threading
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from gridlib import plane
from anneal import cubic_points
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver


def build(p, a, b):
    pts, idx, P, inc, lp, pl = plane(p)
    N = len(pts)
    F = set(cubic_points(p, a, b, idx))
    var = {}
    pool = IDPool()
    for x in range(N):
        if x not in F:
            var[x] = pool.id(('x', x))
    cnf = CNF()
    for l in range(N):
        on = [x for x in lp[l]]
        f = sum(1 for x in on if x in F)
        lits = [var[x] for x in on if x not in F]
        if f > 4:
            return None, None, None, pts, F
        if f == 0:
            cnf.append(lits)
        ub = 4 - f
        if ub < len(lits):
            enc = CardEnc.atmost(lits=lits, bound=ub, vpool=pool, encoding=EncType.seqcounter)
            cnf.extend(enc.clauses)
    return cnf, var, pool, pts, F


def main():
    p, a, b, tl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None
    disc = (4 * a ** 3 + 27 * b * b) % p
    if disc == 0:
        print(p, a, b, 'singular'); return
    cnf, var, pool, pts, F = build(p, a, b)
    if cnf is None:
        print(p, a, b, 'line with >4 cubic points (impossible for a cubic)'); return
    t = time.time()
    with Solver(name='cadical153', bootstrap_with=cnf.clauses) as s:
        timer = threading.Timer(tl, lambda: s.interrupt())
        timer.start()
        r = s.solve_limited(expect_interrupt=True)
        timer.cancel()
        dt = time.time() - t
        verdict = {True: 'SAT', False: 'UNSAT', None: 'UNKNOWN'}[r]
        print(p, a, b, '|E|=%d' % len(F), verdict, 'secs=%.1f' % dt, flush=True)
        if r:
            model = set(l for l in s.get_model() if l > 0)
            S = sorted(F | {x for x, v in var.items() if v in model})
            # independent verification
            pp, idx, P, inc, lp, pl = plane(p)
            loads = inc[:, S].sum(1)
            assert loads.min() >= 1 and loads.max() <= 4
            print('verified (1..4)-set, |S| =', len(S), 'residual', len(S) - len(F))
            if out:
                with open(out, 'w') as fh:
                    fh.write(f'# PG(2,{p}) (1..4)-set containing E: y^2=x^3+{a}x+{b}; first {len(F)} lines = E\n')
                    for x in sorted(F) + [x for x in S if x not in F]:
                        fh.write(' '.join(map(str, pts[x])) + '\n')


if __name__ == '__main__':
    main()
