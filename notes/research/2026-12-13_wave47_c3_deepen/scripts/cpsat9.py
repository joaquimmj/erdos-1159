"""CP-SAT version of the sat9.py model (same constraints), used as a fast pre-check; no certificate."""
import sys, time
from ortools.sat.python import cp_model
import plane, sat9


def solve(s, tl, extra=None, P=None, q=9):
    P = P or plane.PG2(plane.field(q))
    F, K = sat9.moments(s, q)
    m = cp_model.CpModel()
    X = [m.NewBoolVar(f'x{i}') for i in range(P.N)]
    d, t3, t4 = [], [], []
    for j, L in enumerate(P.lines):
        ld = sum(X[i] for i in L)
        m.Add(ld >= 1); m.Add(ld <= 4)
        b = [m.NewBoolVar('') for _ in range(4)]  # load = 1..4
        m.AddExactlyOne(b)
        m.Add(ld == sum((k + 1) * b[k] for k in range(4)))
        d.append(b[1] + b[2]); t3.append(b[2]); t4.append(b[3])
    m.Add(sum(X) == s)
    m.Add(sum(d) == F)
    m.Add(sum(t3) + 3 * sum(t4) == K)
    for Lc in ((0, 1, 0), (1, 0, 0), (1, 2, 0)):
        m.Add(sum(X[i] for i in P.lines[P.lidx[P.norm(Lc)]]) == 4)
    for v in ((0, 0, 1), (1, 0, 1), (1, 0, 0), (0, 1, 0)):
        m.Add(X[P.P(v)] == 1)
    if extra:
        extra(m, X, P)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
    t0 = time.time(); r = sv.Solve(m)
    S = [i for i in range(P.N) if sv.Value(X[i])] if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return sv.StatusName(r), time.time() - t0, S


if __name__ == '__main__':
    tl = float(sys.argv[1])
    for s in map(int, sys.argv[2:]):
        st, t, S = solve(s, tl)
        print(f'q=9 s={s} cpsat={st} t={t:.1f}s S={S}', flush=True)
