# Random "balanced polychromatic" colourings of PG(2,q): colour every point uniformly
# with one of k colours; record, over all (line, colour) pairs, the minimum and the
# maximum load.  A trial succeeds if the minimum is >= 1 (every colour class is a
# blocking set); its cap is the maximum load.  This is the random side of
# Proposition 2 in memo.md (k = Theta(q / ln q) colours, caps O(ln q)).
# usage: nice -n 19 python3 balanced.py
import numpy as np, math
from pg import PG

rng = np.random.default_rng(20261212)
print('q  k  trials  successes  best_cap  mean_cap(succ)  ln q')
for q in [7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 37, 41]:
    G = PG(q); N = G.N; Lp = np.array(G.Lpts)  # N x (q+1)
    best = {}
    for k in range(2, q + 2):
        succ = []; T = 200
        for t in range(T):
            col = rng.integers(0, k, N)
            lc = col[Lp]                                   # N x (q+1)
            cnt = np.stack([(lc == j).sum(1) for j in range(k)], 1)
            if cnt.min() >= 1:
                succ.append(cnt.max())
        if succ:
            best[k] = (T, len(succ), min(succ), float(np.mean(succ)))
    kmax = max(best)
    for k in sorted(best):
        if k == kmax or k in (2, 3):
            T, ns, bc, mc = best[k]
            print(q, k, T, ns, bc, round(mc, 2), round(math.log(q), 2))
