"""Brute-force check at small q: the full Gram-type matrix M (all line events) has the same
nonzero spectrum (as a set) as the regular representation D^1/2 L(m) D^-1/2."""
import itertools, sys
import numpy as np
from typealg import TypeAlgebra, transpose
q, C = int(sys.argv[1]), int(sys.argv[2])
A = TypeAlgebra(q, C); A.structure()
P = A.P
idxs = [(L, frozenset(a)) for L in range(P.N) for k in range(1, C + 1) for a in itertools.combinations(P.lines[L].tolist(), k)]
n = len(idxs)
rng = np.random.default_rng(1)
R = len(A.T); g = rng.standard_normal(R)
# random element of the form B^T B is PSD: use m = sym random, then compare spectra
m = g.copy()
for t, i in A.idx.items(): m[A.idx[transpose(t)]] = m[i]
TT = np.array([[A.idx[A.type_of(X, Z)] for Z in idxs] for X in idxs])
M = m[TT]
ev_full = np.linalg.eigvalsh(M)
ev_reg = np.linalg.eigvalsh(A.sym_left(m))
def uniq(v):
    v = np.sort(v); out = [v[0]]
    for x in v[1:]:
        if abs(x - out[-1]) > 1e-7 * max(1, abs(x)): out.append(x)
    return np.array(out)
u1, u2 = uniq(ev_full), uniq(ev_reg)
print('dim full', n, 'distinct eigenvalues full', len(u1), 'regular', len(u2))
print('max mismatch', max(min(abs(a - b) for b in u2) for a in u1), max(min(abs(a - b) for b in u1) for a in u2))
