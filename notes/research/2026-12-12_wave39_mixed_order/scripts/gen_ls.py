"""Generate local-search (1..C)-sets (several seeds) and store as coordinate files in ../data/ls/."""
import os, sys, plane, sets
out = os.path.join(os.path.dirname(__file__), '..', 'data', 'ls'); os.makedirs(out, exist_ok=True)
jobs = [tuple(map(int, a.split(","))) for a in sys.argv[1:]]
for q, C, nseeds in jobs:
    P = plane.PG2(q); got = 0
    for seed in range(40):
        if got >= nseeds: break
        S = sets.local_search(P, C, seed, steps=300000 if q < 20 else 1500000)
        if S is None: continue
        got += 1
        with open(os.path.join(out, f'q{q}_C{C}_seed{seed}.txt'), 'w') as f:
            f.write(f'# PG(2,{q}) (1..{C})-set by local search, seed {seed}, {len(S)} points\n')
            for i in S: f.write('%d %d %d\n' % P.pts[i])
        print(q, C, seed, len(S), flush=True)
