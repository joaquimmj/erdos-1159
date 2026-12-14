"""Sub-arrangement version of the defect-support identity (memo §4, track option (a)).
For a near-(1..4)-set S (simulated annealing: hard cap 4 per line, cost = number of empty lines, p = 13..37; real
(1..4)-sets do not exist there for p = 13 and are not known for p >= 17), let Delta = lines of load
2 or 3 and P' = off-S points covered by Delta.  Compute
   ell_Delta = min #lines of Delta covering P'   (= |Delta| - max deletable set R)
by HiGHS MILP, and compare with the threshold (2 - eps) p needed by Theorem R.
Output out/hyper.txt"""
import sys, os, random, math
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from pg import plane

def anneal(PL, s0, rnd, iters):
    N = PL.N; q = PL.q
    inS = np.zeros(N, bool); S = rnd.sample(range(N), s0); inS[S] = True
    ld = np.zeros(N, int)
    for X in S:
        for li in PL.through[X]: ld[li] += 1
    th = [np.array(t) for t in PL.through]
    def viol(v): return np.maximum(0, 1 - v) + np.maximum(0, v - 4)
    cost = int(viol(ld).sum()); T = 1.0; best = (cost, inS.copy())
    for it in range(iters):
        X = rnd.randrange(N); d = -1 if inS[X] else 1
        # keep the size within +-3 of s0
        if abs(inS.sum() + d - s0) > 3: continue
        lv = ld[th[X]]
        if d == 1 and lv.max() >= 4: continue   # hard cap: never more than 4 points on a line
        dc = int(viol(lv + d).sum() - viol(lv).sum())
        if dc <= 0 or rnd.random() < math.exp(-dc / T):
            inS[X] = not inS[X]; ld[th[X]] += d; cost += dc
            if cost < best[0]: best = (cost, inS.copy())
        T = max(0.05, 1.0 * (1 - it / iters))
    return best

out = open(os.path.join(os.path.dirname(__file__), '..', 'out', 'hyper.txt'), 'w')
for p in [int(a) for a in sys.argv[1:]]:
    PL = plane(p)
    for rep in range(3):
        rnd = random.Random(7 * p + rep)
        cost, inS = anneal(PL, 2 * p + 2, rnd, 60000 + 3000 * p)
        S = set(np.nonzero(inS)[0].tolist()); ld = [sum(1 for i in L if i in S) for L in PL.lines]
        Delta = [li for li in range(PL.N) if ld[li] in (2, 3)]; col = {li: j for j, li in enumerate(Delta)}
        Pp = [X for X in range(PL.N) if X not in S and any(li in col for li in PL.through[X])]
        unc = sum(1 for X in range(PL.N) if X not in S) - len(Pp)
        A = lil_matrix((len(Pp), len(Delta)))
        for r, X in enumerate(Pp):
            for li in PL.through[X]:
                if li in col: A[r, col[li]] = 1
        res = milp(np.ones(len(Delta)), constraints=LinearConstraint(A.tocsr(), lb=np.ones(len(Pp)), ub=np.inf),
                   integrality=np.ones(len(Delta)), bounds=Bounds(0, 1), options={'time_limit': 60, 'disp': False})
        ell = int(round(res.fun)); lb = getattr(res, 'mip_dual_bound', ell)
        dl = [sum(1 for li in PL.through[X] if li in col) for X in Pp]
        line = ('p=%2d rep=%d s=%d empty_lines=%d D=%d (D/p=%.2f) off-S uncovered by Delta=%d  mean/min delta on P\'=%.2f/%d  '
                'ell_Delta=%d (lb %.1f, %s)  ell_Delta/p=%.2f  2p-ell_Delta=%d'
                % (p, rep, len(S), cost, len(Delta), len(Delta) / p, unc, np.mean(dl), min(dl), ell, lb,
                   'OPT' if res.status == 0 else 'TL', ell / p, 2 * p - ell))
        print(line, flush=True); out.write(line + '\n'); out.flush()
