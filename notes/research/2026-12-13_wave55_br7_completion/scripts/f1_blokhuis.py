"""BR-7 instance 1: Blokhuis (t = 1) completion functionals on load-defined line sets.

Dual Blokhuis (1994): in PG(2,p), p prime, a set of lines covering every point and containing no full pencil
has >= 3(p+1)/2 lines.  For q = 3^h it is false (dual Baer subplane: q + sqrt(q) + 1 at q = 9).
For a line set W:
  beta(W) = least number of lines outside W to add so that W u A covers every point and contains no full
            pencil (infinite if W already contains a full pencil)          -> sig_add = |W| + beta - 3(q+1)/2
  mu(W)   = least size of a covering, full-pencil-free subset of W (infinite if W does not cover)
                                                                         -> sig_in  = mu - 3(q+1)/2
At primes sig_add, sig_in >= 0 for EVERY W (Blokhuis); only comparisons with controls carry information.
Controls per W: NT (bare near-triangle, 3q-2 lines), NTm (NT size-matched to |W|), RW (random, same size),
DM (random, same point-degree histogram).  Solver: scipy milp (HiGHS), time limit per call; '>=lb' if not
proved optimal.  Usage: python3 f1_blokhuis.py [maxq] [tl]"""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from common import *

def solve(c, A, lb, ub, tl):
    res = milp(c=c, constraints=LinearConstraint(A, lb=lb, ub=ub), integrality=np.ones(len(c)),
               bounds=Bounds(0, 1), options={'time_limit': tl, 'disp': False})
    if res.x is None: return None, None
    best = int(round(res.fun)); bd = getattr(res, 'mip_dual_bound', None)
    bd = best if bd is None or res.status == 0 else int(np.ceil(bd - 1e-6))
    return best, bd

def beta(P, W, tl):
    inc = P.inc.astype(np.int64); q = P.q
    dW = inc[W].sum(0) if len(W) else np.zeros(P.N, dtype=np.int64)
    if dW.max() == q + 1: return 'pencil'
    free = np.setdiff1d(np.arange(P.N), W)
    M = inc[free].T
    lo = np.where(dW > 0, 0, 1); hi = (q + 1 - dW) - 1
    if lo.max() == 0: return (0, 0)
    r = solve(np.ones(len(free)), M, lo, hi, tl)
    return r if r[0] is not None else 'infeasible'

def mu(P, W, tl):
    inc = P.inc.astype(np.int64); q = P.q
    W = np.asarray(W)
    M = inc[W].T                     # points x W-lines
    dW = M.sum(1)
    if dW.min() == 0: return 'nocover'
    hi = np.where(dW == q + 1, q, q + 1)
    r = solve(np.ones(len(W)), M, np.ones(P.N), hi, tl)
    return r if r[0] is not None else 'infeasible'

def fmt(r, base):
    if isinstance(r, str): return r
    b, bd = r
    return '%g' % (b - base) if b == bd else '[%g,%g]' % (bd - base, b - base)

if __name__ == '__main__':
    maxq = int(sys.argv[1]) if len(sys.argv) > 1 else 23
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
    rng = np.random.default_rng(55)
    print('# sig_add = |W|+beta-1.5(q+1); sig_in = mu-1.5(q+1); [lb,ub] if time limit hit; pencil = W contains a full pencil;'
          ' nocover = W misses a point')
    print('# set | family | |W| | sig_add W / NT / NTm / RW / DM | sig_in W / NT / NTm / RW / DM | DM hist L1')
    minq = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    for q, C, name, src in [w for w in witnesses(maxq) if w[0] >= minq]:
        P = PG2(q); S = load(P, src); x = P.loads(S); base = 1.5 * (q + 1)
        NT = NT_lines(P)
        fams = {('T%d' % j): np.where(x == j)[0] for j in range(1, C + 1)}
        fams['D'] = np.where((x >= 2) & (x <= C - 1))[0]
        fams['T>=2'] = np.where(x >= 2)[0]
        fams['T<=2'] = np.where(x <= 2)[0]
        for fn, W in fams.items():
            if len(W) == 0: continue
            t0 = time.time()
            ctr = {'W': list(W), 'NT': NT, 'NTm': size_matched(NT, len(W), P.N, rng),
                   'RW': sorted(rng.choice(P.N, len(W), replace=False).tolist())}
            dm, dist = degree_matched(P, W, rng, lines=True, iters=15000)
            ctr['DM'] = dm
            sa = [fmt(beta(P, list(Y), tl), base - len(Y)) for Y in ctr.values()]
            si = [fmt(mu(P, list(Y), tl), base) for Y in ctr.values()]
            print('%-14s q=%2d %-5s |W|=%4d | add %s | in %s | DM L1=%d | %.0fs' % (
                name, q, fn, len(W), ' / '.join(sa), ' / '.join(si), dist, time.time() - t0), flush=True)
