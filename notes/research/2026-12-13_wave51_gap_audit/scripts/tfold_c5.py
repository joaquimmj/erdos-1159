"""Brief BR-1, reduced second pass on the prime cap-5 witnesses (p = 13, 17, 23): family D = lines of load
2..C-1 and U3 = lines of load >= 3, t in the top three values below p/2 (the only informative range,
since |D| ~ 7p for C = 5); random-W controls (same |W|, 3 draws) at the largest t.
Same quantity as tfold_aug.py: sigma_t(W) = |W| + tau_t(W) - (t + 1/2)(p + 1) >= 0 at primes (Ball)."""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0, '.')
from plane import PG2, read_homog

def tau(P, W, t, tl):
    inc = P.inc.astype(np.int64)
    w = inc[W].sum(0); need = np.maximum(t - w, 0)
    if need.max() == 0: return 0, 0.0, True
    free = np.setdiff1d(np.arange(P.N), W); M = inc[free].T; rows = need > 0
    res = milp(c=np.ones(len(free)), constraints=LinearConstraint(M[rows], lb=need[rows], ub=np.inf),
               integrality=np.ones(len(free)), bounds=Bounds(0, 1), options={'time_limit': tl, 'disp': False})
    return int(round(res.fun)), float(getattr(res, 'mip_dual_bound', res.fun) or res.fun), res.status == 0

R = '../../'
cases = [(13, 5, 'q13_cap5', R + '2026-12-12_wave32_mobius_helfgott/data/q13_cap5.txt'),
         (17, 5, 'q17_cap5', R + '2026-12-12_wave32_mobius_helfgott/data/q17_cap5.txt'),
         (23, 5, 'q23_cap5', '../../../../drafts/barriers_note/witnesses/PG2_23_cap5_56pts.txt')]
rng = np.random.default_rng(5)
for q, C, name, path in cases:
    P = PG2(q); S = read_homog(P, path); x = P.loads(S); assert 1 <= x.min() and x.max() <= C
    for fname, W in [('D=load 2..C-1', np.where((x >= 2) & (x <= C - 1))[0]), ('U3=load>=3', np.where(x >= 3)[0])]:
        wmin = int(P.inc[W].sum(0).min())
        tm = (q - 1) // 2
        for t in (tm - 2, tm - 1, tm):
            t0 = time.time(); ub, lb, ex = tau(P, W, t, 30.0)
            sig = len(W) + ub - (t + 0.5) * (q + 1); siglb = len(W) + lb - (t + 0.5) * (q + 1)
            ctrl = []
            if t == tm:
                for _ in range(3):
                    Wr = rng.choice(P.N, len(W), replace=False); u2, _, _ = tau(P, Wr, t, 15.0)
                    ctrl.append(len(W) + u2 - (t + 0.5) * (q + 1))
            print(f"{name:9s} q={q:2d} C={C} s={len(S):3d} | {fname:14s} |W|={len(W):4d} min w={wmin:2d} t={t} tau={ub:4d} "
                  f"sigma={sig:6.1f} (lb {siglb:6.1f}) exact={ex} ({time.time()-t0:.1f}s) ctrl={ctrl}", flush=True)
