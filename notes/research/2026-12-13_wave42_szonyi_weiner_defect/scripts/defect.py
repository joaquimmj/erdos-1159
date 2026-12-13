"""Defect statistics of a (1..4)-set S in PG(2,q).

Notation: x_L = |L n S|, defect lines = lines with x_L in {2,3}, weight w(2)=2, w(3)=1,
e_X = sum_{L ni X} w(x_L) = 2 n2(X) + n3(X), d_X = n2(X) + n3(X), F = t2 + t3.
v_L = (1 - x_L) mod 3: the mod-3 defect vector (zero on tangents and 4-secants).
"""
import itertools
import numpy as np


def basic(P, S):
    q = P.q
    x = P.loads(S)
    s = len(S)
    t = {k: int((x == k).sum()) for k in range(0, q + 2) if (x == k).any()}
    inS = P.indicator(S)
    n = {k: P.inc[x == k].sum(0).astype(int) for k in range(1, max(x) + 1)}
    d = n.get(2, 0) + n.get(3, 0)
    e = 2 * n.get(2, 0) + n.get(3, 0)
    return dict(q=q, s=s, u=s - 2 * q, x=x, t=t, inS=inS, n=n, d=np.asarray(d), e=np.asarray(e),
                F=t.get(2, 0) + t.get(3, 0), cap=int(x.max()), minload=int(x.min()))


def mod3_vector(P, x):
    v = (1 - x) % 3
    sums = (P.inc[v == 1].sum(0) + 2 * P.inc[v == 2].sum(0)) % 3
    return v, sums


def pencil_combination(P, v, d, max_centres=7, slack=3):
    """Try v = sum_j lam_j [pencil of C_j] (mod 3) with C_j among the points of largest d.
    Returns (list of (point, lam)) of minimum size, or None."""
    q = P.q
    order = np.argsort(-d, kind='stable')
    cand = [int(i) for i in order[:max_centres] if d[i] >= q + 1 - slack]
    pen = {c: P.inc[:, c].astype(int) for c in cand}
    target = v.astype(int)
    for k in range(0, len(cand) + 1):
        for comb in itertools.combinations(cand, k):
            for lam in itertools.product((1, 2), repeat=k):
                w = np.zeros(P.N, dtype=int)
                for c, l in zip(comb, lam):
                    w += l * pen[c]
                if np.array_equal(w % 3, target):
                    return [(c, l) for c, l in zip(comb, lam)]
    return None


def collinear(P, pts):
    if len(pts) < 3:
        return True
    M = P.inc[:, list(pts)].all(1)
    return bool(M.any())
