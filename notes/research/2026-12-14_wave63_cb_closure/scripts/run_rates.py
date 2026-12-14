"""Batch of grid-closure rates (out/rates.tsv). About 3-6 minutes, 1 core."""
import os, glob, sys
from grid_rate import run
R = '/home/user/erdos-1159'
W52 = R + '/notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses'
SW = R + '/notes/research/2026-12-11_sweep_p41_151/witnesses'
jobs = [
    ('q9_baer', 9, 'baer'), ('q9_herm', 9, 'herm'),
    ('q27_halfgraph', 27, 'halfgraph'), ('q27_twograph', 27, 'twograph'),
    ('q243_halfgraph', 243, 'halfgraph'), ('q243_twograph', 243, 'twograph'),
    ('p7_cap4', 7, R + '/results/q7_cap4.txt'), ('p11_cap4', 11, R + '/results/q11_cap4.txt'),
    ('p17_cap5', 17, R + '/results/q17_cap5.txt'), ('p19_cap5', 19, R + '/results/q19_cap5.txt'),
    ('p31_C6_anneal', 31, R + '/notes/research/2026-12-12_wave30_incidence/out/anneal_p31_C6.txt'),
    ('p101_cubic', 101, 'cubic:1,3'), ('p101_random202', 101, 'random:202'),
    ('p139_random420', 139, 'random:420'),
]
for p in (59, 71, 103, 113, 139):
    jobs.append((f'p{p}_K7', p, f'{SW}/p{p}_K7.txt'))
for f in sorted(glob.glob(W52 + '/*_f1_r0.txt')):
    b = os.path.basename(f)[:-4]
    jobs.append((b, int(b.split('_')[0][1:]), f))
for p, f in ((71, W52 + '/p71_C7_f1_r0.txt'), (139, W52 + '/p139_C9_f1_r0.txt')):
    jobs.append((f'p{p}_witness_union_cubic', p, f'union:{f}:1,3'))
    jobs.append((f'p{p}_cubic_alone', p, 'cubic:1,3'))
out = open(os.path.join(os.path.dirname(__file__), '..', 'out', 'rates.tsv'), 'w')
for lab, q, spec in jobs:
    out.write(run(lab, q, spec, 300000, 7) + '\n'); out.flush()
