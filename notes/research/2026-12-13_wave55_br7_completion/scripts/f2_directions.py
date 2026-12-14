r"""BR-7 instance 2: Szonyi direction completion functional.

Szonyi (1996; extending Redei / Lovasz-Schrijver): in AG(2,p), p prime, k <= p points, not all collinear,
determine at least (k+3)/2 directions.  Equivalently, for every N: a non-collinear k-subset (k <= p)
determining at most N directions has k <= 2N - 3.  False for q = 3^h (graph of x^3: q points, (q-1)/2 dirs).
For a point set X and a line l (taken as the line at infinity), A = X \ l:
  nu_N(X, l) = max |U|, U subset of A, |U| <= q, all directions determined by U inside some N-subset of l
  sig_dir(N) = (2N - 3) - nu_N         (>= 0 at primes whenever the optimum U is non-collinear)
MILP (HiGHS): u_P binary (P in A), z_m binary (m in l), sum z <= N, and for each m, each line L through m
other than l: sum_{P in L cap A} u_P <= 1 + (|L cap A| - 1) z_m; U not inside any line.
Lines l: one of maximal load, one of minimal load, one random, and the line (1:0:0).  Controls: NT (3 lines minus 2 vertices),
NTm (size-matched), RW (random |X| points), DM (random |X| points with annealed line-load histogram).
Reported per set: min over sampled l of sig_dir(N) for each N, and the l-type attaining it.
Usage: python3 f2_directions.py [maxq] [tl]"""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from common import *

def nu(P, X, l, N, tl):
    inc = P.inc; q = P.q
    A = [p for p in X if not inc[l, p]]
    if not A: return 0, 0
    pos = {p: i for i, p in enumerate(A)}
    ms = np.where(inc[l])[0]
    nA, nm = len(A), len(ms)
    rows, lo, hi = [], [], []
    for j, m in enumerate(ms):
        for L in np.where(inc[:, m])[0]:
            if L == l: continue
            pts = [pos[p] for p in np.where(inc[L])[0] if p in pos]
            if len(pts) <= 1: continue
            r = np.zeros(nA + nm); r[pts] = 1; r[nA + j] = -(len(pts) - 1)
            rows.append(r); lo.append(-np.inf); hi.append(1)
    # non-collinear: for every line L meeting A in > 2N-3 points, at least one chosen point lies off L
    for L in range(P.N):
        on = [pos[p] for p in np.where(inc[L])[0] if p in pos]
        if len(on) > 2 * N - 3:   # only lines that could carry a violating collinear set
            r = np.zeros(nA + nm); r[:nA] = 1; r[on] = 0; rows.append(r); lo.append(1); hi.append(np.inf)
    r = np.zeros(nA + nm); r[nA:] = 1; rows.append(r); lo.append(0); hi.append(N)
    r = np.zeros(nA + nm); r[:nA] = 1; rows.append(r); lo.append(0); hi.append(q)
    c = np.zeros(nA + nm); c[:nA] = -1
    res = milp(c=c, constraints=LinearConstraint(np.array(rows), lo, hi), integrality=np.ones(nA + nm),
               bounds=Bounds(0, 1), options={'time_limit': tl, 'disp': False})
    if res.x is None: return None, None
    best = int(round(-res.fun)); bd = getattr(res, 'mip_dual_bound', None)
    ubd = best if (bd is None or res.status == 0) else int(np.floor(-bd + 1e-6))
    return best, ubd

def lines_sample(P, X, rng):
    x = P.loads(X); order = np.argsort(x, kind='stable')
    hi = [int(order[-1]), int(order[-2])]; lo = [int(order[0]), int(order[1])]
    rnd = [int(v) for v in rng.choice(P.N, 2, replace=False)]
    return [('max', hi[0]), ('min', lo[0]), ('rnd', rnd[0]), ('inf', P.index((1, 0, 0)))]

if __name__ == '__main__':
    maxq = int(sys.argv[1]) if len(sys.argv) > 1 else 23
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
    rng = np.random.default_rng(56)
    print('# sig_dir(N) = 2N-3-nu_N, min over 4 lines (max-load, min-load, random, x=0 line (1:0:0)); collinear U excluded only on lines with > 2N-3 points of A (others cannot violate); [lo,hi] if not proved')
    minq = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
    for q, C, name, src in [w for w in witnesses(maxq) if w[0] >= minq and (only is None or w[2] in only)]:
        P = PG2(q); S = load(P, src)
        Ns = sorted({(C + 4) // 2, (C + 6) // 2, (q - 1) // 2, (q + 1) // 2} - {0, 1, 2})
        Ns = [N for N in Ns if N <= (q + 1) // 2]
        NTp = NT_points(P)
        dm, dist = degree_matched(P, S, rng, lines=False, iters=30000)
        sets = {'W': S, 'NT': NTp, 'NTm': size_matched(NTp, len(S), P.N, rng),
                'RW': sorted(rng.choice(P.N, len(S), replace=False).tolist()), 'DM': dm}
        t0 = time.time()
        print('%s q=%d |S|=%d C=%d  N=%s  (DM load-hist L1=%d)' % (name, q, len(S), C, Ns, dist))
        for sn, X in sets.items():
            out = []
            ls = lines_sample(P, X, rng)
            for N in Ns:
                best = None
                for lt, l in ls:
                    b, ub = nu(P, X, l, N, tl)
                    sig_lo = 2 * N - 3 - ub      # guaranteed lower value range
                    sig = 2 * N - 3 - b
                    if best is None or sig_lo < best[0]: best = (sig_lo, sig, lt)
                out.append('%s%s' % (best[1] if best[0] == best[1] else '[%d,%d]' % (best[0], best[1]), best[2][0]))
            print('   %-4s |X|=%3d  sig_dir: %s' % (sn, len(X), '  '.join(out)), flush=True)
        print('   (%.0fs)' % (time.time() - t0), flush=True)
