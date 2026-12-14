#!/usr/bin/env python3
"""Idealised lottery threshold for unions of k cosets of an index-m Singer subgroup (Poisson model, m continuous).
Per unit of k, the log expected number of good translation classes is
   F(mu, C) = ln(e p / mu) - (p / mu) * pbad(mu, C),   pbad = P(Poi(mu) = 0) + P(Poi(mu) > C),
(k ln(e m / k) choices, m = k(p+1)/mu line classes; a symmetry group of order g divides both terms by g, so the sign of
F, hence the threshold, does not depend on k or on the symmetry). C*(p) = least C with max_mu F(mu, C) >= 0."""
from math import exp, log, lgamma


def tail(mu, C):  # P(Poi(mu) > C)
    s, term = 0.0, exp(-mu)
    for j in range(C + 1):
        s += term; term *= mu / (j + 1)
    return max(0.0, 1.0 - s)


def tail_log(mu, C):  # robust for small tails: sum_{j > C} terms
    lt = [-mu + j * log(mu) - lgamma(j + 1) for j in range(C + 1, C + 400)]
    M = max(lt)
    return M + log(sum(exp(x - M) for x in lt))


def F(p, mu, C):
    pb = exp(-mu) + exp(tail_log(mu, C))
    return log(exp(1) * p / mu) - (p / mu) * pb


def Cstar(p):
    for C in range(1, 400):
        best = max(F(p, mu / 100, C) for mu in range(50, 100 * C + 1, 5))
        if best >= 0:
            return C, best
    return None


if __name__ == '__main__':
    print(f"{'p':>12} {'C*':>4} {'e(ln p - 2 ln ln p)':>20} {'e ln p':>8}")
    for e10 in [2, 2.5, 2.76, 3, 3.09, 3.5, 4, 5, 6, 8, 10, 12, 15, 20]:
        p = 10 ** e10
        c, b = Cstar(p)
        print(f"{p:12.3g} {c:4d} {exp(1)*(log(p)-2*log(log(p))):20.2f} {exp(1)*log(p):8.2f}")
