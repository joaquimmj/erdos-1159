#!/usr/bin/env python3
"""Summaries of the census files: per-prime minimum cap of the general k-coset family (k <= 4), records, and the
calibration of the fixed-L lottery model (predicted log E0 at the observed best cap vs. observed hits).
usage: python3 analyze.py data/census_*.jsonl"""
import sys, json
from collections import defaultdict
from math import log, comb
sys.path.insert(0, __import__('os').path.dirname(__file__))
from lottery import predict

rows = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
byp = defaultdict(list)
for r in rows: byp[r['p']].append(r)
print('p | min cap (k<=4, general T) | source (m, k, T) | min cap with k <= 2 | lottery-predicted min cap (E0 >= 1/2)')
bands = defaultdict(lambda: defaultdict(int))
calib = []
for p in sorted(byp):
    rs = byp[p]
    hits = [r for r in rs if r['best']]
    b = min(hits, key=lambda r: (r['best'], r['k'])) if hits else None
    b2 = min([r['best'] for r in hits if r['k'] <= 2], default=None)
    pred = None
    for r in rs:
        h = {int(a.split(':')[0]): int(a.split(':')[1]) for a in r['Lhist']}
        for C in range(1, 13):
            pb, lE = predict(h, r['k'], C)
            # observed number of good translation classes ~ cum[C-1] / k ; predicted E0/k classes
            if r['k'] >= 2: calib.append((lE - log(r['k']), r['cum'][C - 1] / r['k'], r['p'], r['m'], r['k'], C))
            if r['k'] >= 2 and lE - log(r['k']) >= log(0.5):
                pred = C if pred is None else min(pred, C)
    band = (p // 250) * 250
    bands[band]['n'] += 1
    if b:
        for K in (5, 6, 7, 8, 9, 10):
            if b['best'] <= K: bands[band][K] += 1
    print(p, '|', b['best'] if b else '-', '|', (b['m'], b['k'], b['T']) if b else '', '|', b2, '|', pred)
print('\nband | #primes | #with min cap <= 5,6,7,8,9,10')
for band in sorted(bands):
    d = bands[band]
    print(f"{band}-{band+249} | {d['n']} | " + ' '.join(str(d[K]) for K in (5, 6, 7, 8, 9, 10)))
# calibration: bin by predicted log E0 (classes), compare mean observed classes
print('\ncalibration (all (p,m,k,C) cells): predicted ln E[classes] bin | cells | sum predicted | sum observed')
bins = defaultdict(lambda: [0, 0.0, 0.0])
from math import exp
for lE, obs, *_ in calib:
    if lE < -12: key = -12
    elif lE > 6: key = 6
    else: key = int(lE // 2) * 2
    bins[key][0] += 1; bins[key][1] += exp(min(lE, 30)); bins[key][2] += obs
for key in sorted(bins):
    n, sp, so = bins[key]
    print(f"[{key},{key+2}) | {n} | {sp:.3g} | {so:.3g}")
