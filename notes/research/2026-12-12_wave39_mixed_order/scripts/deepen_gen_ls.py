"""More local-search (1..4)-sets for the profile test; written to ../data/ls_deepen/ (seeds from 100 on)."""
import os, sys, time, plane, sets
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'ls_deepen'); os.makedirs(out, exist_ok=True)
q, want, budget = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
P = plane.PG2(q); got = 0; t0 = time.time()
for seed in range(100, 400):
    if got >= want or time.time() - t0 > budget: break
    S = sets.local_search(P, 4, seed, steps=300000)
    if S is None: print(q, seed, 'fail', round(time.time()-t0), flush=True); continue
    got += 1
    with open(os.path.join(out, f'q{q}_C4_seed{seed}.txt'), 'w') as f:
        f.write(f'# PG(2,{q}) (1..4)-set by local search (sets.local_search), seed {seed}, {len(S)} points\n')
        for i in S: f.write('%d %d %d\n' % P.pts[i])
    print(q, seed, len(S), round(time.time()-t0), flush=True)
