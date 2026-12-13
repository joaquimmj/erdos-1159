"""Exact load laws of split-torus-invariant sets in PG(2,p) and the full 'root-product' model.

Curves: C_kappa = {(kappa^u a^s, kappa^v a^t) : a in F_p^*}, s v - t u = 1 (canonical base points).
Profile: dict kappa -> set B_kappa of classes in Z_e (class of a = dlog(a) mod e).
Generic lines y = alpha x + beta, alpha beta != 0.

Model nu (Theorem B-infinity of the memo): line class r uniform in Z_e; per curve independent
Frobenius sigma_c uniform in S_t; rational roots of a curve that is not fully split carry iid uniform
classes; a fully split curve carries t classes uniform on {x_1+..+x_t = r - v*dlog(kappa)}.
"""
import numpy as np
from math import factorial
from itertools import permutations

def prim_root(p):
    n = p - 1
    fs = [q for q in range(2, n + 1) if n % q == 0 and all(q % d for d in range(2, int(q**0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, n // q, p) != 1 for q in fs):
            return g

def uv(s, t):
    for u in range(0, t + 1):
        if (1 + t * u) % s == 0:
            return u, (1 + t * u) // s
    raise ValueError

def dlog_table(p):
    g = prim_root(p)
    dl = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        dl[x] = k
        x = x * g % p
    return g, dl

def actual_hist(p, s, t, e, profile, dl=None, g=None, chunk=400):
    """Exact histogram of loads of S_0 over all generic lines. Returns counts array."""
    if dl is None:
        g, dl = dlog_table(p)
    u, v = uv(s, t)
    a_all = np.arange(1, p, dtype=np.int64)
    pts = []
    for kap, B in profile.items():
        cls = dl[a_all] % e
        mask = np.isin(cls, np.array(sorted(B), dtype=np.int64))
        a = a_all[mask]
        x = pow(kap, u, p) * pow_arr(a, s, p) % p
        y = pow(kap, v, p) * pow_arr(a, t, p) % p
        pts.append(np.stack([x, y], 1))
    pts = np.concatenate(pts) if pts else np.zeros((0, 2), dtype=np.int64)
    load = np.zeros(p * p, dtype=np.int64)
    alph = np.arange(1, p, dtype=np.int64)
    for i in range(0, len(pts), chunk):
        P = pts[i:i + chunk]
        beta = (P[:, 1][:, None] - alph[None, :] * P[:, 0][:, None]) % p
        idx = (alph[None, :] * p + beta).ravel()
        load += np.bincount(idx, minlength=p * p)
    L = load.reshape(p, p)[1:, 1:]
    return np.bincount(L.ravel())

def pow_arr(a, k, p):
    r = np.ones_like(a)
    for _ in range(k):
        r = r * a % p
    return r

def fix_dist(t):
    """distribution of number of fixed points of uniform sigma in S_t, as dict f->prob"""
    from collections import Counter
    c = Counter(sum(1 for i, x in enumerate(pm) if i == x) for pm in permutations(range(t)))
    n = factorial(t)
    return {f: c[f] / n for f in c}

def curve_law_given_R(t, e, B):
    """returns array law[R, y] = P(Y_c = y | R) for the model, R in Z_e."""
    b = np.zeros(e, dtype=np.int64); b[list(B)] = 1
    beta = b.sum() / e
    fd = fix_dist(t)
    law = np.zeros((e, t + 1))
    # non-full fixed-point counts f < t: Binomial(f, beta)
    from math import comb
    for f, pf in fd.items():
        if f == t:
            continue
        for y in range(f + 1):
            law[:, y] += pf * comb(f, y) * beta**y * (1 - beta)**(f - y)
    pid = fd[t]
    # fully split: t classes uniform on hyperplane sum = R
    if t == 1:
        raise ValueError
    grids = np.indices([e] * (t - 1)).reshape(t - 1, -1)
    partial = grids.sum(0)
    cnt_partial = b[grids].sum(0)
    for R in range(e):
        last = (R - partial) % e
        y = cnt_partial + b[last]
        h = np.bincount(y, minlength=t + 1)[:t + 1] / e**(t - 1)
        law[R, :] += pid * h
    return law

def model_law(p, s, t, e, profile, dl, coupled=True):
    """Model law nu of the generic load. coupled=False: independent R per curve (naive model)."""
    u, v = uv(s, t)
    laws = []
    for kap, B in profile.items():
        cl = curve_law_given_R(t, e, B)
        off = (-v * dl[kap]) % e
        laws.append((cl, off))
    if not coupled:
        tot = np.array([1.0])
        for cl, off in laws:
            tot = np.convolve(tot, cl.mean(0))
        return tot
    out = None
    for r in range(e):
        tot = np.array([1.0])
        for cl, off in laws:
            tot = np.convolve(tot, cl[(r + off) % e])
        out = tot if out is None else _addpad(out, tot)
    return out / e

def _addpad(a, b):
    n = max(len(a), len(b))
    return np.pad(a, (0, n - len(a))) + np.pad(b, (0, n - len(b)))

def fact_moments(law, J):
    k = np.arange(len(law), dtype=float)
    res = []
    for j in range(J + 1):
        ff = np.ones_like(k)
        for i in range(j):
            ff = ff * (k - i)
        res.append(float((ff * law).sum()))
    return res
