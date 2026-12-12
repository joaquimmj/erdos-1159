import json, sys, time
import numpy as np
from plane import make_plane
from sets import anneal
out = {}
for q, C, sizes in [(7, 4, [14, 16]), (9, 4, [18, 20]), (11, 4, [22, 24]), (13, 5, [26, 30]), (17, 5, [34, 40]),
                    (19, 6, [38, 44]), (23, 6, [46, 52]), (27, 6, [56, 64]), (29, 6, [60, 70]), (31, 6, [64, 74])]:
    Pl = make_plane(q)
    for s in sizes:
        for seed in range(3):
            t = time.time()
            S = anneal(Pl, C, s, seed, iters=150000)
            if S is not None:
                ld = Pl.loads(S)
                assert ld.min() >= 1 and ld.max() <= C
                out[f"q{q}_C{C}_s{s}_seed{seed}"] = [int(x) for x in S]
                print(q, C, s, seed, 'found', round(time.time() - t, 1), flush=True)
                break
            print(q, C, s, seed, 'fail', round(time.time() - t, 1), flush=True)
json.dump(out, open('../out/ls_sets.json', 'w'))
