"""Brute-force check of Lemma M (conic moment identities), p odd prime, all smooth conics of PG(2,p):
  sum_E C(m_E,1) = s (p^4 - p^2),  sum_E C(m_E,2) = C(s,2) (p^3 - p^2),
  sum_E C(m_E,3) = (p-1)^2 (C(s,3) - sum_L C(n_L,3)),
  sum_E C(m_E,4) = (p-2) * #(4-subsets of S with no 3 collinear),
  sum_E C(m_E,5) = #(5-arcs of S)   (5-subsets with no 3 collinear),
where m_E = |S cap E| and n_L = |S cap L|. usage: python3 conic_moments.py p s seed"""
import sys, itertools
from math import comb
import numpy as np
from pgcore import all_points, eval_monos, index_of


def smooth_conics(p):
    P = all_points(p)
    out = []
    for a in itertools.product(range(p), repeat=6):
        if not any(a): continue
        k = next(i for i, x in enumerate(a) if x)
        if a[k] != 1: continue
        # monomial order of pgcore.monomials(2): need the matrix; build symmetric matrix from coefficient dict
        out.append(a)
    return np.array(out, dtype=np.int64)


def main():
    p, s, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    from pgcore import monomials
    mons = monomials(2)
    P = all_points(p); rng = np.random.default_rng(seed)
    S = P[rng.choice(len(P), s, replace=False)]
    F = smooth_conics(p)
    # nondegenerate iff det of the symmetric matrix (with 1/2 off-diagonal; p odd) is nonzero
    i2 = pow(2, p - 2, p)
    def det(c):
        M = np.zeros((3, 3), dtype=object)
        for coef, m in zip(c, mons):
            idx = [v for v in range(3) for _ in range(m[v])]
            if idx[0] == idx[1]: M[idx[0], idx[0]] += coef
            else:
                M[idx[0], idx[1]] += coef * i2; M[idx[1], idx[0]] += coef * i2
        return int((M[0,0]*(M[1,1]*M[2,2]-M[1,2]*M[2,1]) - M[0,1]*(M[1,0]*M[2,2]-M[1,2]*M[2,0]) + M[0,2]*(M[1,0]*M[2,1]-M[1,1]*M[2,0])) % p)
    F = np.array([c for c in F if det(c)])
    assert len(F) == p ** 5 - p ** 2, len(F)
    m = ((eval_monos(S, p, 2) @ F.T) % p == 0).sum(0)
    lhs = [int(sum(comb(int(x), k) for x in m)) for k in range(1, 6)]
    # line data
    nL = ((P @ S.T) % p == 0).sum(1)
    col3 = sum(comb(int(x), 3) for x in nL)
    def coll(a, b, c):
        return int(round(np.linalg.det(np.array([a, b, c], dtype=float)))) % p == 0 if False else (
            (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % p == 0)
    T = {t: coll(*S[list(t)]) for t in itertools.combinations(range(s), 3)}
    g4 = sum(1 for q in itertools.combinations(range(s), 4) if not any(T[t] for t in itertools.combinations(q, 3)))
    a5 = sum(1 for q in itertools.combinations(range(s), 5) if not any(T[t] for t in itertools.combinations(q, 3)))
    rhs = [s * (p ** 4 - p ** 2), comb(s, 2) * (p ** 3 - p ** 2), (p - 1) ** 2 * (comb(s, 3) - col3), (p - 2) * g4, a5]
    print('p=%d s=%d max m_E=%d' % (p, s, m.max()), 'lhs', lhs, 'rhs', rhs, 'OK' if lhs == rhs else 'FAIL')


if __name__ == '__main__':
    main()
