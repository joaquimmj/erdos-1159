"""Exact N_3, N_4 (and N_5 for p <= 19) of the dual load of 6 prime witnesses vs 20 uniformly random affine sets
of the same size each; plus the q = 27 two-graph vs 20 random sets (N_3, N_4) and vs NR5 random sets (N_5).
Usage: nice -n 19 python3 run_primes.py primes | q27 [NR5] ; appends to ../data/run_primes_out.txt"""
import os, sys, time, json
import numpy as np
from common import GF, REPO, HERE, dual_load, to_group, N_d, read_triples, set_from_triples, projective_loads_ok, random_affine
from twograph import twograph

OUT = os.path.join(HERE, os.pardir, 'data', 'run_primes_out.txt')
JS = os.path.join(HERE, os.pardir, 'data', 'raw_values.jsonl')
W16 = 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit'
WITS = [(11, 'results/q11_cap4.txt'), (13, 'results/q13_cap5.txt'),
        (17, f'{W16}/PG2_17_cap5_s33_1.txt'), (19, f'{W16}/PG2_19_cap5_s33_1.txt'),
        (23, f'{W16}/PG2_23_cap5_s69_1.txt'), (31, f'{W16}/PG2_31_cap5_s75_1.txt')]
NR = 20


def log(s):
    print(s, flush=True)
    with open(OUT, 'a') as fh:
        fh.write(s + '\n')


def stats(w, rs):
    rs = np.array(rs)
    mu, sd = rs.mean(), rs.std(ddof=1)
    med = np.median(rs)
    mad = 1.4826 * np.median(np.abs(rs - med))
    lr = np.log(rs)
    zl = (np.log(w) - lr.mean()) / lr.std(ddof=1)
    rank = int((rs >= w).sum())
    return dict(w=w, mu=mu, sd=sd, z=(w - mu) / sd, med=med, rz=(w - med) / mad if mad > 0 else float('nan'),
                zlog=zl, n_ge=rank, n=len(rs), min=rs.min(), max=rs.max())


def fmt(name, d, s):
    return (f'{name:22s} N{d} = {s["w"]:9.3f} | random n={s["n"]}: mean {s["mu"]:8.3f} sd {s["sd"]:8.3f} '
            f'median {s["med"]:8.3f} range [{s["min"]:.2f}, {s["max"]:.2f}] | z = {s["z"]:+6.2f}  robust z = {s["rz"]:+6.2f}  '
            f'z(log) = {s["zlog"]:+6.2f}  #random >= witness: {s["n_ge"]}/{s["n"]}')


def dump(rec):
    with open(JS, 'a') as fh:
        fh.write(json.dumps(rec) + '\n')


def compare(name, F, pts, inf, ds, nrand, rng, n_by_d=None):
    p, n = F.p, 2 * F.r
    f = to_group(dual_load(F, pts, inf))
    s = len(pts) + len(inf)
    w = {d: N_d(f, p, n, d)[0] for d in ds}
    rnd = {d: [] for d in ds}
    t = time.time()
    for k in range(nrand):
        fr = to_group(dual_load(F, random_affine(F, s, rng)))
        for d in ds:
            if n_by_d is None or k < n_by_d.get(d, nrand):
                rnd[d].append(N_d(fr, p, n, d)[0])
    dump(dict(name=name, size=s, witness=w, random=rnd))
    for d in ds:
        log(fmt(name, d, stats(w[d], rnd[d])))
    log(f'   ({time.time()-t:.0f}s)')


if __name__ == '__main__':
    rng = np.random.default_rng(46)
    sec = sys.argv[1]
    if sec == 'primes':
        log('== prime witnesses: exact N_d, 20 random affine sets of equal size each ==')
        for p, rel in WITS:
            F = GF(p)
            pts, inf, vinf = set_from_triples(F, read_triples(os.path.join(REPO, rel)))
            ok, lo, hi = projective_loads_ok(F, pts, inf, vinf, 1, 99)
            ds = (3, 4, 5) if p <= 19 else (3, 4)
            compare(f'p{p} {os.path.basename(rel)[:16]} [{lo}..{hi}]', F, pts, inf, ds, NR, rng)
    elif sec == 'q27':
        nr5 = int(sys.argv[2]) if len(sys.argv) > 2 else 6
        log(f'== q = 27 two-graph: exact N_3, N_4 vs 20 random; N_5 vs {nr5} random ==')
        F = GF(3, 3)
        compare('q27 two-graph [1..4]', F, twograph(F), [], (3, 4, 5), NR, rng, n_by_d={5: nr5})
