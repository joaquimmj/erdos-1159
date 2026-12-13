"""Independent check of the q = 9 violation in BR-1: D(S_A(9)) plus an optimal augmentation is a 4-fold dual
blocking set of size 43 < (4 + 1/2)(9 + 1) = 45.  Re-solves the multicover with CP-SAT (different solver),
verifies coverage directly, and reports whether the result contains a full pencil (all 10 lines on a point)."""
import sys, numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, '.')
from plane import PG2, S_A
P = PG2(9); S = S_A(P); x = P.loads(S)
inc = P.inc.astype(int)
for name, W in [('D', np.where((x >= 2) & (x <= 3))[0]), ('U', np.where(x >= 2)[0])]:
    free = [L for L in range(P.N) if L not in set(W)]
    m = cp_model.CpModel(); y = {L: m.NewBoolVar(str(L)) for L in free}
    w = inc[W].sum(0)
    for X in range(P.N):
        if w[X] < 4: m.Add(sum(y[L] for L in free if inc[L, X]) >= 4 - int(w[X]))
    m.Minimize(sum(y.values()))
    sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.max_time_in_seconds = 60
    st = sol.Solve(m)
    A = [L for L in free if sol.Value(y[L])]
    B = list(W) + A; cov = inc[B].sum(0)
    full_pencil = [X for X in range(P.N) if cov[X] == 10]
    print(f"{name}: |W|={len(W)} tau={len(A)} status={sol.StatusName(st)} |W u A|={len(B)} min coverage={cov.min()} "
          f"(Ball prime formula (4.5)(10) = 45); points with full pencil inside W u A: {len(full_pencil)}; "
          f"coverage histogram {np.bincount(cov).tolist()}")
