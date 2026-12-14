"""Summarise out/all_invariants.jsonl per (q, C): sizes, load spectra, tangent histograms, Hilbert defects,
max conic, simple mod-p statistics.  usage: python3 summarise.py [stab]  (stab: stabilisers of <=3 reps per size<=22)"""
import json, sys, collections
import numpy as np
rows = [json.loads(l) for l in open('out/all_invariants.jsonl')]
G = collections.defaultdict(list)
for r in rows: G[(r['q'], r['C'])].append(r)
for k in sorted(G):
    R = G[k]; q, C = k; p = 3 if q == 9 else q
    print(f'== q={q} C={C}: {len(R)} minimal sets, sizes {sorted(collections.Counter(r["size"] for r in R).items())}')
    fps = collections.Counter((r['size'], tuple(r['spec']), tuple(r['tang_hist'])) for r in R)
    print('   distinct (size,spec,tang_hist) fingerprints:', len(fps))
    print('   min tangents/point over all sets:', min(min(r['tangents']) for r in R),
          ' mean tangents/point:', round(np.mean([np.mean(r['tangents']) for r in R]), 2))
    print('   size/q range:', round(min(r['size'] for r in R) / q, 2), round(max(r['size'] for r in R) / q, 2))
    hd = collections.Counter(tuple(r['hdefect']) for r in R)
    print('   Hilbert defect patterns (d=1..6):', hd.most_common(6))
    mc = [r['max_conic'] for r in R if 'max_conic' in r]
    if mc: print('   max points on a nondeg. conic:', sorted(collections.Counter(mc).items()))
    print('   fraction of points with t(P) = 0 mod p (mean):', round(np.mean([r['tang_mod_p0'] for r in R]), 3),
          ' T1 mod p:', sorted(collections.Counter(r['T1_mod_p'] for r in R).items()))
    # load spectrum mod p check: t_i
    sp = collections.Counter(tuple(x % p for x in r['spec'][1:]) for r in R)
    print('   spectrum mod p (t1..tC) most common:', sp.most_common(3))
    tg = collections.Counter(t for r in R for t in r['tangents'])
    print('   tangent-count distribution over all points:', sorted(tg.items()))
