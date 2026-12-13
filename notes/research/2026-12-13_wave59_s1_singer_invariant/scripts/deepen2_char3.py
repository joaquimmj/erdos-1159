"""q = 3^r control (deepen2 §6): for every proper divisor m of N = q^2+q+1, flag
  pure  : -1 in <p> mod m (Stickelberger: pure Gauss sums),
  lift  : m | p^{3s}-1 for a proper divisor s of r (Hasse-Davenport lift from F_{p^{3s}}),
and report single-coset (k = 1) factorial moments M_2..M_4 against mu^j, mu = (q+1)/m,
plus the Theorem SM bound for j = 3. Same flags for a few primes for comparison."""
import sys
import numpy as np
from sympy import divisors, n_order
from deepen2_lib import line_profile, line_profile_prime, fact_moment, sm_bound


def flags(p, r, m):
    pure = any(pow(p, i, m) == m - 1 for i in range(n_order(p, m))) if m > 2 else False
    lift = any(r % s == 0 and s < r and (p ** (3 * s) - 1) % m == 0 for s in range(1, r))
    q = p ** r
    d = (q * q + q + 1) // m
    sub = any((3 * r) % t == 0 and r % t != 0 and t < 3 * r and ((q - 1) * d) % (p ** t - 1) == 0
              for t in range(1, 3 * r))
    return pure, lift, sub


print("q m d mu | pure lift sub | M2 mu^2 | M3 mu^3 | M4 mu^4 | maxL | SMbound(j=3)")
cases = [(3, 2), (3, 3), (3, 4), (3, 5)]
for (p, r) in cases:
    q = p ** r
    N = q * q + q + 1
    for m in divisors(N):
        if m in (1, N):
            if m == N:
                print(q, m, 1, "-", "| class: only d = 1 (no proper Singer subgroup)" if len(divisors(N)) == 2 else "")
            continue
        if r == 5 and m > 20000:
            continue
        _, _, L = line_profile(p, r, m)
        mu = (q + 1) / m
        Lf = L.astype(float)
        M = [fact_moment(Lf, j) for j in (2, 3, 4)]
        pu, li, su = flags(p, r, m)
        print(q, m, N // m, f"{mu:.3f}", "|", int(pu), int(li), int(su), "|",
              " | ".join(f"{M[i]:.3f} {mu ** (i + 2):.3f}" for i in range(3)), "|", int(L.max()),
              f"| {sm_bound(3, mu, m, q):.1f}", flush=True)
print()
print("primes: pure/lift/sub flags are 0 by Lemma P (check):")
for p in (7, 11, 13, 29, 37, 61, 67, 79, 571, 2521):
    N = p * p + p + 1
    fl = [(m, flags(p, 1, m)) for m in divisors(N) if 3 <= m < N]
    print(p, "any pure:", any(f[0] for _, f in fl), "any lift:", any(f[1] for _, f in fl), "any sub:", any(f[2] for _, f in fl), "#m:", len(fl))
