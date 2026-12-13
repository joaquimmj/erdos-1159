"""BR-7 instance 3, bounds version (the exact syndrome-decoding ILP of f3_szonyi_weiner.py does not close
within 180 s already at q = 7; see out/f3_ilp_attempt_q7.txt).
For each set X: counting lower bound cb = min_k ceil(#{L : n_L != k mod r}/(q+1)) on delta_SW(X), and upper bounds
ub0 = |X| (k = 0, empty set), ub1 = min_l |X \\ l| + (q+1 - |X cap l|) (k = 1, one line), ub3 = distance to the
multiset sum of 3 lines (k = 3) when X is NT (= 3), and 0 when every load is already = 1 mod r.
Usage: python3 f3_bounds.py"""
import numpy as np
from common import *
rng = np.random.default_rng(58)
print('# set q r |X| : cb / ub (min of ub0, ub1, ub_1modr) for W, NT, RW, DM')
for q, C, name, src in witnesses(29):
    P = PG2(q); S = load(P, src); r = P.F.p
    dm, dist = degree_matched(P, S, rng, lines=False, iters=30000)
    sets = {'W': S, 'NT': NT_points(P), 'RW': sorted(rng.choice(P.N, len(S), replace=False).tolist()), 'DM': dm}
    out = []
    for sn, X in sets.items():
        n = P.loads(X)
        cb = min(int(np.ceil(np.sum((n - k) % r != 0) / (q + 1))) for k in range(r))
        ub = min(len(X), min(len(X) - n[l] + q + 1 - n[l] for l in range(P.N)))
        if np.all(n % r == 1 % r): ub = 0
        if sn == 'NT': ub = min(ub, 3)
        out.append('%s=%d..%d' % (sn, cb, ub))
    print('%-14s q=%2d r=%d |S|=%3d  %s   (DM-L1=%d)' % (name, q, r, len(S), '  '.join(out), dist), flush=True)
