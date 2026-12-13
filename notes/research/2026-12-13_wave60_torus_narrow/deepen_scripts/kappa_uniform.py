"""Lemma Z uniformly in t (deepen.md Section 3).
(a) d_t = sum_{k<=t} (-1)^k/k! exactly for t = 2..80: odd t increasing, even t decreasing, odd < 1/e < even,
    min_{t>=2} d_t = d_3 = 1/3; kappa(d) = ln(1/d)/(1-d) strictly decreasing on a fine grid of (0,1);
    kappa_t <= kappa(1/3) = 1.5*ln 3.
(b) exact per-curve check of P(Y=0 | r) >= max(d_t, 1-beta) for t = 2..6, e = 1..6, every B subset of Z_e, every R
    (model nu, Definition 2; Fractions).
(c) exact nu(0) for 300 random multi-curve profiles (t = 2..5, e = 2..5, up to 8 curves) against exp(-kappa_t mu)
    and exp(-1.6480 mu)."""
from fractions import Fraction as F
from math import factorial, comb, log, exp
from itertools import product, combinations
import random
E = exp(1)
def d(t): return sum(F((-1)**k, factorial(k)) for k in range(t + 1))
ds = {t: d(t) for t in range(2, 81)}
for t in range(3, 79, 2): assert ds[t] < ds[t + 2] < ds[t + 1]      # odd increasing, below the next even one
for t in range(2, 79, 2): assert ds[t] > ds[t + 2] > ds[t + 1]      # even decreasing, above the next odd one
assert max(ds[t] for t in range(3, 81, 2)) < min(ds[t] for t in range(2, 81, 2))
assert min(ds.values()) == F(1, 3) == ds[3]
kap = lambda x: log(1 / x) / (1 - x)
grid = [k / 10000 for k in range(1, 10000)]
assert all(kap(a) > kap(b) for a, b in zip(grid, grid[1:]))
print("(a) d_t: odd t increasing < 1/e, even t decreasing > 1/e, min = d_3 = 1/3 (t = 2..80, exact)")
print("    kappa decreasing on (0,1) (grid 1e-4); kappa_t <= kappa(1/3) = 1.5 ln 3 =", round(1.5 * log(3), 6))
print("    kappa_t, t=2..8:", [round(kap(float(ds[t])), 4) for t in range(2, 9)], " limit 1/(1-1/e) =", round(1 / (1 - 1 / E), 4))

def ndfix(t, f):  # number of permutations of S_t with exactly f fixed points
    return comb(t, f) * factorial(t - f) * d(t - f)
def curve_law(t, e, B, R):
    """law of Y given the hyperplane target R (exact)."""
    b = F(len(B), e); law = [F(0)] * (t + 1)
    for f in range(0, t - 1):            # sigma != id: f <= t-2 fixed points
        w = F(ndfix(t, f), factorial(t))
        for y in range(f + 1): law[y] += w * comb(f, y) * b**y * (1 - b)**(f - y)
    cnt = [0] * (t + 1)                   # sigma = id
    for xs in product(range(e), repeat=t - 1):
        xt = (R - sum(xs)) % e
        cnt[sum(1 for v in xs + (xt,) if v in B)] += 1
    tot = sum(cnt)
    for y in range(t + 1): law[y] += F(1, factorial(t)) * F(cnt[y], tot)
    assert sum(law) == 1
    return law
checked = 0; worst = 9
for t in range(2, 7):
    for e in range(1, 7):
        if e ** (t - 1) > 8000: continue
        for k in range(0, e + 1):
            for B in combinations(range(e), k):
                B = set(B); b = F(k, e)
                for R in range(e):
                    law = curve_law(t, e, B, R)
                    lb = max(ds[t], 1 - b)
                    assert law[0] >= lb, (t, e, B, R)
                    assert sum(y * law[y] for y in range(t + 1)) == b  # E[Y|r] = beta
                    worst = min(worst, float(law[0] - lb)); checked += 1
print(f"(b) per-curve P(Y=0|r) >= max(d_t,1-beta) and E[Y|r]=beta: {checked} exact cases ok; min slack {worst:.4f}")
random.seed(7); minratio = 9
for trial in range(300):
    t = random.randint(2, 5); e = random.randint(2, 5)
    if e ** (t - 1) > 700: e = 2
    K = random.randint(1, 8)
    curves = [(random.randrange(e), set(random.sample(range(e), random.randint(1, e)))) for _ in range(K)]
    mu = sum(F(len(B), e) for _, B in curves)
    nu0 = F(0)
    for r in range(e):
        pr = F(1)
        for c, B in curves: pr *= curve_law(t, e, B, (r - c) % e)[0]
        nu0 += pr / e
    k_t = kap(float(ds[t]))
    assert float(nu0) >= exp(-k_t * float(mu)) * (1 - 1e-12)
    assert float(nu0) >= exp(-1.6480 * float(mu))
    minratio = min(minratio, float(nu0) / exp(-k_t * float(mu)))
print(f"(c) 300 random profiles: nu(0) >= exp(-kappa_t mu) >= exp(-1.648 mu) always; min nu(0)/exp(-kappa_t mu) = {minratio:.4f}")
