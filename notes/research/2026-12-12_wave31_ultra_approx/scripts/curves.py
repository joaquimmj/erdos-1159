"""Rich conics / cubics in S (test of a field-scale 'orchard => cubic' dichotomy).
For each S and a random control R of the same size: sample m random 5-subsets (conics) and
9-subsets (cubics) of S, take the curve through them when unique, count |S ∩ curve|.
usage: python3 curves.py q C m file ..."""
import sys, json, itertools
import numpy as np
import gf
rng = np.random.default_rng(7)

def monos(P, X, deg):
    mu = P.F['mu']
    exps = [(a, b, deg - a - b) for a in range(deg + 1) for b in range(deg + 1 - a)]
    cols = []
    for (a, b, c) in exps:
        v = np.ones(len(X), dtype=np.int64)
        for _ in range(a): v = mu[v, X[:, 0]]
        for _ in range(b): v = mu[v, X[:, 1]]
        for _ in range(c): v = mu[v, X[:, 2]]
        cols.append(v)
    return np.stack(cols, axis=1)

def nullvec(P, A):
    """A (r x n) over GF(q); return a nonzero null vector if the nullspace has dim exactly 1, else None."""
    ad, mu, ng, inv = P.F['ad'], P.F['mu'], P.F['neg'], P.F['inv']
    A = A.copy(); r, n = A.shape; piv = []; row = 0
    for col in range(n):
        nz = [i for i in range(row, r) if A[i, col]]
        if not nz: continue
        i = nz[0]; A[[row, i]] = A[[i, row]]
        A[row] = mu[inv[A[row, col]], A[row]]
        for k in range(r):
            if k != row and A[k, col]:
                A[k] = ad[A[k], ng[mu[A[k, col], A[row]]]]
        piv.append(col); row += 1
        if row == r: break
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1: return None
    f = free[0]; v = np.zeros(n, dtype=np.int64); v[f] = 1
    for i, c in enumerate(piv): v[c] = ng[A[i, f]]
    return v

def richness(P, S, deg, m):
    X = P.pts[S]; MS = monos(P, X, deg); ad, mu = P.F['ad'], P.F['mu']
    need = {2: 5, 3: 9}[deg]; best = 0; tot = []
    for _ in range(m):
        sub = rng.choice(len(S), need, replace=False)
        v = nullvec(P, MS[sub])
        if v is None: continue
        val = np.zeros(len(S), dtype=np.int64)
        for j in range(len(v)): val = ad[val, mu[MS[:, j], v[j]]]
        c = int((val == 0).sum()); tot.append(c); best = max(best, c)
    return best, float(np.mean(tot)) if tot else None

if __name__ == '__main__':
    q, C, m = map(int, sys.argv[1:4]); P = gf.Plane(q)
    for f in sys.argv[4:]:
        S = gf.read_set(f, P)
        for lab, T in ((f.split('/')[-1], S), ('random_control', sorted(rng.choice(P.N, len(S), replace=False).tolist()))):
            c2 = richness(P, T, 2, m); c3 = richness(P, T, 3, m)
            print(json.dumps(dict(label=lab, q=q, size=len(T), conic_max=c2[0], conic_mean=c2[1],
                                  cubic_max=c3[0], cubic_mean=c3[1], samples=m)), flush=True)
