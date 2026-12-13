"""Random greedy (0..C)-sets (C = 5, s = 5p/2), the starting distribution of the adversary: Rgen mean, sd, max.
usage: nice -n 19 python3 baseline.py OUT.jsonl"""
import sys, json
import numpy as np
from engine import strata, dual_load
from adversary import geometry
rng = np.random.default_rng(99)
out = open(sys.argv[1], 'a')
for p in (11, 13, 17, 19, 23, 29, 31, 37, 41, 47):
    pts, pl = geometry(p); N = len(pts); s = 5 * p // 2; C = 5
    R = []
    for k in range(10):
        load = np.zeros(N, int); S = []
        for i in rng.permutation(N):
            if load[pl[i]].max() < C:
                S.append(pts[i]); load[pl[i]] += 1
                if len(S) == s:
                    break
        R.append(strata(dual_load(S, p))['Rgen'])
    R = np.array(R)
    rec = dict(p=p, C=C, s=s, n=len(R), mean=float(R.mean()), sd=float(R.std()), max=float(R.max()))
    out.write(json.dumps(rec) + '\n'); out.flush(); print(rec, flush=True)
