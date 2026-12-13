#!/usr/bin/env python3
"""Factorial moments of line loads of H-invariant sets, H = index-e subgroup of H_{s,t}.

H_{s,t} = {diag(a^s, a^t, 1) : a in F_p^*}, H = {diag(a^s, a^t, 1) : a in (F_p^*)^e}.
An H-invariant subset of the torus is a union of H-orbits.  We build
  - 'rand':  K random H-orbits (random torus points, saturated by H);
  - 'full':  K/e random whole H_{s,t}-orbits (curves y^s = c x^t);
  - 'half':  e = 2 only: on K random curves, the orbit of the class of squares
             (B_c = {0} for every curve: the structured case with a degenerate
             2t-point relation);
and compute M_j = mean over generic lines y = alpha x + beta (alpha beta != 0)
of the falling factorial (load)_j, j = 1..jmax, and report M_j / M_1^j.
Prediction (Theorem B of the memo): M_j / M_1^j -> 1 for j <= t (errors
O(e^{j-1} p^{-1/2})); for t < j the model moments are smaller for 'full'; for
'half' the first deviation for random-like classes is at j = 2t.
Usage: python3 torus_moments.py p s t e kind K seed [jmax]
"""
import sys
import numpy as np


def primitive_root(p):
    n = p - 1
    fac = [q for q in range(2, n + 1) if n % q == 0 and all(q % r for r in range(2, int(q ** 0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, n // q, p) != 1 for q in fac):
            return g


def build(p, s, t, e, kind, K, rng):
    g = primitive_root(p)
    n = p - 1
    D = np.array([pow(g, e * i, p) for i in range(n // e)], dtype=np.int64)   # (F_p^*)^e
    Ds, Dt = D ** 1, D
    Ds = np.array([pow(int(d), s, p) for d in D], dtype=np.int64)
    Dt = np.array([pow(int(d), t, p) for d in D], dtype=np.int64)
    pts = set()
    def add_orbit(x0, y0):
        for X, Y in zip((x0 * Ds) % p, (y0 * Dt) % p):
            pts.add((int(X), int(Y)))
    if kind == 'rand':
        orbits = set()
        while len(orbits) < K:
            x0, y0 = int(rng.integers(1, p)), int(rng.integers(1, p))
            key = min(zip((x0 * Ds) % p, (y0 * Dt) % p))
            if key in orbits:
                continue
            orbits.add(key)
            add_orbit(x0, y0)
    elif kind == 'full':
        ncurves = max(1, round(K / e))
        A = np.array([pow(g, i, p) for i in range(n)], dtype=np.int64)
        As = np.array([pow(int(a), s, p) for a in A]); At = np.array([pow(int(a), t, p) for a in A])
        inv = set()
        while len(inv) < ncurves:
            y0 = int(rng.integers(1, p))
            c = y0  # curve through (1, y0): invariant y^s x^-t = y0^s
            cinv = pow(y0, s, p)
            if cinv in inv:
                continue
            inv.add(cinv)
            for X, Y in zip(As % p, (y0 * At) % p):
                pts.add((int(X), int(Y)))
    elif kind == 'half':
        assert e == 2
        inv = set()
        while len(inv) < K:
            y0 = int(rng.integers(1, p))
            cinv = pow(y0, s, p)
            if cinv in inv:
                continue
            inv.add(cinv)
            add_orbit(1, y0)          # parameter class of squares on the curve through (1, y0)
    else:
        raise ValueError(kind)
    P = np.array(sorted(pts), dtype=np.int64)
    return P


def loads(p, P):
    X, Y = P[:, 0], P[:, 1]
    L = np.zeros((p, p), dtype=np.int16)
    for a0 in range(1, p, 64):
        A = np.arange(a0, min(p, a0 + 64), dtype=np.int64)
        B = (Y[None, :] - A[:, None] * X[None, :]) % p
        idx = ((A[:, None] - a0) * p + B).ravel()
        L[a0:a0 + len(A)] = np.bincount(idx, minlength=len(A) * p).reshape(len(A), p)
    L = L[1:, 1:]                     # alpha != 0, beta != 0
    return L.ravel()


def fact_moments(L, jmax):
    Lf = L.astype(np.float64)
    out = []
    term = np.ones_like(Lf)
    for j in range(1, jmax + 1):
        term = term * (Lf - (j - 1))
        out.append(term.mean())
    return out


if __name__ == '__main__':
    p, s, t, e = map(int, sys.argv[1:5])
    kind = sys.argv[5]; K = int(sys.argv[6]); seed = int(sys.argv[7])
    jmax = int(sys.argv[8]) if len(sys.argv) > 8 else 8
    assert (p - 1) % e == 0
    rng = np.random.default_rng(seed)
    P = build(p, s, t, e, kind, K, rng)
    L = loads(p, P)
    M = fact_moments(L, jmax)
    mu = M[0]
    ratios = ' '.join('%d:%.4f' % (j + 1, M[j] / mu ** (j + 1)) for j in range(jmax))
    zero = (L == 0).mean()
    print('p=%d s=%d t=%d e=%d kind=%s K=%d seed=%d |S|=%d mu=%.4f P0=%.4f exp(-mu)=%.4f maxload=%d  M_j/mu^j: %s'
          % (p, s, t, e, kind, K, seed, len(P), mu, zero, np.exp(-mu), L.max(), ratios), flush=True)
