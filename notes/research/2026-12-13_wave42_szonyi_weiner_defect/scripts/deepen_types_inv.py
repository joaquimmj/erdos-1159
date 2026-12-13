"""Collinear chain type cBBB1 (centres (1,0,0),(0,1,0),(1,1,0); the only other point of m: z=0 in S is
D = (a,1,0)) with the extra hypothesis, read off the q = 9 witnesses, that T = S - m is invariant under
translation by w = (a,1) (an order-3 additive subgroup in direction D).  CP-SAT, one worker.
Usage: python3 deepen_types_inv.py q TIME a [a ...]   -> ../data/deepen_types.jsonl
"""
import sys, json, time
from ortools.sat.python import cp_model
import pg
from deepen_types import OUT

if __name__ == '__main__':
    q = int(sys.argv[1]); tl = float(sys.argv[2]); P = pg.PG2(q); F = P.F
    for a in map(int, sys.argv[3:]):
        C = [P.index(v) for v in ((1, 0, 0), (0, 1, 0), (1, 1, 0))]; D = P.index((a, 1, 0))
        if D in C: continue
        m = cp_model.CpModel(); X = [m.NewBoolVar(f'x{i}') for i in range(P.N)]
        for c in C: m.Add(X[c] == 0)
        m.Add(X[P.index((0, 0, 1))] == 1)
        for j, L in enumerate(P.lines):
            Ls = set(int(i) for i in L); on = [c for c in C if c in Ls]; ex = sum(X[i] for i in Ls)
            if not on:
                b = m.NewBoolVar(''); m.Add(ex == 1 + 3 * b)
            elif len(on) == 1: m.Add(ex == 2)
            else: m.Add(ex == 1)
        m.Add(X[D] == 1); m.Add(sum(X) == 2 * q + 1)
        for x in range(q):
            for y in range(q):
                i = P.index((x, y, 1)); i2 = P.index((int(F.add[x, a]), int(F.add[y, 1]), 1))
                m.Add(X[i] == X[i2])
        sol = cp_model.CpSolver(); sol.parameters.num_search_workers = 1; sol.parameters.max_time_in_seconds = tl
        t0 = time.time(); st = sol.Solve(m)
        rec = dict(q=q, type='cBBB1+inv', a=a, s=2 * q + 1, status=sol.StatusName(st), time=round(time.time() - t0, 1), limit=tl)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            S = [i for i in range(P.N) if sol.Value(X[i])]; x = P.loads(S)
            assert x.min() >= 1 and x.max() <= 4
            rec['points'] = [list(P.pts[i]) for i in S]
        print(json.dumps({k: v for k, v in rec.items() if k != 'points'}), flush=True)
        with open(OUT, 'a') as f: f.write(json.dumps(rec) + '\n')
