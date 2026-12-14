"""Existence of H_{s,t}^{(e)}-invariant (1..C)-sets (CP-SAT, one worker) and generic-line moments
of the solutions found.  Usage: python3 torus_window.py q C tlimit s,t,e [s,t,e ...]
INFEASIBLE verdicts are uncertified; UNKNOWN carries no information.
"""
import sys, time
import numpy as np
from ortools.sat.python import cp_model
from ff import Field
from torus_orbits import TorusOrbits, width, tame_reps


def solve(F, s, t, e, C, tlimit):
    T = TorusOrbits(F, s, t, e)
    rows, ngen = T.rows()
    osize = T.orbit_sizes()
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(T.npo)]
    seen = set()
    for u, c in rows:
        key = (tuple(u), tuple(c))
        if key in seen:
            continue
        seen.add(key)
        expr = sum(int(ci) * x[int(ui)] for ui, ci in zip(u, c))
        m.Add(expr >= 1)
        m.Add(expr <= C)
    sv = cp_model.CpSolver()
    sv.parameters.num_workers = 1
    sv.parameters.max_time_in_seconds = tlimit
    st = sv.Solve(m)
    name = sv.StatusName(st)
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = np.array([sv.Value(v) for v in x])
    return T, rows, ngen, osize, name, sol


def moments(rows, ngen, sol, jmax=5):
    loads = np.array([int(np.dot(c, sol[u])) for u, c in rows[:ngen]])
    out = []
    for j in range(1, jmax + 1):
        ff = np.ones_like(loads, dtype=float)
        for i in range(j):
            ff = ff * (loads - i)
        out.append(ff.mean())
    hist = np.bincount(loads)
    return out, hist


if __name__ == "__main__":
    q, C, tlimit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    F = Field(q)
    for spec in sys.argv[4:]:
        s, t, e = map(int, spec.split(","))
        if F.n % e:
            continue
        t0 = time.time()
        T, rows, ngen, osize, name, sol = solve(F, s, t, e, C, tlimit)
        w = width(F.n, s, t)
        tr = tame_reps(F.n, s, t, F.p, 12)
        line = f"q={q} C={C} (s,t,e)=({s},{t},{e}) |H|={F.n//e} width={w[0]} tame_reps(t<=12)={tr} orbits={T.npo} status={name}"
        if sol is not None:
            mom, hist = moments(rows, ngen, sol)
            size = int(np.dot(osize, sol))
            line += f" |S|={size} generic_hist={hist.tolist()} M1..M5={[round(v,3) for v in mom]} Poisson={[round(mom[0]**j,3) for j in range(1,6)]}"
        line += f" time={time.time()-t0:.1f}s"
        print(line, flush=True)
