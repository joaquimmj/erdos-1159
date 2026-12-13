"""Brief BR-1, fairer null: the same completion slack sigma_t(W_J(S_r)) for line sets derived from RANDOM point
sets S_r of the witness size s (same load window J), 4 draws each.  Random line sets (the control printed by
tfold_aug.py / tfold_c5.py) have a more dispersed coverage w(X), so they are a biased null.
Compare with the witness values recorded in out/tfold_aug.txt and out/tfold_c5.txt."""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0, '.')
from plane import PG2

def tau(P, W, t, tl):
    inc = P.inc.astype(np.int64)
    w = inc[W].sum(0); need = np.maximum(t - w, 0)
    if need.max() == 0: return 0, True
    free = np.setdiff1d(np.arange(P.N), W); M = inc[free].T; rows = need > 0
    res = milp(c=np.ones(len(free)), constraints=LinearConstraint(M[rows], lb=need[rows], ub=np.inf),
               integrality=np.ones(len(free)), bounds=Bounds(0, 1), options={'time_limit': tl, 'disp': False})
    return int(round(res.fun)), res.status == 0

rng = np.random.default_rng(3)
jobs = [(7, 16, 'D', (2, 3), 3), (9, 18, 'D', (2, 3), 4), (11, 21, 'D', (2, 3), 3), (11, 21, 'D', (2, 3), 4),
        (13, 29, 'D', (2, 4), 6), (13, 29, 'U3', (3, 99), 6), (17, 44, 'D', (2, 4), 8), (17, 44, 'U3', (3, 99), 8),
        (27, 54, 'D', (2, 3), 2), (27, 54, 'D', (2, 3), 3)]
for q, s, fam, (lo, hi), t in jobs:
    P = PG2(q); out = []
    for _ in range(4):
        S = rng.choice(P.N, s, replace=False); x = P.loads(S)
        W = np.where((x >= lo) & (x <= hi))[0]
        ub, ex = tau(P, W, t, 15.0)
        out.append((len(W), len(W) + ub - (t + 0.5) * (q + 1), ex))
    print(f"q={q:2d} s={s:3d} family {fam} loads {lo}..{hi if hi < 99 else 'inf'} t={t}: (|W|, sigma, exact) over 4 random point sets: {out}", flush=True)
