import numpy as np
from level2 import Level2
from algebra import blockdiag, Lmats
L2 = Level2(7, verbose=False)
Us = blockdiag(L2.P, L2.sizes)
print('block sizes', [U.shape[1] for U in Us], 'sum m^2', sum(U.shape[1]**2 for U in Us), 'd', L2.d)
rng = np.random.default_rng(3)
for t in range(5):
    tys = sorted(set(L2.types), key=str); yv = {x: rng.normal() for x in tys}
    Lc = sum(yv[t]*Li for t, Li in zip(L2.types, L2.L)); Lc = (Lc+Lc.T)/2
    e_full = np.linalg.eigvalsh(Lc)
    e_bl = np.concatenate([np.linalg.eigvalsh(U.T@Lc@U) for U in Us])
    print(e_full.min(), e_bl.min(), max(np.min(np.abs(e_full-e)) for e in e_bl), max(np.min(np.abs(e_bl-e)) for e in e_full))
