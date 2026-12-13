"""Strengthened CP-SAT model of R(q, centres, U2, d) (wave 48 relaxation, same feasible set in x).
Added redundant (valid) constraints on top of mc_cp.build_cp:
  * value indicators b[L][v] (exactly one per line), n_L = sum v b[L][v];
  * per-point incidence identity  sum_{L through P} n_L = s + q x_P  (s = 2q + 2 for U2);
  * global pair identity          sum_L C(n_L, 2) = C(s, 2);
  * global moment cut             sum_L n_L^2 over the far lines expressed through the indicators;
  * centre-line-pair level-2 products as table constraints are implicit (exact lines carry 1..4 domains).
Tier d per-point aggregates are written linearly in the indicators.
Optional cube: prescribe the pencil profile at a second centre (cube-and-conquer)."""
import sys
import json
import time
from fractions import Fraction
from math import comb
from ortools.sat.python import cp_model
from mc import POLYS, check
from plane import Plane


def build(q, centres, d=2, units_in=(), units_out=(), P=None, cube=None, s=None):
    P = P or Plane(q)
    s = s if s is not None else 2 * q + 2
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(P.N)]
    exact = set()
    for c in centres:
        exact.update(P.through[c])
    far = [j for j in range(P.N) if j not in exact]
    dom = {j: (range(1, 5) if j in exact else range(0, q + 2)) for j in range(P.N)}
    b = {}
    n = []
    for j in range(P.N):
        bj = {v: m.NewBoolVar("") for v in dom[j]}
        b[j] = bj
        m.AddExactlyOne(bj.values())
        nj = m.NewIntVar(min(dom[j]), max(dom[j]), f"n{j}")
        m.Add(nj == sum(v * bv for v, bv in bj.items()))
        m.Add(nj == sum(x[i] for i in P.L[j]))
        n.append(nj)
    O = centres[0]
    m.Add(x[O] == 0)
    for j in P.through[O]:
        m.Add(n[j] == 2)
    for i in units_in:
        m.Add(x[i] == 1)
    for i in units_out:
        m.Add(x[i] == 0)
    # redundant identities
    m.Add(sum(x) == s)
    for i in range(P.N):
        m.Add(sum(n[j] for j in P.through[i]) == s + q * x[i])
    m.Add(sum(comb(v, 2) * bv for j in range(P.N) for v, bv in b[j].items()) == comb(s, 2))
    # tier d
    if d >= 1:
        tabs = []
        for fn in POLYS[d]:
            vals = [Fraction(fn(v)) for v in range(q + 2)]
            den = 6 if any(v.denominator > 1 for v in vals) else 1
            tabs.append([int(v * den) for v in vals])
        for i in range(P.N):
            FP = [j for j in P.through[i] if j in far]
            if not FP:
                continue
            for tab in tabs:
                m.Add(sum(tab[v] * bv for j in FP for v, bv in b[j].items()) >= 0)
    if cube is not None:
        c, (sig, a) = cube
        m.Add(x[c] == sig)
        for k in range(1, 5):
            m.Add(sum(b[j][k] for j in P.through[c]) == a[k - 1])
    return m, x, P, exact, far


def run(q, centres, d, units_in=(), timeout=600, workers=1, cube=None, seed=0, log=False):
    m, x, P, exact, far = build(q, centres, d, units_in, cube=cube)
    so = cp_model.CpSolver()
    so.parameters.num_workers = workers
    so.parameters.max_time_in_seconds = timeout
    so.parameters.random_seed = seed
    so.parameters.log_search_progress = log
    t = time.time()
    st = so.Solve(m)
    r = {"q": q, "centres": centres, "d": d, "k": len(centres), "units": list(units_in), "cube": cube,
         "status": so.StatusName(st), "sec": round(time.time() - t, 1), "workers": workers}
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        xv = [int(so.Value(v)) for v in x]
        ok, info = check(P, xv, centres, "U2", d, exact, far, None, units_in, ())
        r["model_ok"], r["info"], r["S"] = ok, info, [i for i in range(P.N) if xv[i]]
    return r


if __name__ == "__main__":
    q, kind, d, to = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
    w = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    P = Plane(q)
    O, A, B = P.idx[(0, 1, 0)], P.idx[(0, 0, 1)], P.idx[(1, 0, 0)]
    if kind == "k2":
        C, u = [O, A], [P.idx[(1, 0, 1)], P.idx[(1, 1, 1)]]
    elif kind == "k3":
        C, u = [O, A, B], [P.idx[(1, 1, 1)]]
    elif kind == "k1":
        C, u = [O], [P.idx[(0, 0, 1)], P.idx[(0, 1, 1)], P.idx[(1, 0, 1)]]
    print(json.dumps(run(q, C, d, u, to, w)), flush=True)
