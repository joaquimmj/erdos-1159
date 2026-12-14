"""SGcore(S) = max |T|, T subset S, no line meeting T in exactly 2 points.  CP-SAT, 1 worker.
Usage as module: core(F, P, tl) -> dict(n, value, bound, status, T, spectrum_of_T)."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from pg2 import lines_of_set, spectrum


def core(F, P, tl=30.0, hint=None, lb=0):
    L = [l for l in lines_of_set(F, P).values() if len(l) >= 2]
    n = len(P)
    md = cp_model.CpModel()
    t = [md.NewBoolVar(f"t{i}") for i in range(n)]
    for l in L:
        s = sum(t[i] for i in l)
        if len(l) == 2:
            md.AddBoolOr([t[l[0]].Not(), t[l[1]].Not()])
            continue
        b = md.NewBoolVar("")
        md.Add(s <= 1).OnlyEnforceIf(b.Not())
        md.Add(s >= 3).OnlyEnforceIf(b)
    md.Add(sum(t) >= lb)
    if hint is not None:
        for i in range(n):
            md.AddHint(t[i], i in hint)
    md.Maximize(sum(t))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 1
    st = sv.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        T = [i for i in range(n) if sv.Value(t[i])]
        spec = spectrum(F, [P[i] for i in T]) if len(T) >= 2 else {}
        return dict(n=n, value=len(T), bound=int(sv.BestObjectiveBound()), status=sv.StatusName(st), T=T, spec=spec)
    return dict(n=n, value=None, bound=int(sv.BestObjectiveBound()), status=sv.StatusName(st), T=[], spec={})


def maxload(F, P):
    return max(len(l) for l in lines_of_set(F, P).values())
