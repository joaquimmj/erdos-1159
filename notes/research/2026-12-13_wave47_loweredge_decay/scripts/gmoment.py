"""First-moment (independent line-orbits) heuristic for G-invariant (1..C)-sets of size s in PG(2,p).  HEURISTIC.

E_G(s) = A_G(s) * prod_{line orbits l} P( 1 <= sum_i m_{il} X_i <= C ),  X_i ~ Bernoulli(s/N) independent,
A_G(s) = number of unions of point orbits of total size exactly s, m_{il} = |O_i cap l| for a representative l.
For G = 1 this is the independent-lines model of the wave-42 memo (binomial instead of hypergeometric line loads).
s*_G(p, C) := smallest s with log E_G(s) >= 0 (the size at which the model first expects a set).
usage: gmoment.py C spec p [p ...]     (spec 'triv' = trivial group)"""
import sys, os
from math import log
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def orbit_data(p, spec):
    if spec == 'triv':
        from gsweep import all_points
        P = all_points(p); N = len(P)
        return np.ones(N, int), None, P
    from gsat_size import prep
    d = prep(p, spec)
    return d['sizes'], d['rows'], d

def logE_curve(p, C, spec, smax):
    sizes, rows, _ = orbit_data(p, spec)
    N = p * p + p + 1
    # A(s): number of orbit unions of weight s (exact big integers, truncated at smax)
    if spec == 'triv':
        from math import comb
        A = [comb(N, s) for s in range(smax + 1)]
    else:
        A = [0] * (smax + 1); A[0] = 1
        for w in sizes:
            w = int(w)
            for s in range(smax, w - 1, -1):
                if A[s - w]: A[s] += A[s - w]
    out = {}
    for s in range(p, smax + 1):
        if A[s] == 0: continue
        q = s / N; tot = log(A[s])
        if spec == 'triv':
            from math import comb
            pr = sum(comb(p + 1, x) * q ** x * (1 - q) ** (p + 1 - x) for x in range(1, C + 1))
            tot += N * log(pr)
        else:
            for nz, c in rows:
                dist = np.zeros(C + 2); dist[0] = 1.0
                for w in c:
                    w = int(w); nd = dist * (1 - q)
                    for v in range(C + 2):
                        nd[min(v + w, C + 1)] += dist[v] * q
                    dist = nd   # dist[C+1] = P(load > C), absorbing
                pr = dist[1:C + 1].sum()
                if pr <= 0: tot = float('-inf'); break
                tot += log(pr)
        out[s] = tot / log(10)
    return out

if __name__ == '__main__':
    C = int(sys.argv[1]); spec = sys.argv[2]
    for p in map(int, sys.argv[3:]):
        cur = logE_curve(p, C, spec, 3 * p)
        sstar = min([s for s, v in cur.items() if v >= 0], default=None)
        print(f'C={C} spec={spec} p={p} s*={sstar} s*-2p={None if sstar is None else sstar - 2 * p} '
              f'log10E(2p-7,2p,2p+5)=' + ','.join('%.1f' % cur.get(2 * p + k, float('nan')) for k in (-7, 0, 5)), flush=True)
