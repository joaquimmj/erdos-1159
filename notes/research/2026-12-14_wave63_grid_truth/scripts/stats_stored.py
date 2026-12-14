"""Grid statistics for stored point sets (results/ and earlier waves), with random baselines.

For each set S (n points) we report, for two triple systems:
  'exact3' : triples = lines with exactly 3 points of S (single-valued W5 operation);
  'all'    : all collinear triples (multi-valued; lines with 4, 5 points give 4, 10 triples).
the closure rate kappa of 2-row partial grids, n*kappa, and G/n^4, plus the same for
random subsets of PG(2,p) of the same size (mean of R samples), and the largest number of
points of S found on one plane cubic (RANSAC lower bound).
usage: python3 stats_stored.py [R]
"""
import sys, glob, json, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gridlib import plane, canon, load_points, lines_of, op_from_triples, grid_stats, max_on_cubic
from multi import opm_from_lines, grid_stats_multi

ROOT = '/home/user/erdos-1159'
Rsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 3
rng = np.random.default_rng(7)


def stats(S, p, cache):
    if p not in cache:
        cache[p] = plane(p)
    pts, idx, P, inc, lp, pl = cache[p]
    L, loads = lines_of(S, p, idx, inc)
    n = len(S)
    ex = [tuple(v) for v in L.values() if len(v) == 3]
    op = op_from_triples(n, ex)
    c1, t1 = grid_stats(op)
    opm = opm_from_lines(n, [v for v in L.values()])
    c2, t2, G2 = grid_stats_multi(opm)
    return dict(n=n, maxload=int(max(len(v) for v in L.values())),
                k_ex=c1 / t1 if t1 else float('nan'), G_ex=c1, tot_ex=t1,
                k_all=c2 / t2 if t2 else float('nan'), G_all=G2, tot_all=t2)


def fmt(d):
    return (f"n={d['n']} maxload={d['maxload']} | exact3: n*kappa={d['n']*d['k_ex']:.2f} "
            f"G/n^4={d['G_ex']/d['n']**4:.2e} | all: n*kappa={d['n']*d['k_all']:.2f} "
            f"G/n^4={d['G_all']/d['n']**4:.2e}")


def main():
    cache = {}
    sets = []
    for fn, p in [('results/q7_cap4.txt', 7), ('results/q11_cap4.txt', 11), ('results/q13_cap5.txt', 13),
                  ('results/q17_cap5.txt', 17), ('results/q19_cap5.txt', 19)]:
        sets.append((fn, p, load_points(f'{ROOT}/{fn}')))
    for fn in sorted(glob.glob(f'{ROOT}/results/test_sets/*.txt')):
        sets.append((fn.replace(ROOT + '/', ''), 7, load_points(fn)))
    W = json.load(open(f'{ROOT}/notes/research/2026-12-10_wave3_elliptic/W3-elliptic/w_p11_C4_1_0.json'))
    pts11 = plane(11)[0]
    sets.append(('W3 w_p11_C4_1_0 (cubic + residual)', 11, [pts11[i] for i in W['S']]))
    for name, p, S in sets:
        d = stats(S, p, cache)
        mc = max_on_cubic(S, p, trials=300)
        base = []
        pts = cache[p][0]
        for r in range(Rsamp):
            sel = rng.choice(len(pts), d['n'], replace=False)
            base.append(stats([pts[i] for i in sel], p, cache))
        bk_ex = np.nanmean([b['n'] * b['k_ex'] for b in base])
        bk_all = np.nanmean([b['n'] * b['k_all'] for b in base])
        print(f"{name} p={p} maxcubic>={mc} :: {fmt(d)} || random same size: n*kappa exact3={bk_ex:.2f} all={bk_all:.2f}", flush=True)


if __name__ == '__main__':
    main()
