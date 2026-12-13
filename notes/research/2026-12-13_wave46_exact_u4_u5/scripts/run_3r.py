"""Exact (orbit-reduced, no sampling) N_3, N_4, N_5 of the two-graph dual load at q = 27, 243, 2187 where feasible.
Usage: nice -n 19 python3 run_3r.py q27 | q243 | q2187n3 ; appends to ../data/run_3r_out.txt"""
import os, sys, time
import numpy as np
from common import gowers_sum, HERE
from twograph import build, orbits, orbits_fast, check_loads

OUT = os.path.join(HERE, os.pardir, 'data', 'run_3r_out.txt')


def log(s):
    print(s, flush=True)
    with open(OUT, 'a') as fh:
        fh.write(s + '\n')


def run(r, ds):
    t0 = time.time()
    F, pts, f = build(r)
    q = F.q
    G = q * q
    orb = orbits(F, f) if r <= 5 else orbits_fast(F, f)
    if r <= 5:
        assert sorted(w for _, w in orb) == sorted(w for _, w in orbits_fast(F, f))
    fc = f - f.mean()
    v = float((fc ** 2).mean())
    log(f'q={q} two-graph |S|={len(pts)+1} loads {check_loads(F, pts)} |G|={G} v={v:.6f} A-orbits on G: {len(orb)}')
    for d in ds:
        t = time.time()
        S, nt = gowers_sum(fc, 3, 2 * r, d, orbits=orb)
        U = S / G ** (d - 2) / G ** 4
        Nd = G * U / v ** (2 ** (d - 1))
        rho = (Nd / G) ** (2.0 ** -d)
        log(f'  d={d}: ||f||_U^{2**d} = {U:.6e}  N_{d} = {Nd:.6f}  rho_{d} = {rho:.4f}  ({nt} transforms, {time.time()-t:.0f}s)')


if __name__ == '__main__':
    for a in sys.argv[1:]:
        {'q27': lambda: run(3, [3, 4, 5]), 'q243': lambda: run(5, [3, 4]), 'q2187n3': lambda: run(7, [3])}[a]()
