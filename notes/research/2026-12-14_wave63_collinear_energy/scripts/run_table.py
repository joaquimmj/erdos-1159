"""Run incstats on cubic near-STS, the exact planar STS(19) at p=11, and the wave-63 grid_truth
annealed near-STS (read-only paths).  Output: ../out/table.tsv"""
import glob, os, json, time
from incstats import stats, elliptic, load
R = '/home/user/erdos-1159/notes/research'
rows = []
rows.append(stats(load(R + '/2026-12-10_wave4_fp_greentao/W4-fp-greentao/ksttg_p11_19.txt'), 11, 'STS19_exact'))
for p, a, b in [(11, 1, 1), (23, 1, 1), (31, 1, 3), (43, 1, 1), (53, 2, 3), (71, 1, 1), (101, 1, 1)]:
    rows.append(stats(elliptic(p, a, b), p, f'E_{a}_{b}'))
files = sorted(glob.glob(R + '/2026-12-14_wave63_grid_truth/out/sets/A_*_s1.txt')) + \
        sorted(glob.glob(R + '/2026-12-14_wave63_grid_truth/out/sets/C1_*.txt'))
for f in files:
    base = os.path.basename(f)
    p = int(base.split('_p')[1].split('_')[0].split('.')[0])
    U = load(f)
    rows.append(stats(U, p, base[:-4]))
keys = list(rows[0].keys())
with open('../out/table.tsv', 'w') as fh:
    fh.write('\t'.join(keys) + '\n')
    for r in rows:
        fh.write('\t'.join(str(r.get(k, '')) for k in keys) + '\n')
        print(r, flush=True)
