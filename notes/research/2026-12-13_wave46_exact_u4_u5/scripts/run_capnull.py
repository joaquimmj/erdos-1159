"""Cap-matched null: random affine sets of the witness size whose every line has load <= C (C = witness max load),
built by random-order greedy insertion (not required to block). Exact N_3, N_4 (N_5 where cheap), z-scores of the
witness against this null.  Usage: nice -n 19 python3 run_capnull.py primes | q27 ; appends to ../data/run_capnull_out.txt"""
import os, sys, time, json
import numpy as np
from common import GF, REPO, HERE, dual_load, to_group, N_d, read_triples, set_from_triples, projective_loads_ok
from twograph import twograph
from run_primes import WITS, stats, fmt

OUT = os.path.join(HERE, os.pardir, 'data', 'run_capnull_out.txt')
JS = os.path.join(HERE, os.pardir, 'data', 'raw_values_capnull.jsonl')


def log(s):
    print(s, flush=True)
    with open(OUT, 'a') as fh:
        fh.write(s + '\n')


def greedy_cap(F, s, C, rng, tries=200):
    q = F.q
    ms = np.arange(q)
    for _ in range(tries):
        load = np.zeros((q, q), dtype=np.int64)    # [m, b]
        vert = np.zeros(q, dtype=np.int64)
        pts = []
        for i in rng.permutation(q * q):
            x, y = int(i // q), int(i % q)
            b = F.add(np.full(q, y), F.neg[F.mul(ms, np.full(q, x))])
            if vert[x] >= C or load[ms, b].max() >= C:
                continue
            load[ms, b] += 1
            vert[x] += 1
            pts.append((x, y))
            if len(pts) == s:
                return pts
    raise RuntimeError('greedy failed')


def run(name, F, pts, inf, C, ds_n, rng):
    p, n = F.p, 2 * F.r
    f = to_group(dual_load(F, pts, inf))
    s = len(pts) + len(inf)
    ds = sorted(ds_n)
    w = {d: N_d(f, p, n, d)[0] for d in ds}
    rnd = {d: [] for d in ds}
    t = time.time()
    for k in range(max(ds_n.values())):
        fr = to_group(dual_load(F, greedy_cap(F, s, C, rng)))
        for d in ds:
            if k < ds_n[d]:
                rnd[d].append(N_d(fr, p, n, d)[0])
    with open(JS, 'a') as fh:
        fh.write(json.dumps(dict(name=name, size=s, C=C, witness=w, random=rnd)) + '\n')
    for d in ds:
        log(fmt(name, d, stats(w[d], rnd[d])))
    log(f'   ({time.time()-t:.0f}s)')


if __name__ == '__main__':
    rng = np.random.default_rng(4646)
    if sys.argv[1] == 'p31':
        log('== cap-matched null at p = 31 (10 sets; greedy saturates below size 69 at p = 23) ==')
        p, rel = WITS[5]
        F = GF(p)
        pts, inf, vinf = set_from_triples(F, read_triples(os.path.join(REPO, rel)))
        ok, lo, hi = projective_loads_ok(F, pts, inf, vinf, 1, 99)
        run(f'p{p} {os.path.basename(rel)[:16]} C={hi}', F, pts, inf, hi, {3: 10, 4: 10}, rng)
    elif sys.argv[1] == 'primes':
        log('== cap-matched null (random greedy (0..C)-sets, C = witness max load, same size) ==')
        for p, rel in WITS:
            F = GF(p)
            pts, inf, vinf = set_from_triples(F, read_triples(os.path.join(REPO, rel)))
            ok, lo, hi = projective_loads_ok(F, pts, inf, vinf, 1, 99)
            ds_n = {3: 20, 4: 20}
            if p <= 13:
                ds_n[5] = 20
            elif p <= 19:
                ds_n[5] = 8
            run(f'p{p} {os.path.basename(rel)[:16]} C={hi}', F, pts, inf, hi, ds_n, rng)
    else:
        log('== q = 27 two-graph vs cap-matched null (C = 4) ==')
        F = GF(3, 3)
        run('q27 two-graph C=4', F, twograph(F), [], 4, {3: 20, 4: 20, 5: 3}, rng)
