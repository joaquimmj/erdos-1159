"""Check the exact Gauss-sum formula for the factorial moments M_j (deepen2 Prop. 1)
and the r-core decomposition, against direct load counts. Small q only (brute force)."""
import sys, itertools, random
from math import factorial
import numpy as np
from deepen2_lib import line_profile, line_profile_prime, loads, fact_moment, gauss


def set_partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for part in set_partitions(rest):
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]
        yield [[first]] + part


def mobius(part):
    r = 1
    for B in part:
        r *= (-1) ** (len(B) - 1) * factorial(len(B) - 1)
    return r


def V(u, g, m):
    tot = 0
    for part in set_partitions(list(range(len(u)))):
        prod = mobius(part)
        for B in part:
            prod *= g[sum(u[i] for i in B) % m]
        tot += prod
    return tot


def formula_M(j, L, T):
    m = len(L)
    g = gauss(L)
    ind = np.zeros(m); ind[list(T)] = 1
    a = np.fft.fft(ind) / m          # a_u = (1/m) sum_t e(-ut/m)
    tot = 0
    for u in itertools.product(range(m), repeat=j - 1):
        last = (-sum(u)) % m
        uu = list(u) + [last]
        coef = np.prod([a[x] for x in uu])
        if abs(coef) < 1e-15:
            continue
        tot += coef * V(uu, g, m)
    return tot


rng = random.Random(5)
cases = [(7, 1, 3), (11, 1, 7), (11, 1, 19), (3, 2, 7), (3, 2, 13), (23, 1, 7), (13, 1, 61)]
print("p r q m k j  direct  formula  |diff|")
for (p, r, m) in cases:
    q, N, L = line_profile_prime(p, m) if r == 1 else line_profile(p, r, m)
    for k in (1, 2, 3):
        if k > m:
            continue
        T = rng.sample(range(m), k)
        Lam = loads(L, T)
        for j in (2, 3, 4):
            if m ** (j - 1) > 300000:
                continue
            dr = fact_moment(Lam, j)
            fo = formula_M(j, L, T)
            print(p, r, q, m, k, j, round(dr, 6), round(fo.real, 6), f"{abs(dr - fo):.1e}")
