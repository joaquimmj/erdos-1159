"""Simulated annealing in PG(2,p) for two kinds of objects (python3 + numpy).

mode 'sts'  : R of size m, no fixed part.  Cost D = #2-lines + 6 #4-lines + BIG*(excess over 4)
              (the W4 near-STS objective: D counts pairs of R not on a 3-line).
mode 'cubic': fixed F = E(F_p) for E: y^2 = x^3 + a x + b (full smooth cubic, incl. (0:1:0)),
              moving R of size m off F.  Cost = W0*#(lines missing S) + BIG*(excess over 4),
              S = F u R.  Cost 0 <=> S is a (1..4)-set containing the whole cubic.
              Optional weight lam*D_R adds the near-Steiner defect of R (pairs of R not on an
              R-triple); default 0 (pure blocking objective).

usage: python3 anneal.py mode p m iters seed [a b] [--out FILE]
"""
import sys, math, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from gridlib import plane


def cubic_points(p, a, b, pts_idx):
    F = []
    for x in range(p):
        for y in range(p):
            if (y * y - x ** 3 - a * x - b) % p == 0:
                F.append(pts_idx[(x, y, 1)])
    F.append(pts_idx[(0, 1, 0)])
    return F


def run(mode, p, m, iters, seed, a=None, b=None, T0=2.0, T1=0.05, W0=1.0, BIG=8.0, lam=0.0):
    rng = np.random.default_rng(seed)
    pts, idx, P, inc, lp, pl = plane(p)
    N = len(pts)
    K = p + 1
    fixed = np.zeros(N, bool)
    if mode == 'cubic':
        F = cubic_points(p, a, b, idx)
        fixed[F] = True
    else:
        F = []
    floads = inc[:, fixed].sum(1).astype(np.int64)        # |F cap l|
    # cost table indexed by (fload, total load)
    maxL = K + 2
    if mode == 'sts':
        f = np.zeros(maxL + 1)
        f[2] = 1; f[4] = 6
        for L in range(5, maxL + 1):
            f[L] = 6 + BIG * (L - 4)
        cost_tab = np.tile(f, (maxL + 1, 1))
    else:
        cost_tab = np.zeros((maxL + 1, maxL + 1))
        for fl in range(maxL + 1):
            for L in range(maxL + 1):
                c = 0.0
                if L == 0:
                    c += W0
                if L > 4:
                    c += BIG * (L - 4)
                r = L - fl
                if lam and r >= 0:
                    # near-Steiner defect of R on this line: pairs not on an exact R-triple
                    if r == 2:
                        c += lam
                    elif r >= 4:
                        c += lam * r * (r - 1) / 2
                cost_tab[fl, L] = c
    cand = np.nonzero(~fixed)[0]
    perm = rng.permutation(cand)
    inR = np.zeros(N, bool)
    R = list(perm[:m]); inR[R] = True
    out = list(perm[m:])
    pos_out = {v: i for i, v in enumerate(out)}
    load = floads + inc[:, inR].sum(1)
    def total():
        return float(cost_tab[floads, load].sum())
    cost = total()
    best = cost; bestR = list(R)
    # line through two points: precompute via cross product lookup
    t0 = time.time()
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        i = int(rng.integers(m)); j = int(rng.integers(len(out)))
        x = R[i]; y = out[j]
        lx = pl[x]; ly = pl[y]
        # remove x
        lo = load[lx]; fx = floads[lx]
        d = (cost_tab[fx, lo - 1] - cost_tab[fx, lo]).sum()
        load[lx] -= 1
        lo2 = load[ly]; fy = floads[ly]
        d += (cost_tab[fy, lo2 + 1] - cost_tab[fy, lo2]).sum()
        if d <= 0 or rng.random() < math.exp(-d / T):
            load[ly] += 1
            R[i] = y; out[j] = x
            inR[x] = False; inR[y] = True
            cost += d
            if cost < best - 1e-9:
                best = cost; bestR = list(R)
                if best <= 1e-9:
                    break
        else:
            load[lx] += 1
    return dict(p=p, m=m, best=best, R=[pts[r] for r in bestR], F=[pts[f] for f in F],
                secs=time.time() - t0, iters=it + 1)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = None
    if '--out' in sys.argv:
        out = sys.argv[sys.argv.index('--out') + 1]
        args = [a for a in args if a != out]
    mode, p, m, iters, seed = args[0], int(args[1]), int(args[2]), int(args[3]), int(args[4])
    a = b = None
    if mode == 'cubic':
        a, b = int(args[5]), int(args[6])
    res = run(mode, p, m, iters, seed, a, b)
    print(mode, p, m, 'best', res['best'], 'iters', res['iters'], 'secs', round(res['secs'], 1))
    if out:
        with open(out, 'w') as fh:
            fh.write(f"# mode={mode} p={p} m={m} best={res['best']} seed={seed} a={a} b={b}\n")
            for r in res['R']:
                fh.write(' '.join(map(str, r)) + '\n')
