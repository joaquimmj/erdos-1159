"""Random-absorber model: expected fraction of violated non-vertical lines.
CUBIC: cubic line-type distribution (Lemma 1, limits 1/3, 1/2, 0, 1/6) + Poisson(2) from two random absorbers.
FREE3/random: Poisson(3).  Exact finite-p version uses Binomial(2p, 1/p) and the exact T_k counts.
usage: python3 scripts/poisson_model.py"""
from math import comb

def binom_pmf(n, pr, k):
    return comb(n, k) * pr**k * (1 - pr)**(n - k) if 0 <= k <= n else 0.0

for p in (37, 61, 401):
    T3 = (p - 1) * (p - 2) / 6; T2 = p - 1; T1 = (p * p - p + 2) / 2; T0 = (p * p - 1) / 3
    T = [T0 / p**2, T1 / p**2, T2 / p**2, T3 / p**2]
    for C in (5, 6, 7):
        cub = sum(T[a] * sum(binom_pmf(2 * p, 1 / p, k) for k in range(min(2 * p, 60) + 1) if a + k < 1 or a + k > C) for a in range(4))
        rnd = sum(binom_pmf(3 * p, 1 / p, k) for k in range(min(3 * p, 60) + 1) if k < 1 or k > C)
        # random fixed f + two random absorbers = Binomial(3p,1/p) as well
        print(f"p={p} C={C}: CUBIC {cub:.4f}  FREE3/RANDF {rnd:.4f}  ratio {cub/rnd:.3f}  (x p^2: {cub*p*p:.0f} vs {rnd*p*p:.0f})")
