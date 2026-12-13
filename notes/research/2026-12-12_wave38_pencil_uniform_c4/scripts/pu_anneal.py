"""Simulated annealing for pencil-uniform (U3) (1..4)-sets: O=(0:1:0) in S, each vertical
x=c carries exactly 2 affine points, l_inf carries O and slopes {0,1} (normalisation, memo 3.1).
Cost = sum over lines not through O of dist(load, [1,4]).  Search heuristic only.
usage: pu_anneal.py q seeds sweeps [K]   (K: max load, default 4)
"""
import sys, random, math, itertools
from plane import Plane

q, seeds, sweeps = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
K = int(sys.argv[4]) if len(sys.argv) > 4 else 4
P = Plane(q)
F = P.F
O = P.point((0, 1, 0))
pen = set(P.through[O])
pt = lambda x, y: P.point((x, y, 1))
inf = [P.point((1, 0, 0)), P.point((1, 1, 0))]   # slopes 0 and 1
pairs = list(itertools.combinations(range(q), 2))
lines_of = [[j for j in P.through[i] if j not in pen] for i in range(P.N)]


def cost_of(v):
    return (1 - v) if v < 1 else (v - K if v > K else 0)


best_overall = None
for seed in range(seeds):
    rnd = random.Random(seed)
    load = [0] * P.N
    for i in inf:
        for j in lines_of[i]:
            load[j] += 1
    col = [None] * q
    col[0] = (0, 1)
    for c in range(1, q):
        col[c] = rnd.choice(pairs)
    for c in range(q):
        for y in col[c]:
            for j in lines_of[pt(c, y)]:
                load[j] += 1
    cost = sum(cost_of(load[j]) for j in range(P.N) if j not in pen)
    T = 1.0
    best = cost
    steps = sweeps * q * q
    for it in range(steps):
        c = rnd.randrange(1, q)
        new = rnd.choice(pairs)
        old = col[c]
        if new == old:
            continue
        delta = {}
        for y in old:
            for j in lines_of[pt(c, y)]:
                delta[j] = delta.get(j, 0) - 1
        for y in new:
            for j in lines_of[pt(c, y)]:
                delta[j] = delta.get(j, 0) + 1
        d = sum(cost_of(load[j] + dv) - cost_of(load[j]) for j, dv in delta.items() if dv)
        if d <= 0 or rnd.random() < math.exp(-d / T):
            for j, dv in delta.items():
                load[j] += dv
            col[c] = new
            cost += d
            if cost < best:
                best = cost
            if cost == 0:
                break
        T = max(0.05, 1.0 * (1 - it / steps))
    S = [O] + inf + [pt(c, y) for c in range(q) for y in col[c]]
    ok = cost == 0
    print('q=%d K=%d seed=%d best=%d final=%d' % (q, K, seed, best, cost), 'FOUND' if ok else '')
    if ok:
        Sset = set(S)
        loads = [sum(1 for i in on if i in Sset) for on in P.L]
        assert min(loads) >= 1 and max(loads) <= K
        assert all(loads[j] == 3 for j in pen)
        print('S=', [P.pts[i] for i in S])
        break
    best_overall = best if best_overall is None else min(best_overall, best)
