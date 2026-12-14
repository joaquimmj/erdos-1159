"""Split N_d = N_d^{pencil} + N_d^{rest} at small primes. N_d^{pencil} is the exact contribution of cubes whose
directions h_1..h_d all lie in one 1-dimensional subgroup L of G = F_p^2 (cosets of L = pencils of lines through one
affine point, or parallel classes for L = {(0,c)}); the all-zero cube is counted once:
  ||f||^{2^d}_{pencil} = |G|^{-d} [ sum_L sum_{cosets C} p^{d+1} ||f|_C||_{U^d(Z_p)}^{2^d} - p sum_x f(x)^{2^d} ].
Witness vs 10 cap-matched random sets. Usage: nice -n 19 python3 run_pencil.py ; appends to ../data/run_pencil_out.txt"""
import os, sys, time, itertools
import numpy as np
from common import GF, REPO, HERE, dual_load, to_group, N_d, read_triples, set_from_triples, projective_loads_ok
from run_primes import WITS, stats, fmt
from run_capnull import greedy_cap

OUT = os.path.join(HERE, os.pardir, 'data', 'run_pencil_out.txt')


def log(s):
    print(s, flush=True)
    with open(OUT, 'a') as fh:
        fh.write(s + '\n')


def uz(g, d):
    """||g||_{U^d(Z_p)}^{2^d} for real g of length p, exact."""
    p = len(g)
    idx = np.arange(p)
    arrs = g[None, :]
    for _ in range(d - 2):
        new = []
        for a in arrs:
            for h in range(p):
                new.append(a * a[(idx + h) % p])
        arrs = np.array(new)
    return float((np.abs(np.fft.fft(arrs, axis=1)) ** 4).sum()) / p ** 4 / p ** (d - 2)


def pencil_part(h2d, p, d, v):
    """h2d[m, b]; returns N_d^{pencil} (normalised like N_d)."""
    f = h2d - h2d.mean()
    G = p * p
    tot = 0.0
    dirs = [(1, t) for t in range(p)] + [(0, 1)]
    for (dk, dc) in dirs:
        seen = np.zeros((p, p), bool)
        for m0 in range(p):
            for b0 in range(p):
                if seen[m0, b0]:
                    continue
                ms = [(m0 + j * dk) % p for j in range(p)]
                bs = [(b0 + j * dc) % p for j in range(p)]
                seen[ms, bs] = True
                tot += p ** (d + 1) * uz(f[ms, bs], d)
    tot -= p * float((f ** (2 ** d)).sum())
    U = tot / G ** d / G       # the extra 1/G: average over x
    return G * U / v ** (2 ** (d - 1))


def analyse(F, pts, inf):
    p = F.p
    h = dual_load(F, pts, inf).astype(float)
    f = to_group(h)
    v = float(((h - h.mean()) ** 2).mean())
    out = {}
    for d in (4, 5):
        Nd = N_d(f, p, 2, d)[0]
        Np = pencil_part(h, p, d, v)
        out[d] = (Nd, Np, Nd - Np)
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(777)
    log('== pencil-collapsed part of N_4, N_5 (witness vs 10 cap-matched random sets) ==')
    for p, rel in WITS[:3]:
        F = GF(p)
        pts, inf, vinf = set_from_triples(F, read_triples(os.path.join(REPO, rel)))
        ok, lo, hi = projective_loads_ok(F, pts, inf, vinf, 1, 99)
        t = time.time()
        w = analyse(F, pts, inf)
        rs = [analyse(F, greedy_cap(F, len(pts) + len(inf), hi, rng), []) for _ in range(10)]
        for d in (4, 5):
            for j, lab in enumerate(('total', 'pencil', 'rest')):
                log(fmt(f'p{p} C={hi} N{d} {lab:6s}', d, stats(w[d][j], [r[d][j] for r in rs])))
        log(f'   ({time.time()-t:.0f}s)')
