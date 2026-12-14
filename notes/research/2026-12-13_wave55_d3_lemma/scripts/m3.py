"""(i) m_3(q): least size of a 3-fold blocking set (dually: line set covering every point >= 3 times) in PG(2,q),
    by HiGHS ILP with a time limit (bounds reported when not proved);
(ii) structured line sets W: full triangle of pencils (3q lines), near-triangle (3q-2 lines, the shape of D(S_A)),
    and their exact tau_3, compared with Ball's (3.5)(q+1).
Usage: python3 m3.py tl q1 q2 ..."""
import sys, time, numpy as np
sys.path.insert(0, '.')
from plane import PG2
from d3_eval import tau
from scipy.optimize import milp, LinearConstraint, Bounds
tl = float(sys.argv[1])
for q in map(int, sys.argv[2:]):
    P = PG2(q); inc = P.inc.astype(np.int64)
    t0 = time.time()
    res = milp(c=np.ones(P.N), constraints=LinearConstraint(inc.T, lb=3, ub=np.inf), integrality=np.ones(P.N),
               bounds=Bounds(0, 1), options={'time_limit': tl, 'disp': False})
    ub = int(round(res.fun)); lb = getattr(res, 'mip_dual_bound', None)
    print(f"q={q:2d} m3 in [{lb:.1f}, {ub}] proved={res.status == 0}  Ball 3.5(q+1)={3.5*(q+1):.1f}  4q-1={4*q-1} ({time.time()-t0:.0f}s)", flush=True)
    # triangle of pencils through V1=(1,0,0), V2=(0,1,0), V3=(0,0,1) (as points; lines through them)
    V = [P.index((1, 0, 0)), P.index((0, 1, 0)), P.index((0, 0, 1))]
    T = sorted(set(np.where(P.inc[:, V].any(1))[0]))
    sides = [L for L in T if P.inc[L, V].sum() == 2]
    NT = [L for L in T if L not in sides[:2]]
    for name, W in (('triangle', T), ('near-triangle', NT)):
        ub3, lb3, ex = tau(P, np.array(W), 3, tl=tl)
        print(f"   {name:14s} |W|={len(W)} tau3={ub3} (exact={ex}, lb={lb3:.1f}) |W|+tau3={len(W)+ub3} sigma3={len(W)+ub3-3.5*(q+1):+.1f}", flush=True)
