"""CP-SAT version of the multi-centre relaxation of mc.py (same constraints, compact encoding):
integer loads n_L = sum x, per-point aggregates sum_{L in F_P} p(n_L) >= 0 with p(n_L) via element tables.
Used for speed; UNSAT verdicts are 'numerical' unless re-certified by mc.py + RoundingSat + VeriPB."""
import time
from fractions import Fraction
from ortools.sat.python import cp_model
from mc import POLYS, check
from plane import Plane


def build_cp(q, centres, prof="U2", d=1, other_prof=None, units_in=(), units_out=(), P=None, hint=None):
    if P is None:
        P = Plane(q)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(P.N)]
    n = [m.NewIntVar(0, q + 1, f"n{j}") for j in range(P.N)]
    for j in range(P.N):
        m.Add(n[j] == sum(x[i] for i in P.L[j]))
    exact = set()
    for c in centres:
        exact.update(P.through[c])
    for j in exact:
        m.Add(n[j] >= 1)
        m.Add(n[j] <= 4)

    def impose(c, allowed):
        if allowed == "free":
            return
        if allowed == "U2":
            allowed = [(0, (0, q + 1, 0, 0))]
        elif allowed == "U3":
            allowed = [(1, (0, 0, q + 1, 0))]
        f = [m.NewBoolVar("") for _ in allowed]
        m.AddExactlyOne(f)
        m.Add(x[c] == sum(pi[0] * v for pi, v in zip(allowed, f)))
        for k in range(1, 5):
            ind = []
            for j in P.through[c]:
                b = m.NewBoolVar("")
                m.Add(n[j] == k).OnlyEnforceIf(b)
                m.Add(n[j] != k).OnlyEnforceIf(b.Not())
                ind.append(b)
            m.Add(sum(ind) == sum(pi[1][k - 1] * v for pi, v in zip(allowed, f)))

    impose(centres[0], prof)
    if other_prof is not None:
        for c in centres[1:]:
            impose(c, other_prof)
    for i in units_in:
        m.Add(x[i] == 1)
    for i in units_out:
        m.Add(x[i] == 0)
    far = [j for j in range(P.N) if j not in exact]
    if d >= 4:
        for j in far:
            m.Add(n[j] >= 1)
            m.Add(n[j] <= 4)
    elif d >= 1:
        polys = POLYS[d]
        tabs = []
        for fn in polys:
            vals = [Fraction(fn(v)) for v in range(q + 2)]
            den = 1
            for v in vals:
                den = max(den, v.denominator)
            den = 6 if den > 1 else 1
            tabs.append([int(v * den) for v in vals])
        g = {}
        for j in far:
            for t, tab in enumerate(tabs):
                if d == 1:
                    continue
                gv = m.NewIntVar(min(tab), max(tab), "")
                m.AddElement(n[j], tab, gv)
                g[j, t] = gv
        for i in range(P.N):
            FP = [j for j in P.through[i] if j not in exact]
            if not FP:
                continue
            if d == 1:
                m.Add(sum(n[j] for j in FP) >= len(FP))
                m.Add(sum(n[j] for j in FP) <= 4 * len(FP))
            else:
                for t in range(len(tabs)):
                    m.Add(sum(g[j, t] for j in FP) >= 0)
    if hint is not None:
        for i in range(P.N):
            m.AddHint(x[i], hint[i])
    return m, x, P, exact, far


def solve_cp(q, centres, prof="U2", d=1, other_prof=None, units_in=(), units_out=(), timeout=60, P=None, seed=0):
    m, x, P, exact, far = build_cp(q, centres, prof, d, other_prof, units_in, units_out, P)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.max_time_in_seconds = timeout
    s.parameters.random_seed = seed
    t = time.time()
    st = s.Solve(m)
    res = {"q": q, "centres": list(centres), "d": d, "k": len(centres), "exact_lines": len(exact),
           "far_lines": len(far), "status": s.StatusName(st), "sec": round(time.time() - t, 2), "solver": "cpsat"}
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        xv = [int(s.Value(v)) for v in x]
        ok, info = check(P, xv, centres, prof, d, exact, far, other_prof, units_in, units_out)
        res["model_ok"] = ok
        res["info"] = info
        res["S"] = [i for i in range(P.N) if xv[i]]
    return res
