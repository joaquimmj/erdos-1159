"""BR-7 instance 3: Szonyi-Weiner mod-p completion functional (point-weight version).

r = char(F_q).  For a point set X and k in Z_r:
  delta_k(X) = min #points whose weight must change (weights in Z, read mod r) so that every line has
               weight = k (mod r).   delta_SW(X) = min_k delta_k(X).
Szonyi-Weiner (JCTA 2018) stability: in PG(2,q) a multiset that is k mod p on all lines and small is a sum of
k lines (plus, for q non-prime, other small examples); so delta_SW small means X is close to such a
multiset.  Syndrome-decoding ILP: e_P integer in [-(r-1), r-1], y_P binary >= |e_P|/(r-1),
sum_{P in L} e_P - r z_L = k - n_L (z_L integer), minimise sum y.
Counting bound (Prop F3 in the memo): delta_k(X) >= #{L : n_L != k mod r} / (q+1).
Controls: NT (3 lines minus 2 vertices), RW, DM (load-histogram annealed).
Usage: python3 f3_szonyi_weiner.py [maxq] [tl]"""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
from common import *

def delta_k(P, X, k, tl):
    q, N = P.q, P.N; r = P.F.p
    n = P.loads(X)
    inc = P.inc.astype(float)
    # variables: e (N), y (N), z (N)
    nv = 3 * N
    A = lil_matrix((N + 2 * N, nv))
    lo = np.zeros(3 * N); hi = np.zeros(3 * N)
    A[:N, :N] = inc; A[:N, 2 * N:] = -r * np.eye(N)
    lo[:N] = hi[:N] = k - n
    for P_ in range(N):                       # |e_P| <= (r-1) y_P
        A[N + P_, P_] = 1; A[N + P_, N + P_] = -(r - 1); lo[N + P_] = -np.inf; hi[N + P_] = 0
        A[2 * N + P_, P_] = -1; A[2 * N + P_, N + P_] = -(r - 1); lo[2 * N + P_] = -np.inf; hi[2 * N + P_] = 0
    c = np.zeros(nv); c[N:2 * N] = 1
    lb = np.concatenate([-(r - 1) * np.ones(N), np.zeros(N), -(q + 2) * np.ones(N)])
    ub = np.concatenate([(r - 1) * np.ones(N), np.ones(N), (q + 2) * np.ones(N)])
    res = milp(c=c, constraints=LinearConstraint(csr_matrix(A), lo, hi), integrality=np.ones(nv),
               bounds=Bounds(lb, ub), options={'time_limit': tl, 'disp': False})
    if res.x is None: return None
    best = int(round(res.fun)); bd = getattr(res, 'mip_dual_bound', None)
    bd = best if (bd is None or res.status == 0) else int(np.ceil(bd - 1e-6))
    return best, bd

def counting_bound(P, X, k):
    r = P.F.p; n = P.loads(X)
    return int(np.ceil(np.sum((n - k) % r != 0) / (P.q + 1)))

if __name__ == '__main__':
    maxq = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
    rng = np.random.default_rng(57)
    print('# delta_SW = min_k delta_k (exact unless [lb,ub]); cb = counting bound min_k ceil(#{n_L != k mod r}/(q+1))')
    for q, C, name, src in witnesses(maxq):
        P = PG2(q); S = load(P, src); r = P.F.p
        dm, dist = degree_matched(P, S, rng, lines=False, iters=30000)
        sets = {'W': S, 'NT': NT_points(P), 'RW': sorted(rng.choice(P.N, len(S), replace=False).tolist()), 'DM': dm}
        out = []
        t0 = time.time()
        for sn, X in sets.items():
            n = P.loads(X)
            ks = sorted(set(range(r)), key=lambda k: np.sum((n - k) % r != 0))[:3]   # 3 most promising residues
            best = None
            for k in ks:
                v = delta_k(P, X, k, tl)
                if v is None: continue
                if best is None or v[0] < best[0][0]: best = (v, k)
            cb = min(counting_bound(P, X, k) for k in range(r))
            if best is None:   # every residue timed out without an incumbent (review hygiene fix)
                out.append('%s=none(cb=%d)' % (sn, cb))
                continue
            (b, bd), k = best
            out.append('%s=%s(k=%d,cb=%d)' % (sn, b if b == bd else '[%d,%d]' % (bd, b), k, cb))
        print('%-14s q=%2d r=%d |S|=%3d  %s  DM-L1=%d  %.0fs' % (name, q, r, len(S), '  '.join(out), dist, time.time() - t0), flush=True)
