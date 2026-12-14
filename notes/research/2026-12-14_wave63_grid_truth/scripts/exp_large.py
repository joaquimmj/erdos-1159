"""Experiment C: larger primes.
 C1: annealed planar near-STS (W4 objective) at m = p for p in the list (non-cubic in practice);
 C2: perturbed cubics: E(F_p) with a fraction eta of its points replaced by random points
     (shows how grid density tracks the fraction on a cubic).
usage: python3 exp_large.py C1 p1,p2,... iters seeds | C2 p eta1,eta2,... reps
"""
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anneal
from gridlib import plane, canon, lines_of, op_from_triples, summarize, max_on_cubic

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'sets')
os.makedirs(OUT, exist_ok=True)


def stats_of(R, p, pl_cache):
    pts, idx, P, inc, lp, pl = pl_cache
    L, _ = lines_of(R, p, idx, inc)
    op = op_from_triples(len(R), [tuple(v) for v in L.values() if len(v) == 3])
    s = summarize(op)
    s['maxload'] = int(max(len(v) for v in L.values()))
    return s


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'C1':
        ps = [int(x) for x in sys.argv[2].split(',')]
        iters = int(sys.argv[3]); seeds = int(sys.argv[4])
        for p in ps:
            pc = plane(p)
            for sd in range(1, seeds + 1):
                t = time.time()
                r = anneal.run('sts', p, p, iters, 100 + sd, T0=1.0, T1=0.03)
                s = stats_of(r['R'], p, pc)
                s.update(mode='C1', p=p, seed=sd, D=r['best'], D_over_m=r['best'] / p,
                         maxcubic=max_on_cubic(r['R'], p, trials=400), secs=round(time.time() - t, 1))
                with open(f"{OUT}/C1_p{p}_s{sd}.txt", 'w') as fh:
                    fh.write(f"# C1 annealed near-STS p={p} m={p} seed={100+sd} D={r['best']}\n")
                    for x in r['R']:
                        fh.write(' '.join(map(str, x)) + '\n')
                print(json.dumps(s), flush=True)
    else:
        p = int(sys.argv[2]); etas = [float(x) for x in sys.argv[3].split(',')]; reps = int(sys.argv[4])
        pc = plane(p); pts, idx = pc[0], pc[1]
        F = anneal.cubic_points(p, 1, 1, idx)
        rng = np.random.default_rng(5)
        others = np.setdiff1d(np.arange(len(pts)), F)
        for eta in etas:
            for rep in range(reps):
                k = int(round(eta * len(F)))
                keep = list(rng.choice(F, len(F) - k, replace=False))
                add = list(rng.choice(others, k, replace=False))
                R = [pts[i] for i in keep + add]
                s = stats_of(R, p, pc)
                s.update(mode='C2', p=p, eta=eta, rep=rep)
                print(json.dumps(s), flush=True)
