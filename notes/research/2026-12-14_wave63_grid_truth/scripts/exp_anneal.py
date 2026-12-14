"""Experiments A and B of the grid_truth memo.

A ('sts'):   planar near-STS by annealing the W4 objective D (no cubic imposed).
B ('cubic'): residual R of a full smooth cubic E, annealing the (1..4)-blocking violation of E u R.

For every run we record the objective, the near-Steiner defect of R (fraction of pairs of R not on
a line with exactly 3 points of R; in mode B also the fraction not on such a line meeting E in exactly
one point), the largest number of R points found on one cubic, and the grid statistics of the exact
R-triple system: n*kappa (closure rate of 2-row partial grids, x n) and G/n^4.

usage: python3 exp_anneal.py A|B p1,p2,... iters seeds [mshift1,mshift2,...]
(mode A: m = p + shift; mode B: m = 2p+1-|E|+shift, i.e. |S| = 2p+1+shift; seed k uses the k-th curve)
Writes one JSON line per run to stdout and the sets to ../out/sets/.
"""
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anneal
from gridlib import plane, canon, lines_of, op_from_triples, grid_stats, max_on_cubic

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'sets')
os.makedirs(OUT, exist_ok=True)


def first_curve(p, k=0):
    c = 0
    for b in range(1, p):
        for a in range(1, p):
            if (4 * a ** 3 + 27 * b * b) % p:
                if c == k:
                    return a, b
                c += 1


def analyse(R, F, p, cache):
    if p not in cache:
        cache[p] = plane(p)
    pts, idx, P, inc, lp, pl = cache[p]
    L, loads = lines_of(R, p, idx, inc)
    n = len(R)
    Fi = [idx[canon(f, p)] for f in F]
    trip = []
    trip1 = 0
    for l, v in L.items():
        if len(v) == 3:
            trip.append(tuple(v))
            if F and int(inc[l, Fi].sum()) == 1:
                trip1 += 1
    op = op_from_triples(n, trip)
    closed, tot = grid_stats(op)
    pairs = n * (n - 1) / 2
    res = dict(n=n, triples=len(trip), defect=1 - 3 * len(trip) / pairs,
               n_kappa=(n * closed / tot) if tot else None, tot=tot, G=closed,
               G_n4=closed / n ** 4, maxcubic=max_on_cubic(R, p, trials=300))
    if F:
        res['defect_1sec'] = 1 - 3 * trip1 / pairs
        S = [idx[canon(x, p)] for x in list(F) + list(R)]
        ld = inc[:, S].sum(1)
        res['uncovered'] = int((ld == 0).sum()); res['over'] = int((ld > 4).sum())
    return res


def main():
    mode = sys.argv[1]
    ps = [int(x) for x in sys.argv[2].split(',')]
    iters = int(sys.argv[3]); seeds = int(sys.argv[4])
    shifts = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else [0]
    cache = {}
    for p in ps:
        for sh in shifts:
            for sd in range(1, seeds + 1):
                t = time.time()
                if mode == 'A':
                    m = p + sh
                    r = anneal.run('sts', p, m, iters, sd, T0=1.0, T1=0.03)
                    a = b = None
                else:
                    a, b = first_curve(p, sd - 1)
                    nE = len(anneal.cubic_points(p, a, b, {pt: i for i, pt in enumerate(plane(p)[0])}))
                    m = 2 * p + 1 - nE + sh          # |S| = 2p+1+sh
                    r = anneal.run('cubic', p, m, iters, 1000 + sd, a, b, T0=1.0, T1=0.03)
                st = analyse(r['R'], r['F'], p, cache)
                st.update(mode=mode, p=p, m=m, seed=sd, a=a, b=b, best=r['best'],
                          absE=len(r['F']), secs=round(time.time() - t, 1))
                fn = f"{OUT}/{mode}_p{p}_m{m}_s{sd}.txt"
                with open(fn, 'w') as fh:
                    fh.write(f"# mode={mode} p={p} m={m} seed={sd} a={a} b={b} best={r['best']}\n")
                    for x in r['R']:
                        fh.write(' '.join(map(str, x)) + '\n')
                print(json.dumps(st), flush=True)


if __name__ == '__main__':
    main()
