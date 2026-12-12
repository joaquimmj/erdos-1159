import numpy as np, time
from level2 import Level2
L2 = Level2(5)
print(L2.d, set(L2.types))
rng = np.random.default_rng(1)
tys = sorted(set(L2.types), key=str)
for trial in range(3):
    yv = {t: rng.normal() for t in tys}
    c = np.array([yv[t] for t in L2.types])
    Lc = sum(ci*Li for ci, Li in zip(c, L2.L))
    # direct
    X = L2.X; n = len(X)
    M = np.zeros((n, n))
    for i, x in enumerate(X):
        for j, y in enumerate(X):
            M[i, j] = c[L2.label(x, y)]
    print('sym', np.abs(M-M.T).max(), np.abs(Lc-Lc.T).max())
    ev = np.linalg.eigvalsh(M); el = np.linalg.eigvals(Lc)
    print(ev.min(), el.real.min(), ev.max(), el.real.max())
    # each eigenvalue of Lc should be an eigenvalue of M
    print(max(np.min(np.abs(ev - e)) for e in el))
