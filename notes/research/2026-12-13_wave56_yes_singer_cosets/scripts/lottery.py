#!/usr/bin/env python3
"""Fixed-L lottery model for unions of k cosets of a Singer subgroup (index m).

For a uniformly random k-subset T of Z_m, the load Lambda(t) = sum_{x in T} L(x - t) at a fixed line class t is the sum
of k values drawn WITHOUT replacement from the multiset {L(x) : x in Z_m}; this law is the same for every t (exact).
  pbad(C) = P(Lambda(t) = 0 or Lambda(t) > C)        (exact, from the L-histogram only)
  E0 = binom(m-1, k-1) * exp(-m * pbad)               (Poisson-clumping prediction of #{good T containing 0})
The exact count of good T containing 0 comes from ksearch.c; the 'shuffle' control replaces L by a random permutation
of its values (same histogram, Gaussian-period correlations destroyed)."""
from math import comb, exp, log


def sum_law(hist, k):
    """hist: dict value -> multiplicity. Returns dict s -> P(sum of a random k-subset = s)."""
    m = sum(hist.values())
    dp = {(0, 0): 1}
    for v, n in hist.items():
        nd = {}
        for (c, s), w in dp.items():
            for j in range(0, min(n, k - c) + 1):
                key = (c + j, s + j * v)
                nd[key] = nd.get(key, 0) + w * comb(n, j)
        dp = nd
    tot = comb(m, k)
    return {s: w / tot for (c, s), w in dp.items() if c == k}


def pbad(hist, k, C):
    law = sum_law(hist, k)
    return law.get(0, 0.0) + sum(w for s, w in law.items() if s > C)


def predict(hist, k, C):
    m = sum(hist.values())
    pb = pbad(hist, k, C)
    logE = log(comb(m - 1, k - 1)) - m * pb if k > 1 else -m * pb
    return pb, logE


if __name__ == '__main__':
    h = {0: 135, 1: 152, 2: 93, 3: 61, 4: 9, 5: 3}   # p = 571, m = 453 (Singer L-histogram, ksearch.c)
    for C in range(6, 12):
        pb, lE = predict(h, 3, C)
        print(f"p=571 m=453 k=3 C={C}: pbad={pb:.5f}  m*pbad={453*pb:.2f}  log binom(452,2)={log(comb(452,2)):.2f}"
              f"  log E0={lE:.2f}  E0={exp(lE):.3g}")
