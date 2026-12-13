"""Exact SGcore for large sets: pure clause model (for each pair i,j on a line l:  -t_i v -t_j v OR_{k in l-ij} t_k),
decision 'exists SG-free T, |T| >= k', iterated upward from k = maxload+1.  1 worker."""
import sys, time
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from pg2 import lines_of_set, spectrum


def model(P, L, k):
    md = cp_model.CpModel(); n = len(P)
    t = [md.NewBoolVar("") for _ in range(n)]
    for l in L:
        for a in range(len(l)):
            for b in range(a + 1, len(l)):
                rest = [t[c] for c in l if c != l[a] and c != l[b]]
                md.AddBoolOr([t[l[a]].Not(), t[l[b]].Not()] + rest)
    md.Add(sum(t) >= k)
    return md, t


def exact(F, P, tl=60.0):
    L = list(lines_of_set(F, P).values())
    ml = max(len(l) for l in L)
    best, T, k, log = ml, None, ml + 1, []
    t0 = time.time()
    while True:
        md, t = model(P, L, k)
        sv = cp_model.CpSolver(); sv.parameters.num_workers = 1
        sv.parameters.max_time_in_seconds = max(1.0, tl - (time.time() - t0))
        st = sv.Solve(md)
        log.append((k, sv.StatusName(st), round(sv.WallTime(), 1)))
        if st == cp_model.INFEASIBLE:
            return dict(value=best, proven=True, maxload=ml, log=log, spec=spectrum(F, [P[i] for i in T]) if T else {ml: 1})
        if st != cp_model.FEASIBLE and st != cp_model.OPTIMAL:
            return dict(value=best, proven=False, maxload=ml, log=log, spec=spectrum(F, [P[i] for i in T]) if T else {ml: 1})
        T = [i for i in range(len(P)) if sv.Value(t[i])]
        best = len(T); k = best + 1
