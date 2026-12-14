"""Theorem SM check (deepen2 §2): |M_j - mu^j| <= SM bound for every tested invariant set,
plus the exact second moment M_2 = rho^2 q(q+1) - rho + rho^2. Small primes, all m | N with m <= p^0.8."""
import random
import numpy as np
from sympy import primerange, divisors
from deepen2_lib import line_profile_prime, loads, fact_moment, sm_bound

rng = random.Random(11)
worst = {j: 0.0 for j in range(2, 6)}
worst_case = {}
maxM2err = 0.0
rows = 0
print("p m d k mu | rel.err j=3 j=4 j=5 | ratio to SM bound j=3 j=4 j=5")
for p in primerange(50, 1500):
    N = p * p + p + 1
    for m in divisors(N):
        if not (3 <= m <= p ** 0.8):
            continue
        q, _, L = line_profile_prime(p, m)
        for k in sorted({1, 2, 3, max(1, m // 3), max(1, m // 2)}):
            if k > m:
                continue
            T = rng.sample(range(m), k)
            Lam = loads(L, T)
            rho = k / m
            mu = rho * (q + 1)
            M2 = fact_moment(Lam, 2)
            maxM2err = max(maxM2err, abs(M2 - (rho * rho * q * (q + 1) - rho + rho * rho)))
            rel, rat = [], []
            for j in (3, 4, 5):
                Mj = fact_moment(Lam, j)
                rel.append(abs(Mj / mu ** j - 1))
                r_ = abs(Mj - mu ** j) / sm_bound(j, mu, m, q)
                rat.append(r_)
                if r_ > worst[j]:
                    worst[j] = r_
                    worst_case[j] = (p, m, k)
            rows += 1
            if rows % 15 == 0:
                print(p, m, N // m, k, f"{mu:.2f}", "|", " ".join(f"{x:.2e}" for x in rel), "|", " ".join(f"{x:.2e}" for x in rat))
print("rows", rows, "max |M2 - exact formula| =", maxM2err)
for j in (3, 4, 5):
    print(f"j={j}: max |M_j - mu^j| / SM bound = {worst[j]:.3e} at (p,m,k) = {worst_case[j]}")
