"""Deepen (A): CP-SAT search in PG(2,3^r) for (1..C)-sets with many essential points of a smooth cubic.
Model (any set contains a minimal subset that keeps its essential points essential, W52 Lemma 0(c), so
minimality is not imposed):
   x_P in {0,1} (P in pool), 1 <= sum_{P in L} x_P <= C for every line L,
   t_{L,e} (e in E(F_q), L through e) => x_e = 1 and sum_{P in L} x_P <= 1,
   ess_e <= sum_L t_{L,e};   maximise sum_e ess_e.
pool = all points ('full') or gT u E(F_q) u (extra random points) ('pool').
Curves: SSbij  y^2 = x^3 - nu x  (nu non-square; (0:1:0) bijective centre),
        SSsq   y^2 = x^3 + a4 x + a6 with -a4 a square (j = 0, no bijective centre),
        ord    y^2 = x^3 + a2 x^2 + a4 x + a6, a2 != 0 (ordinary).
Usage: nice -n 19 python3 deepen_cpsat.py r mode C1,C2,.. TL [hint]   (prints one line per (curve, C))."""
import random
import sys
import time

import numpy as np
from ortools.sat.python import cp_model

from w54 import *

rng = random.Random(4242)


def curves(F):
    q = F.q
    sq = set(int(F.mul[x, x]) for x in range(1, q))
    nu = next(x for x in range(1, q) if x not in sq)
    out = [('SSbij', 0, int(F.neg[nu]), 0)]
    a4 = next(a for a in range(1, q) if int(F.neg[a]) in sq)
    out.append(('SSsq', 0, a4, 1))
    while True:
        a2, a4, a6 = rng.randrange(1, q), rng.randrange(q), rng.randrange(q)
        if weierstrass_smooth(F, a2, a4, a6):
            out.append(('ord', a2, a4, a6))
            break
    return out


def line_table(P, CO):
    """for every line index l: array of point indices on it."""
    return [P.lines_through(tuple(CO[l])) for l in range(P.N)]


def solve(P, CO, LT, E, pool, C, TL, hint=None):
    q = P.q
    m = cp_model.CpModel()
    pool = sorted(set(int(x) for x in pool))
    x = {i: m.NewBoolVar('x%d' % i) for i in pool}
    inpool = np.zeros(P.N, dtype=bool)
    inpool[pool] = True
    for l in range(P.N):
        pts = [int(i) for i in LT[l] if inpool[i]]
        if not pts:
            return None
        m.Add(sum(x[i] for i in pts) >= 1)
        if len(pts) > C:
            m.Add(sum(x[i] for i in pts) <= C)
    ess = []
    for e in E:
        e = int(e)
        if e not in x:
            continue
        ts = []
        for l in P.lines_through(tuple(CO[e])):
            pts = [int(i) for i in LT[int(l)] if inpool[i]]
            t = m.NewBoolVar('')
            m.AddImplication(t, x[e])
            m.Add(sum(x[i] for i in pts if i != e) == 0).OnlyEnforceIf(t)
            ts.append(t)
        es = m.NewBoolVar('')
        m.Add(es <= sum(ts))
        ess.append(es)
    m.Maximize(sum(ess))
    if hint is not None:
        hs = set(int(h) for h in hint)
        for i in pool:
            m.AddHint(x[i], int(i in hs))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = TL
    s.parameters.num_search_workers = 1
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return ('NOSOL' if st == cp_model.UNKNOWN else s.StatusName(st), None, None, None)
    S = [i for i in pool if s.Value(x[i])]
    return (s.StatusName(st), int(s.ObjectiveValue()), int(s.BestObjectiveBound()), S)


def main():
    r = int(sys.argv[1])
    mode = sys.argv[2]
    Cs = [int(c) for c in sys.argv[3].split(',')]
    TL = float(sys.argv[4])
    F = GF(3, r)
    q = F.q
    P0, T, nu = SA_family(F, 1)         # char-3 two-graph, a (1..4)-set
    P = PlaneQ(F)
    CO = all_coords(P)
    LT = line_table(P, CO)
    Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
    for name, a2, a4, a6 in curves(F):
        E = weierstrass_points(P, CO, a2, a4, a6)
        Es = set(int(e) for e in E)
        for C in Cs:
            t0 = time.time()
            best = None
            ntry = 1 if mode == 'full' else int(sys.argv[5]) if len(sys.argv) > 5 else 4
            for tr in range(ntry):
                # random image of the two-graph (as hint / pool)
                g = random_map(F, rng, (1, 0, 0), (1, 0, 0)) if tr else [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
                gT = apply_idx(P, CO, g, Tidx)
                if mode == 'full':
                    pool = range(P.N)
                else:
                    extra = rng.sample(range(P.N), q)
                    pool = set(int(v) for v in gT) | Es | set(extra)
                res = solve(P, CO, LT, E, pool, C, TL, hint=gT)
                if res is None:
                    continue
                if best is None or (res[1] is not None and (best[1] is None or res[1] > best[1])):
                    best = res
            st, val, bnd, S = best
            if S is not None:
                L = loads_idx(P, np.array(S), CO)
                # prune to a minimal set (essential E-points survive)
                Sm, Lm = prune(P, CO, S, L, sorted(S, key=lambda v: (v in Es, rng.random())))
                nE, nE1, kd = ess_profile(P, CO, Sm, Lm, Es)
                print('q=%d %-5s |E|=%d mode=%s C=%d: %s ess=%s bound=%s |S|=%d cap=%d | minimal |S|=%d cap %d essE=%d ex1=%d  [%.0fs]' % (
                    q, name, len(E), mode, C, st, val, bnd, len(S), L.max(), len(Sm), Lm.max(), nE, nE1, time.time() - t0))
            else:
                print('q=%d %-5s |E|=%d mode=%s C=%d: %s  [%.0fs]' % (q, name, len(E), mode, C, st, time.time() - t0))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
