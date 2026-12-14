"""Plain local search for a (1..C)-set in PG(2,p) with no symmetry imposed (to have a non-invariant
witness for the class statistics).  Cost = #empty lines + sum (x_L - C)_+.  Usage: anneal.py p C seed steps
Writes the set (projective triples) to ../out/anneal_p<p>_C<C>.txt if a zero-cost set is found."""
import sys
import numpy as np
from plane import GF, Plane

p, C, seed, steps = (int(a) for a in sys.argv[1:5])
Pl = Plane(GF(p)); n = Pl.n; LP = Pl.LP
rng = np.random.default_rng(seed)
ind = (rng.random(n) < 2.6 / p).astype(np.int64)
x = Pl.loads(ind)
def cost_lines(v):
    return (v == 0).astype(np.int64) + np.maximum(v - C, 0)
cost = int(cost_lines(x).sum())
T = 0.6
for it in range(steps):
    if cost == 0:
        break
    # pick a bad line, then a point on it (add if empty, remove an S point if overfull)
    bad = np.where((x == 0) | (x > C))[0]
    L = bad[rng.integers(len(bad))]
    pts = LP[L]
    cand = pts[ind[pts] == 0] if x[L] == 0 else pts[ind[pts] == 1]
    P = cand[rng.integers(len(cand))]
    lines = LP[P]
    d = 1 - 2 * ind[P]
    new = x[lines] + d
    delta = int(cost_lines(new).sum() - cost_lines(x[lines]).sum())
    if delta <= 0 or rng.random() < np.exp(-delta / T):
        ind[P] += d; x[lines] = new; cost += delta
    T = max(0.05, T * 0.99995)
print('p', p, 'C', C, 'cost', cost, 'size', int(ind.sum()), 'steps', it)
if cost == 0:
    with open(f'../out/anneal_p{p}_C{C}.txt', 'w') as f:
        f.write(f'# PG(2,{p}) (1..{C})-set, {int(ind.sum())} points, plain local search seed {seed}, no symmetry\n')
        for i in np.where(ind == 1)[0]:
            f.write('%d %d %d\n' % Pl.coords(int(i)))
