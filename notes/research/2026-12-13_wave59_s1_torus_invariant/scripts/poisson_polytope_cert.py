#!/usr/bin/env python3
"""Exact certificate: the Poisson factorial-moment curve avoids the moment polytope of {1..C}.

For C and j, let P(C,j) = conv{ ((x)_1, ..., (x)_j) : x = 1..C } (falling factorials).
A probability distribution on {1..C} has factorial-moment vector in P(C,j), and
Poisson(mu) has factorial moments mu^i.  We certify, in exact rational arithmetic,
that (mu, mu^2, ..., mu^j) lies OUTSIDE P(C,j) for every mu in [1, C].

Facets of P(C,j) (a cyclic polytope, j < C) come from j-subsets R of {1..C} with
F_R(x) = sign * prod_{r in R} (x - r) >= 0 on {1..C} (Gale evenness).  The point
(mu^i)_i is outside iff some facet functional is negative there, i.e.
g_R(mu) := E_{Poisson(mu)}[F_R(X)] < 0 for some R.  g_R is a polynomial in mu
(expand F_R in the falling-factorial basis).  We isolate all real roots of all
g_R in [1, C] and check every open interval and every root.

Output: for each C, the least j0 for which the certificate holds, and the margin
eta(C,j0) = -max_{mu in [1,C]} min_R g_R(mu) / max_R ||g_R||_1 (sampled, for information).
Usage: python3 poisson_polytope_cert.py Cmin Cmax
"""
import sys, itertools
from fractions import Fraction
import sympy as sp

mu = sp.symbols('mu')
x = sp.symbols('x')


def stirling2(k, i):
    return sp.functions.combinatorial.numbers.stirling(k, i)


def g_of(R, sign):
    F = sp.Poly(sign * sp.prod([x - r for r in R]), x)
    coeffs = F.all_coeffs()[::-1]          # coeff of x^k
    g = 0
    for k, a in enumerate(coeffs):
        if a == 0:
            continue
        for i in range(0, k + 1):
            g += a * stirling2(k, i) * mu ** i
    return sp.Poly(sp.expand(g), mu, domain='QQ')


def facets(C, j):
    out = []
    pts = range(1, C + 1)
    sizes = [j] if j < C else [C - 1]
    for size in sizes:
      for R in itertools.combinations(pts, size):
        vals = [sp.prod([xx - r for r in R]) for xx in pts if xx not in R]
        if all(v > 0 for v in vals):
            out.append((R, 1))
        elif all(v < 0 for v in vals):
            out.append((R, -1))
    if j >= C:   # P(C,j) is a (C-1)-simplex: the full product vanishes on it, both signs are valid
        out.append((tuple(pts), 1))
        out.append((tuple(pts), -1))
    return out


def certify(C, j):
    fs = facets(C, j)
    gs = [g_of(R, s) for R, s in fs]
    lo, hi = sp.Integer(1), sp.Integer(C)
    roots = []          # (root, index of poly)
    for idx, g in enumerate(gs):
        for r in sp.real_roots(g):
            if lo < r < hi:
                roots.append((r, idx))
    # distinct sorted roots
    uniq = []
    for r, idx in sorted(roots, key=lambda t: t[0].evalf(50)):
        if uniq and sp.simplify(uniq[-1][0] - r) == 0:
            uniq[-1][1].add(idx)
        else:
            uniq.append([r, {idx}])
    # test points: endpoints, interval midpoints
    pts = [lo] + [u[0] for u in uniq] + [hi]
    def neg_at_rational(q):
        return [i for i, g in enumerate(gs) if g.eval(q) < 0]
    # endpoints
    for q in (lo, hi):
        if not neg_at_rational(q):
            return False, 'endpoint %s' % q, fs, gs
    # intervals
    left_neg = []
    for a, b in zip(pts[:-1], pts[1:]):
        # rational midpoint (use rational approximations of algebraic ends)
        qa = sp.Rational(sp.nsimplify(sp.N(a, 60), rational=True)) if not a.is_Rational else a
        qb = sp.Rational(sp.nsimplify(sp.N(b, 60), rational=True)) if not b.is_Rational else b
        m = (qa + qb) / 2
        nl = neg_at_rational(m)
        if not nl:
            return False, 'interval (%s, %s)' % (sp.N(a, 8), sp.N(b, 8)), fs, gs
        left_neg.append(set(nl))
    # roots: need a poly negative on the interval to the left and not vanishing at the root
    for k, (r, zero_idx) in enumerate(uniq):
        cand = left_neg[k] - zero_idx
        if not cand:
            cand2 = left_neg[k + 1] - zero_idx
            if not cand2:
                return False, 'root %s' % sp.N(r, 12), fs, gs
    return True, 'ok', fs, gs


def margin(gs, C, grid=2000):
    worst = -1e9
    norms = [sum(abs(float(c)) for c in g.all_coeffs()) for g in gs]
    for t in range(grid + 1):
        m = 1 + (C - 1) * t / grid
        v = min(float(g.eval(sp.Rational(m))) / n for g, n in zip(gs, norms))
        worst = max(worst, v)
    return -worst


if __name__ == '__main__':
    Cmin, Cmax = int(sys.argv[1]), int(sys.argv[2])
    for C in range(Cmin, Cmax + 1):
        for j in range(2, C + 1):
            ok, why, fs, gs = certify(C, j)
            if ok:
                print('C=%d  j0=%d  certified (exact); facets=%d; sampled margin eta=%.3e'
                      % (C, j, len(fs), margin(gs, C)), flush=True)
                break
            else:
                print('C=%d  j=%d  not excluded (%s)' % (C, j, why), flush=True)
