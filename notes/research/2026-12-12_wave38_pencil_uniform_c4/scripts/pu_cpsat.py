"""CP-SAT (one worker) model of the pencil-restricted (1..C)-set problem, with the
implied mod-3 / pencil identities as redundant constraints.  Solver verdicts only
(no certificate); used to locate feasible cases and to cross-check SAT runs.
usage: pu_cpsat.py q C variant Oin time_s [s_lo s_hi]
"""
import sys
from ortools.sat.python import cp_model
from plane import Plane

q, C, variant, Oin, T = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), float(sys.argv[5])
P = Plane(q)
N = P.N
O = P.point((0, 1, 0))
linf = P.line_of((0, 0, 1))
x0 = P.line_of((1, 0, 0))
pencil = set(P.through[O])
m = cp_model.CpModel()
x = [m.NewBoolVar('x%d' % i) for i in range(N)]
m.Add(x[O] == int(Oin))
s = m.NewIntVar(0, N, 's')
m.Add(sum(x) == s)
if len(sys.argv) > 7:
    m.Add(s >= int(sys.argv[6]))
    m.Add(s <= int(sys.argv[7]))
n = []
for j, on in enumerate(P.L):
    lo, hi = 1, C
    if j in pencil:
        if variant == 'U3' or (variant == 'U3m1' and j != linf):
            lo, hi = 3, 3
        elif variant == 'U23':
            lo, hi = (3, 3) if j == x0 else (2, 3)
        elif variant == 'U34':
            lo, hi = 3, 4
        elif variant.startswith('Uk:'):
            lo = hi = int(variant[3:])
    v = m.NewIntVar(lo, min(hi, C), 'n%d' % j)
    m.Add(v == sum(x[i] for i in on))
    n.append(v)
# redundant: pencil identity sum_{L through P} n_L = s + q x_P
for i in range(N):
    m.Add(sum(n[j] for j in P.through[i]) == s + q * x[i])
import os
if os.environ.get('FROB'):
    # positive-control mode: Frobenius-invariant sets, no symmetry breaking
    def fr(a):
        r = 1
        for _ in range(P.F.p):
            r = P.F.mul[r][a]
        return r
    for i, v in enumerate(P.pts):
        m.Add(x[i] == x[P.point(tuple(fr(c) for c in v))])
else:
    for (a, b) in [(0, 0), (0, 1), (1, 0)]:
        m.Add(x[P.point((a, b, 1))] == 1)
sol = cp_model.CpSolver()
sol.parameters.max_time_in_seconds = T
sol.parameters.num_workers = 1
r = sol.Solve(m)
print('q=%d C=%d %s Oin=%d status=%s time=%.1f' % (q, C, variant, Oin, sol.StatusName(r), sol.WallTime()))
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    S = [i for i in range(N) if sol.Value(x[i])]
    loads = [sum(1 for i in on if sol.Value(x[i])) for on in P.L]
    assert min(loads) >= 1 and max(loads) <= C
    from collections import Counter
    print('|S|=%d t=%s pencil=%s' % (len(S), dict(sorted(Counter(loads).items())),
                                    dict(Counter(loads[j] for j in pencil))))
    print('S=', [P.pts[i] for i in S])
