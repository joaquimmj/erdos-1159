"""Brief BR-A first test: Ball t-fold augmentation slack of load-defined dual line sets.

For a set W of lines derived from S and t >= 2, tau_t(W) = min number of lines outside W whose
addition makes every point lie on >= t lines of W u A (a t-fold dual blocking set).
Ball (1996, Thm 4.2 as used in W28-p6 / W37-mine-blocking Result A): in PG(2,p), p prime, t < p/2,
every t-fold blocking set has >= (t + 1/2)(p + 1) elements.  Hence, at primes, for EVERY line set W:
      sigma_t(W) := |W| + tau_t(W) - (t + 1/2)(p + 1) >= 0.
The quantity tau_t is a global set-multicover optimum, not a count of bounded types.
For q = 3^r the prime formula is not a theorem; a negative sigma there is a separation.
Solver: scipy.optimize.milp (HiGHS), exact unless the time limit is hit (then bounds are reported).
Usage: python3 tfold_aug.py   (run from this scripts/ directory)."""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0, '.')
from plane import PG2, read_homog, S_A

def tau(P, W, t, tl=60.0):
    inc = P.inc.astype(np.int64)            # inc[line, point]
    w = inc[W].sum(0) if len(W) else np.zeros(P.N, dtype=np.int64)
    need = np.maximum(t - w, 0)
    if need.max() == 0: return 0, 0.0, True
    free = np.setdiff1d(np.arange(P.N), W)
    M = inc[free].T                          # points x free lines
    rows = need > 0
    res = milp(c=np.ones(len(free)), constraints=LinearConstraint(M[rows], lb=need[rows], ub=np.inf),
               integrality=np.ones(len(free)), bounds=Bounds(0, 1),
               options={'time_limit': tl, 'disp': False})
    if res.x is None: return None, None, False
    ub = int(round(res.fun)); lb = float(getattr(res, 'mip_dual_bound', ub) or ub)
    return ub, lb, res.status == 0

R = '../../'
WIT = '../../../../drafts/barriers_note/witnesses/'
cases = [(9, 4, 'S_A(9)', None), (27, 4, 'S_A(27)', None), (7, 4, 'q7_cap4', R + '2026-12-12_wave32_mobius_helfgott/data/q7_cap4.txt'),
         (11, 4, 'q11_cap4_Klein', R + '2026-12-12_wave32_mobius_helfgott/data/q11_cap4.txt'),
         (13, 5, 'q13_cap5', R + '2026-12-12_wave32_mobius_helfgott/data/q13_cap5.txt'),
         (17, 5, 'q17_cap5', R + '2026-12-12_wave32_mobius_helfgott/data/q17_cap5.txt'),
         (19, 5, 'q19_cap5', R + '2026-12-12_wave32_mobius_helfgott/data/q19_cap5.txt'),
         (23, 5, 'q23_cap5', WIT + 'PG2_23_cap5_56pts.txt'),
]
rng = np.random.default_rng(11)
print("name q C s | family W | |W| | t | tau_t | sigma_t = |W|+tau-(t+1/2)(q+1) | exact | random-W control sigma (same |W|, 3 draws)")
for q, C, name, path in cases:
    P = PG2(q)
    S = S_A(P) if path is None else read_homog(P, path)
    x = P.loads(S); assert 1 <= x.min() and x.max() <= C, (name, x.min(), x.max())
    fams = {'D=load 2..C-1': np.where((x >= 2) & (x <= C - 1))[0],
            'U=load>=2': np.where(x >= 2)[0],
            'U3=load>=3': np.where(x >= 3)[0]}
    tmax = (q - 1) // 2
    for fname, W in fams.items():
        ts = list(range(2, tmax + 1)) if q <= 13 else sorted({2, 3, 4, 5, (q + 1) // 4, tmax})
        for t in ts:
            t0 = time.time(); ub, lb, ex = tau(P, W, t, tl=45.0)
            sig = len(W) + ub - (t + 0.5) * (q + 1)
            ctrl = []
            if t in (2, 3, tmax) and fname.startswith('D'):
                for _ in range(3):
                    Wr = rng.choice(P.N, len(W), replace=False)
                    ubr, _, _ = tau(P, Wr, t, tl=20.0)
                    ctrl.append(len(W) + ubr - (t + 0.5) * (q + 1))
            print(f"{name:15s} q={q:2d} C={C} s={len(S):3d} | {fname:14s} |W|={len(W):4d} t={t:2d} tau={ub:4d} "
                  f"sigma={sig:7.1f} sigma/q={sig/q:6.2f} exact={ex} lb={lb:.1f} ({time.time()-t0:.1f}s) ctrl={ctrl}", flush=True)
