import json, time
from plane import make_plane
from sets import anneal
out = json.load(open('../out/ls_sets.json'))
for q, C, s in [(27, 7, 72), (27, 7, 80), (31, 7, 80), (9, 5, 22)]:
    Pl = make_plane(q)
    for seed in range(4):
        S = anneal(Pl, C, s, seed, iters=300000)
        if S is not None:
            ld = Pl.loads(S); assert ld.min() >= 1 and ld.max() <= C
            out[f"q{q}_C{C}_s{s}_seed{seed}"] = [int(x) for x in S]; print(q, C, s, 'found', flush=True); break
        print(q, C, s, seed, 'fail', flush=True)
json.dump(out, open('../out/ls_sets.json', 'w'))
