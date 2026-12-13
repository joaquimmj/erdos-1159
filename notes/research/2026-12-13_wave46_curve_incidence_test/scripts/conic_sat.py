"""Do (1..C)-sets of PG(2,p) containing a whole irreducible conic (or a whole cuspidal
cubic y z^2 = x^3) exist?  CP-SAT feasibility, 1 worker, short time limit.
A SAT answer is a certificate (verified by line loads); UNKNOWN/INFEASIBLE are solver verdicts only.
Writes out/conic_sat.txt"""
import os
import sys
import time
import numpy as np
from ortools.sat.python import cp_model
from common import GF, all_points, dot, line_loads, HERE

OUT = os.path.join(HERE, '..', 'out', 'conic_sat.txt')


def curve_points(F, kind):
    p = F.q
    if kind == 'conic':     # yz = x^2
        pts = [(x, x * x % p, 1) for x in range(p)] + [(0, 1, 0)]
    else:                   # cuspidal cubic y z^2 = x^3
        pts = [(x, x ** 3 % p, 1) for x in range(p)] + [(0, 1, 0)]
    return set(F.norm(v) for v in pts)


def solve(p, C, kind, tlim):
    F = GF(p)
    P = all_points(F)
    L = all_points(F)
    inc = dot(F, L, P) == 0
    E = curve_points(F, kind)
    fixed = np.array([tuple(int(t) for t in v) in E for v in P])
    m = cp_model.CpModel()
    x = [None if fixed[i] else m.NewBoolVar('x%d' % i) for i in range(len(P))]
    for j in range(len(L)):
        idx = np.nonzero(inc[j])[0]
        c0 = int(fixed[idx].sum())
        vs = [x[i] for i in idx if x[i] is not None]
        m.Add(sum(vs) >= 1 - c0)
        m.Add(sum(vs) <= C - c0)
    # look for small sets: minimise is costly; ask for size <= bound instead (window centre side)
    sol = cp_model.CpSolver()
    sol.parameters.num_workers = 1
    sol.parameters.max_time_in_seconds = tlim
    sol.parameters.random_seed = 1
    t = time.time()
    st = sol.Solve(m)
    res = sol.StatusName(st)
    size = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = np.array([P[i] for i in range(len(P)) if fixed[i] or sol.Value(x[i])])
        ld = line_loads(F, S)
        assert ld.min() >= 1 and ld.max() <= C
        size = len(S)
    return res, size, round(time.time() - t, 1)


def main():
    tlim = float(sys.argv[1]) if len(sys.argv) > 1 else 20
    with open(OUT, 'w') as f:
        for kind in ('conic', 'cubic'):
            for p in (13, 17, 19, 23, 29, 31, 37, 43):
                for C in (5, 6, 7):
                    res, size, sec = solve(p, C, kind, tlim)
                    line = '%s p=%d C=%d: %s size=%s t=%ss' % (kind, p, C, res, size, sec)
                    print(line, flush=True)
                    f.write(line + '\n')
                    f.flush()
                    if res in ('OPTIMAL', 'FEASIBLE'):
                        break


if __name__ == '__main__':
    main()
