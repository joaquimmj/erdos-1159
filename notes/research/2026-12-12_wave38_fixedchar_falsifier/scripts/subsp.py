import numpy as np, itertools
_cache = {}
def tables(n):
    if n not in _cache:
        pw = 3 ** np.arange(n); codes = np.arange(3 ** n); dig = (codes[:, None] // pw) % 3
        _cache[n] = (pw, dig)
    return _cache[n]
def max_subspace(coords, need3=True):
    if not coords: return -1, 0
    items = list(coords.items()); n = len(items[0][1]); pw, dig = tables(n)
    V = np.array([v for _, v in items], dtype=np.int64); Pid = np.array([P for P, _ in items])
    enc = lambda M: (M % 3) @ pw
    best = 0; cov = set(); found3 = False
    combos2 = np.array([(i, j) for i in range(3) for j in range(3)])
    combos3 = np.array([(i, j, k) for i in range(3) for j in range(3) for k in range(3)])
    for ai in range(len(V)):
        a = V[ai]; Dm = (V - a) % 3; Dc = enc(Dm); inD = np.zeros(3 ** n, bool); inD[Dc] = True
        lmask = (Dc != 0) & inD[enc(2 * Dm)]
        Ls = Dm[lmask]
        if len(Ls) == 0: continue
        best = max(best, 1)
        if len(Ls) < 2: continue
        I, J = np.triu_indices(len(Ls), 1)
        # plane points: i*v + j*w
        P = (combos2[:, 0][None, :, None] * Ls[I][:, None, :] + combos2[:, 1][None, :, None] * Ls[J][:, None, :]) % 3
        Pc = P @ pw
        ok = inD[Pc].all(1) & (np.array([len(set(r)) for r in Pc]) == 9)
        if not ok.any(): continue
        best = max(best, 2)
        code2pid = {int(c): int(Pid[k]) for k, c in enumerate(enc(V))}
        for row in Pc[ok]:
            for c in row:
                cov.add(code2pid[int(enc(dig[c] + a))])
        if need3 and not found3:
            for t in np.nonzero(ok)[0][:200]:
                v, w = Ls[I[t]], Ls[J[t]]
                Q = (combos3[:, 0][None, :, None] * v[None, None, :] + combos3[:, 1][None, :, None] * w[None, None, :]
                     + combos3[:, 2][None, :, None] * Ls[:, None, :]) % 3
                Qc = Q @ pw
                ok3 = inD[Qc].all(1) & (np.array([len(set(r)) for r in Qc]) == 27)
                if ok3.any(): found3 = True; break
    if found3: best = 3
    return best, len(cov)
