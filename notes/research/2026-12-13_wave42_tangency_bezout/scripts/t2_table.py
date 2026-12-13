"""Tables for memo.md from data/tw*.json: per (set, mode) the unweighted mean load, random-H and greedy-H weighted
excess per direction, the random-tangent baseline, per-line greedy gain vs kernel dimension, and the singular /
horizontal / tangent-at-A classification of secant points by secant size."""
import os, json, sys
import numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
rows_out = []
for fn in ('tw.json', 'tw_allR.json', 'tw_cap5.json'):
    path = os.path.join(D, fn)
    if not os.path.exists(path):
        continue
    for key, v in json.load(open(path)).items():
        sm, rows = v['summary'], v['rows']
        # greedy gain over the mean random excess, against dimK - 1, per line
        over = 0; nl = 0; gains = []
        for r in rows:
            if not r['greedy'] or not r['random']:
                continue
            g = r['greedy']['saw'] - r['greedy']['sa']
            rm = np.mean([x['saw'] - x['sa'] for x in r['random']])
            gains.append(g - rm); nl += 1
            if g - rm > r['dimK'] - 1:
                over += 1
        cls = sm['cls_random']
        tot = sum(sum(d.values()) for d in cls.values())
        frac = {k: round(sum(d.values()) / tot, 3) for k, d in cls.items()}
        # tangency at A among points with horizontal-forced multiplicity is impossible; report n = 3 split
        n3 = {k: d.get('3', 0) for k, d in cls.items()}
        n3t = sum(n3.values()) or 1
        rows_out.append((sm['label'], sm['q'], sm['C'], sm['mode'], sm['lines'], sm['mean_nM'], sm['mean_h0'], sm['mean_dimK'],
                         sm['mean_abar'], sm['rand_tbar_mean'], sm['rand_tbar_max'], sm['baseline_tbar'],
                         sm['greedy_tbar_mean'], sm['min_T_need'], sm['greedy_T_max'], sm['max_aw_over_Ch'],
                         sm['fill_unw_mean'], sm['fill_w_rand_mean'], sm['rel_shift_mean'],
                         round(float(np.mean(gains)), 2) if gains else None, f'{over}/{nl}', frac,
                         {k: round(v / n3t, 2) for k, v in n3.items() if v}))
hdr = ('set', 'q', 'C', 'M\'', 'lines', '|M\'|', 'h0', 'dimK', 'a_bar', 'tbar rand', 'tbar rand max', 'baseline',
       'tbar greedy', 'min T_need', 'max T greedy', 'max a^w_m/(Ch)', 'fill unw', 'fill w', 'tbar/(a_bar-h)',
       'greedy gain', 'gain > dimK-1', 'classes', 'n=3 classes')
print('| ' + ' | '.join(hdr) + ' |')
print('|' + '---|' * len(hdr))
for r in rows_out:
    print('| ' + ' | '.join(str(x) for x in r) + ' |')
