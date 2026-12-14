#!/usr/bin/env python3
"""Numerical test of Theorem B and Theorem B-flat (note.md, Sections 4-5) at primes.

For H = H_{s,t}^{(e)} and random H-invariant sets S_0 of torus points, compute EXACTLY
(all (p-1)^2 generic lines) the generic-line factorial moments M_j(S_0) and compare with
mu^j, mu = |S_0|/(p-1).  Profiles:
  whole : 3 whole curves (e = 1 only; spread tau = 0)
  thick : 6 curves, each carrying a random half of its e classes (tau = 1)
  thin  : 3e curves, one class each (tau = sqrt(e-1); Proposition L case)
Printed: relative error |M_j/mu^j - 1| for j = 2..min(t,6), the relative bounds of
Theorem B, 5(j+4) t^j e^(j-1)/sqrt(p), and of Theorem B-flat, 5(j+4) t^j (1+Phi_j)/sqrt(p),
and the zero-load frequency P0 against exp(-mu).
Usage: python3 moments_test.py p1 p2 ...   (default 211 1009 2017 4001)
"""
import sys, math, random
import numpy as np


def primroot(p):
    n = p - 1
    fs = [f for f in range(2, n + 1) if n % f == 0 and all(f % d for d in range(2, int(f ** 0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, n // f, p) != 1 for f in fs):
            return g


def egcd_uv(s, t):
    # integers u, v with s v - t u = 1
    for v in range(0, t + 1):
        if (s * v - 1) % t == 0:
            return (s * v - 1) // t, v
    raise ValueError


def orbit_points(p, g, s, t, u, v, m, c, e):
    n = p - 1
    ks = np.arange(c, n, e)
    xe = (u * m + s * ks) % n
    ye = (v * m + t * ks) % n
    return xe, ye


def build(p, s, t, e, profile, rng):
    n = p - 1
    g = primroot(p)
    u, v = egcd_uv(s, t)
    pw = np.array([pow(g, k, p) for k in range(n)], dtype=np.int64)
    xs, ys, betas = [], [], []
    if profile == 'whole':
        curves = rng.sample(range(n), 3)
        prof = {m: list(range(e)) for m in curves}
    elif profile == 'thick':
        curves = rng.sample(range(n), 6)
        prof = {m: rng.sample(range(e), max(1, e // 2)) for m in curves}
    else:
        curves = rng.sample(range(n), 3 * e)
        prof = {m: [rng.randrange(e)] for m in curves}
    for m, cls in prof.items():
        for c in cls:
            xe, ye = orbit_points(p, g, s, t, u, v, m, c, e)
            xs.append(pw[xe]); ys.append(pw[ye])
        betas.append(len(cls) / e)
    X = np.concatenate(xs); Y = np.concatenate(ys)
    return X, Y, betas


def generic_hist(p, X, Y):
    hist = np.zeros(64, dtype=np.int64)
    for a in range(1, p):
        b = (Y - a * X) % p
        cnt = np.bincount(b, minlength=p)[1:]
        hist += np.bincount(cnt, minlength=64)[:64]
    return hist


def main():
    primes = [int(a) for a in sys.argv[1:]] or [211, 1009, 2017, 4001]
    rng = random.Random(20261213)
    print('%5s %6s %3s %6s %6s %6s | %s' % ('p', '(s,t)', 'e', 'prof', 'mu', 'tau',
          'j: |M_j/mu^j-1|  [B rel bound, Bflat rel bound]'))
    for p in primes:
        n = p - 1
        es = [e for e in [1, 2, 3, 4, 6, 8, 12, 16] if n % e == 0][:5]
        for (s, t) in [(1, 3), (1, 4), (2, 5), (1, 6)]:
            for e in es:
                for prof in (['whole'] if e == 1 else ['thick', 'thin']):
                    X, Y, betas = build(p, s, t, e, prof, rng)
                    h = generic_hist(p, X, Y)
                    loads = np.arange(len(h))
                    tot = h.sum()
                    assert tot == n * n
                    mu = len(X) / n
                    sig = sum(math.sqrt(b * (1 - b)) for b in betas)
                    tau = sig / mu
                    parts = []
                    for j in range(2, min(t, 6) + 1):
                        ff = np.ones(len(h))
                        for r in range(j):
                            ff = ff * (loads - r)
                        Mj = (h * ff).sum() / tot
                        rel = abs(Mj / mu ** j - 1)
                        bB = 5 * (j + 4) * t ** j * e ** (j - 1) / math.sqrt(p)
                        Phi = sum(math.comb(j, k) * e ** ((k - 2) / 2) * tau ** k for k in range(2, j + 1))
                        bF = 5 * (j + 4) * t ** j * (1 + Phi) / math.sqrt(p)
                        parts.append('%d:%.4f[%.0e,%.0e]' % (j, rel, bB, min(bB, bF)))
                    P0 = h[0] / tot
                    print('%5d %6s %3d %6s %6.3f %6.3f | %s | P0=%.4f e^-mu=%.4f' % (
                        p, '(%d,%d)' % (s, t), e, prof, mu, tau, ' '.join(parts), P0, math.exp(-mu)), flush=True)


if __name__ == '__main__':
    main()
