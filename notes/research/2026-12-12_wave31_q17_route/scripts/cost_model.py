#!/usr/bin/env python3
"""Cost model for the xcc route at q = 17 (heuristic; every constant is a measurement on 1 core or a q = 13 ratio).
items_kept(case): out/prune17.txt (solver-only P0-type pruning; exact Burnside item counts).
item search nodes: (C(16,3))^ncol * mean(sub-item search nodes) / OVER[ncol]  (out/cal17.txt, out/hard17.txt, out/more17.txt);
  a timed-out sub-item counts as CAP*RATE nodes (so the estimate is a LOWER bound for that case, marked '>=').
OVER[2] measured on one full 10-31 item (seed 1): 560^2 * mean / actual = 16.1 (W10-q17 measured 11 on another run).
OVER[3]: out/cal17_ncol3.txt if present, else OVER[2]**1.5 (guess).
RATE: 116,889,374 search nodes in 358 s (full 10-31 item, local, nice 19) = 3.26e5 nodes/s.
F: end-to-end Actions time (search + both LRAT checkers, the paper's Table repro-cost) / local search-only time,
   q = 13 case 9-30: 56.8 s (Actions mean over kept items) / 26.2 s (local mean over 4 random items) = 2.2.
KEEP: D1o+R11d keeps ~0.70 of the items at q = 13 (8-30: 39,100/56,100; 7-27: 179,960/258,720); assumed at q = 17.
usage: cost_model.py outdir"""
import sys, re, statistics as S, os
from math import comb
d = sys.argv[1]; p = 17; Z = comb(p-1, 3)
RATE = 116889374/358.17; F = 56.8/26.2; KEEP = 0.70; CAP = 30.0
OVER = {2: 560**2*6016.25/116889374}
f3 = os.path.join(d, 'cal17_ncol3.txt')
if os.path.exists(f3):
    v = [int(x) for x in re.findall(r'ncol=3 sub=\d+ rc=0 wall=\S+ search-nodes=(\d+)', open(f3).read())]
    OVER[3] = Z**3*S.mean(v)/116889374
else: OVER[3] = OVER[2]**1.5
kept = {}
for l in open(os.path.join(d, 'prune17.txt')):
    m = re.match(r'(\d+-\d+) .*-> ([\d,]+)', l)
    if m: kept[m[1]] = int(m[2].replace(',', ''))
samp = {}
for fn in ('cal17.txt', 'hard17.txt', 'more17.txt'):
    fp = os.path.join(d, fn)
    if not os.path.exists(fp): continue
    for l in open(fp):
        m = re.match(r'17 (\d+-\d+) \S+ seed=\d+ ncol=(\d) sub=\d+ rc=(\S+) wall=\S+ search-nodes=(\S+)', l)
        if not m or m[2] == '0': continue
        c, nc = m[1], int(m[2])
        if m[3] == '0': x, lb = int(m[4]), False
        elif m[3] in ('TO', '124'): x, lb = CAP*RATE, True
        else: continue
        samp.setdefault((c, nc), []).append((x, lb))
full = {'10-31': 116889374}
rows = []; tot = 0; totlb = False; unk = []
for c in sorted(kept, key=lambda c: (int(c.split('-')[1]), int(c.split('-')[0]))):
    est = None
    if c in full: est, n, lb, src = full[c], 1, False, 'full item'
    else:
        for nc in (2, 3):
            if (c, nc) in samp:
                v = samp[(c, nc)]; est = Z**nc*S.mean(x for x, _ in v)/OVER[nc]; n = len(v); lb = any(b for _, b in v); src = f'ncol={nc}'
    if est is None: unk.append(c); continue
    sec = est/RATE*F; ch = kept[c]*KEEP*sec/3600; tot += ch; totlb |= lb
    rows.append((c, kept[c], n, src, est, sec, ch, lb))
print(f'OVER2={OVER[2]:.1f} OVER3={OVER[3]:.1f} RATE={RATE:.3g}/s F={F:.2f} KEEP={KEEP}')
print('case  items_kept  samples  src  est_item_nodes  est_item_s(Actions,end-to-end)  case_core_h')
for c, it, n, src, e, sec, ch, lb in rows:
    print(f'{c:6s} {it:>10,} {n:>3} {src:9s} {"≥" if lb else " "}{e:9.2e} {sec:10.3g} {ch:12.3g}')
print(f'TOTAL over {len(rows)} sampled cases: {"≥ " if totlb else ""}{tot:.3g} core-hours (= {tot/4:.3g} 4-core job-hours); unsampled: {unk}')
