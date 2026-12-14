"""q = 27: count level sets that are cosets of a subgroup of order 9 (|U| = 9, |U+U| = 9)."""
import json
import numpy as np
from plane import make_plane
from sets import two_graph
from levelsets import analyse
Pl = make_plane(27)
ls = json.load(open('../out/ls_sets.json'))
rng = np.random.default_rng(2)
pts = np.arange(Pl.n)
for name, S in [('twograph', two_graph(Pl)), ('ls72', ls['q27_C7_s72_seed0']), ('ls80', ls['q27_C7_s80_seed0']),
                ('random54', rng.choice(Pl.n, 54, replace=False)), ('random80', rng.choice(Pl.n, 80, replace=False))]:
    r = analyse(Pl, S, pts)
    k, s = r[:, 0], r[:, 1]
    print(name, 'coset9:', int(((k == 9) & (s == 9)).sum()), 'coset18-type(|U|=18,|U+U|=18):', int(((k == 18) & (s == 18)).sum()),
          'k>=6 & s<2k-1:', int(((k >= 6) & (s < 2 * k - 1)).sum()), 'of', len(r))
