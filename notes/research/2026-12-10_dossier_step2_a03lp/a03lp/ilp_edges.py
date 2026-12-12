"""Integer version of LP2 (x,y integer, t integer fixed) scanning in from the window edges.
Integer-feasible points are verified exactly; integer-infeasibility is HiGHS branch&bound (numerical, NOT certified)."""
import sys, time
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import *
from scipy.optimize import milp, LinearConstraint, Bounds
def ilp_s(q, s, tl=60):
    D = -(s * s - (4 * q + 5) * s + 4 * (q * q + q + 1)) // 2
    cands = [t_from(q, s, t2) for t2 in range(D + 1)]
    cands = [t for t in cands if all(v.denominator == 1 and v >= 0 for v in t)]
    unk = 0
    for t in cands:
        if not profiles(q, s - q - 1) or not profiles(q, s - 1): continue
        rows, b, cols = build(q, s, tfix=t, pairs=True)
        A = np.array(rows, float); bb = np.array([float(v) for v in b])
        r = milp(np.zeros(A.shape[1]), constraints=LinearConstraint(A, bb, bb), integrality=np.ones(A.shape[1]),
                 bounds=Bounds(0, np.inf), options={'time_limit': tl})
        if r.status == 0:
            z = [F(int(round(v))) for v in r.x]
            if check_feasible_exact(rows, b, z): return ('feas', t)
            unk += 1
        elif r.status != 2: unk += 1
    return ('unknown' if unk else 'infeas', None)
for q in [int(v) for v in sys.argv[1].split(',')]:
    W = window(q); lo = hi = None; log = []
    for s in W:
        st, t = ilp_s(q, s); log.append((s, st))
        if st == 'feas': lo = (s, t); break
    for s in reversed(W):
        st, t = ilp_s(q, s); log.append((s, st))
        if st == 'feas': hi = (s, t); break
    print(q, 'ILP2 min feasible s', lo and (lo[0], [int(v) for v in lo[1]]), 'max', hi and (hi[0], [int(v) for v in hi[1]]), log, flush=True)
