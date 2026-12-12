# Number of joins of the 97-point depth-3 closure (p = 41..61) -> explicit bound |Q_4| <= 97 + C(n_lines, 2),
# hence D(p) >= 5 once p^2+p+1 exceeds it.
import numpy as np
from pg import PG
for p in [41, 53, 61]:
    G = PG(p); Q = np.zeros(G.N, bool)
    for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]: Q[G.idx[G.normalize(v)]] = True
    for _ in range(3):
        L = G.I[:, Q].sum(1) >= 2; Q = Q | (G.I[L].sum(0) >= 2)
    L = G.I[:, Q].sum(1) >= 2; n = int(L.sum())
    rich = np.bincount(G.I[L][:, Q].sum(1))
    b = 97 + n*(n-1)//2
    print('p=%d |Q3|=%d joins=%d line-richness histogram=%s bound |Q4|<=%d -> D(p)>=5 for p>=%d'
          % (p, Q.sum(), n, {i:int(c) for i,c in enumerate(rich) if c}, b, int(b**0.5)+1))
