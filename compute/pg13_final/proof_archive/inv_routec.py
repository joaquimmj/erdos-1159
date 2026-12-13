#!/usr/bin/env python3
"""Route C inventory from the archived job logs results/q13_<ks>/xcc_<run>/job_*.txt (repo root).
For every case: kept items with an UNSAT line (last line per index), sum and max of the logged lemma count
('nodes' = number of LRAT lemmas written by xccl), sum of logged times, and the slowest items.
usage: python3 inv_routec.py [--items OUT.tsv]  (OUT.tsv: case idx nodes check_s sha16 row-fields)"""
import glob, os, sys, collections
rows = {}
for f in sorted(glob.glob('results/q13_*/xcc_*/job_*.txt')):
    run = f.split('/')[2]
    for l in open(f):
        if not l.startswith('XITEM\t'): continue
        x = l.rstrip('\n').split('\t')
        if len(x) < 14 or x[7] != 'UNSAT': continue
        rows[(x[1], int(x[2]))] = (int(x[9]), float(x[12]), float(x[13]), x[8], x[3:7], run)
by = collections.defaultdict(list)
for (c, i), v in rows.items(): by[c].append((i,) + v)
out = sys.argv[sys.argv.index('--items') + 1] if '--items' in sys.argv else None
if out:
    with open(out, 'w') as g:
        g.write('case\tidx\tnodes\tsearch_s\tcheck_s\tsha16_cnf\ttype\tpencil\tt\tZ\trun\n')
        for c in sorted(by, key=lambda c: tuple(map(int, c.split('-')))):
            for r in sorted(by[c]):
                g.write('\t'.join(map(str, [c, r[0], r[1], r[2], r[3], r[4]] + r[5] + [r[6]])) + '\n')
print('case\titems\tnodes_sum\tnodes_mean\tnodes_max\tcheck_h\tslowest_idx')
T = [0, 0, 0]
for c in sorted(by, key=lambda c: tuple(map(int, c.split('-')))):
    L = by[c]; n = sum(r[1] for r in L); h = sum(r[3] for r in L) / 3600
    s = max(L, key=lambda r: r[3])
    print(f'{c}\t{len(L)}\t{n}\t{n/len(L):.0f}\t{max(r[1] for r in L)}\t{h:.1f}\t{s[0]}')
    T[0] += len(L); T[1] += n; T[2] += h
print(f'total\t{T[0]}\t{T[1]}\t{T[1]/T[0]:.0f}\t-\t{T[2]:.0f}\t-')
