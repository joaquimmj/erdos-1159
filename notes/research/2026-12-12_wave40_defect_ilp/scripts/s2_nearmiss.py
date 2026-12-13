"""Near-miss cap-4 sets at p = 17, 19 (local search; there is no known cap-4 blocking set at these p).
Cost = 3 #(0-lines) + sum (load-4)_+^2, |S| = s fixed, swap moves with a small uphill probability
(same objective as W32-target-cap4/deepen_scripts/cube_counts.py, own code and seeds).
Theorem A2 is local to the pencils of M' (it uses loads in [1,4] only on lines through R_m, m in M'), so these
sets are legitimate test objects on their clean pencils.  Writes ../data/nearmiss_p{p}_s{s}_seed{k}.txt."""
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import common

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def search(q, s, secs, seed):
    G = common.plane(q); N = G.N; rnd = random.Random(seed)
    ptl = [np.nonzero(G.I[:, x])[0] for x in range(N)]
    S = set(rnd.sample(range(N), s)); ld = G.loads(sorted(S)).astype(int)
    cl = lambda x: 3 if x == 0 else (x - 4) ** 2 if x > 4 else 0
    cost = sum(cl(x) for x in ld); best = (cost, set(S)); t0 = time.time()
    while time.time() - t0 < secs and best[0] > 0:
        a = rnd.choice(tuple(S)); b = rnd.randrange(N)
        if b in S:
            continue
        la, lb = ptl[a], ptl[b]
        d = 0
        for j in la: d += cl(ld[j] - 1) - cl(ld[j])
        ld[la] -= 1
        for j in lb: d += cl(ld[j] + 1) - cl(ld[j])
        if d <= 0 or rnd.random() < 0.03 * 0.5 ** d:
            ld[lb] += 1; S.remove(a); S.add(b); cost += d
            if cost < best[0]:
                best = (cost, set(S))
        else:
            ld[la] += 1
    return best


if __name__ == '__main__':
    for q, s in ((17, 36), (19, 41)):
        for seed in (1, 2):
            c, S = search(q, s, 75, 1000 * q + seed)
            G = common.plane(q); ld = G.loads(sorted(S))
            spec = {int(k): int(v) for k, v in zip(*np.unique(ld, return_counts=True))}
            fn = os.path.join(OUT, f'nearmiss_p{q}_s{s}_seed{seed}.txt')
            with open(fn, 'w') as f:
                f.write(f'# PG(2,{q}) near-miss cap-4 set, s = {s}, cost {c}, spectrum {spec}\n')
                for x in sorted(S):
                    f.write(' '.join(map(str, G.P[x])) + '\n')
            print(q, s, seed, 'cost', c, 'spectrum', spec, flush=True)
