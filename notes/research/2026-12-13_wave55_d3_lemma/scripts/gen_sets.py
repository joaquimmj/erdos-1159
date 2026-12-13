"""Generate (1..4)-sets (every line meets S in 1..4 points) in PG(2,q) of prescribed size with CP-SAT,
several random seeds per size.  Output: out/sets_q{q}.txt, one set per line: 'q s seed : i1 i2 ...'
(point indices of plane.PG2(q)).  Usage: python3 gen_sets.py q smin smax nseeds timelimit"""
import sys, numpy as np
sys.path.insert(0, '.')
from plane import PG2
from ortools.sat.python import cp_model
q, smin, smax, ns, tl = map(int, sys.argv[1:6])
P = PG2(q)
out = open(f'../out/sets_q{q}.txt', 'a')
for s in range(smin, smax + 1):
    for seed in range(ns):
        m = cp_model.CpModel()
        x = [m.NewBoolVar('') for _ in range(P.N)]
        for L in range(P.N):
            pts = np.where(P.inc[L])[0]
            e = sum(x[i] for i in pts)
            m.Add(e >= 1); m.Add(e <= 4)
        m.Add(sum(x) == s)
        # random symmetry-free nudge: fix a random point in / out to diversify
        rng = np.random.default_rng(1000 * s + seed)
        m.AddHint(x[int(rng.integers(P.N))], 1)
        sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl
        sv.parameters.num_workers = 1; sv.parameters.random_seed = seed
        sv.parameters.randomize_search = True
        st = sv.Solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            S = [i for i in range(P.N) if sv.Value(x[i])]
            out.write(f"{q} {s} {seed} : {' '.join(map(str, S))}\n"); out.flush()
            print(q, s, seed, 'found', flush=True)
        else:
            print(q, s, seed, sv.StatusName(st), flush=True)
