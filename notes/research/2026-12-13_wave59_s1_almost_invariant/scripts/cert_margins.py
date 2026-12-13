#!/usr/bin/env python3
"""Explicit robustness margins for the moment-polytope certificate (Theorem S2).

For C and j0 = j0(C) (4 for C <= 7, 6 for 8..11), facets of the cyclic polytope
conv{((x)_1..(x)_j0) : x = 1..C} are F_R(x) = sign * prod_{r in R}(x - r) >= 0 on {1..C}
(Gale evenness, |R| <= j0; all lower-degree valid products are included).  For a load L with E F(L) <= -eta and a bad-line set of
probability beta on which F may be negative, the contradiction needs
   E[|F(L)| 1_bad] < eta.
Two bounds:
  CS:     E[|F| 1_bad] <= sqrt(beta * E F(L)^2)                 (needs moments up to 2 j0)
  Holder: E[|F| 1_bad] <= beta^{1/r} * A^{...}(E (1+L)^r)^{j0/r}, r = j0 + 1 (moments up to j0 + 1)
           with |F(x)| <= A (1+x)^{j0} on integers x >= 0.
We evaluate on Poisson(mu) laws (the Theorem-B limit), mu on a grid of I = [mu_lo, C + 1]:
  rho_CS(C)  = min_mu max_R (-E F_R) / sqrt(E F_R^2)          -> delta0_CS = rho_CS^2
  rho_H(C)   = min_mu max_R (-E F_R) / (A_R^{..} (E(1+X)^r)^{j0/r}) -> delta0_H = rho_H^r
Floating point, grid of 2000 points per unit (information; existence of delta0 > 0 follows from
the exact certificate of the torus note and continuity).
Usage: python3 cert_margins.py Cmin Cmax
"""
import sys, itertools, math
import numpy as np

def j0_of(C):
    return 4 if C <= 7 else (6 if C <= 11 else 8)

def facets(C, j):
    out = []
    pts = list(range(1, C + 1))
    for k in range(1, min(j, C - 1) + 1):
      for R in itertools.combinations(pts, k):
        vals = [np.prod([x - r for r in R]) for x in pts if x not in R]
        if all(v > 0 for v in vals):
            out.append((R, 1))
        elif all(v < 0 for v in vals):
            out.append((R, -1))
    if j >= C:   # simplex case: the full product vanishes on {1..C}; both signs valid
        out.append((tuple(pts), 1)); out.append((tuple(pts), -1))
    return out

def main():
    Cmin, Cmax = int(sys.argv[1]), int(sys.argv[2])
    X = np.arange(0, 400, dtype=float)
    print('C j0 #facets  mu-range  rho_CS  delta0_CS  rho_H  delta0_H  argmin_mu(CS)')
    for C in range(Cmin, Cmax + 1):
        j0 = j0_of(C); r = j0 + 1
        F = facets(C, j0)
        Fv = np.array([s * np.prod([X - rr for rr in R], axis=0) for R, s in F])
        A = np.array([np.max(np.abs(f) / (1 + X) ** j0) for f in Fv])
        # (lower-degree facets also satisfy |F| <= A (1+x)^j0)
        mus = np.linspace(0.95, C + 1.0, int(2000 * (C + 0.05)))
        best_cs = np.inf; best_h = np.inf; arg = None
        for mu in mus:
            logp = -mu + X * math.log(mu) - np.array([math.lgamma(x + 1) for x in X])
            w = np.exp(logp)
            EF = Fv @ w
            EF2 = (Fv ** 2) @ w
            Er = ((1 + X) ** r) @ w
            cs = np.max(-EF / np.sqrt(EF2))
            h = np.max(-EF / (A * Er ** (j0 / r)))
            if cs < best_cs:
                best_cs, arg = cs, mu
            best_h = min(best_h, h)
        print('%2d %d %3d  [0.95,%d]  %.4g  %.3g  %.4g  %.3g  %.3f' % (
            C, j0, len(F), C + 1, best_cs, max(best_cs, 0) ** 2, best_h, max(best_h, 0) ** r, arg))

main()
