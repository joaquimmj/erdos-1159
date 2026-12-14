"""Count X-patterns X in F_p^8 (affine directions; cube vertices) by d = dim D(X) = 8 - dim(A + X A), and classify
the d >= 2 patterns: 'face' = X depends on two coordinates only (or fewer), 'other' = the rest.
usage: python3 xstrata.py p"""
import sys, itertools
import numpy as np
from wsum_check import rank_mod_p, ONE_EPS, CUBE
p = int(sys.argv[1])
cnt = {}; ex = {}
allX = np.array(list(itertools.product(range(p), repeat=8)))
for i in range(0, len(allX), 200000):
    X = allX[i:i + 200000]
    M = np.concatenate([X[:, :, None] * ONE_EPS[None], np.ones((len(X), 1, 1), int) * ONE_EPS[None]], axis=2)
    d = 8 - rank_mod_p(M, p)
    # face test: X invariant under flipping coordinate i for some i
    from wsum_check import FLIP
    face = np.zeros(len(X), bool)
    for k in range(3):
        face |= np.all(X[:, FLIP[k]] == X, axis=1)
    for dd in np.unique(d):
        for fc in (False, True):
            m = (d == dd) & (face == fc)
            if m.any():
                key = (int(dd), 'face' if fc else 'other')
                cnt[key] = cnt.get(key, 0) + int(m.sum())
                if key not in ex:
                    ex[key] = X[m][0].tolist()
for k in sorted(cnt):
    print(p, k, cnt[k], 'log_p=%.2f' % (np.log(cnt[k]) / np.log(p)), 'example', ex[k])
