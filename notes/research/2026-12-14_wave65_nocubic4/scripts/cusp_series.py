"""Exact checks for the cuspidal 'cube root' computation (memo section 2).

X = {(u,u^3)} in AG(2,p), lines y = m x + c, cubic u^3 - m u - c, Delta = 4m^3 - 27c^2.
For a slope m with 3m a non-square (class '-', no rational tangent of slope m):
  Sq_m  = {c : chi(Delta) = +1},  Sq3_m = {c : three roots},  NSq_m = {c : chi(Delta) = -1}.
Checks, for each prime p in the list:
 (C1) power sums p_k(Sq_m) = h_k(m) := -(eps3/2) binom(d,k/2) (-4m^3/27)^(k/2)  (k even), 0 (k odd), 0<k<p-1;
 (C2) Sq3_m(T) = sum_i beta'_i (-4m^3/27)^i T^(n-2i),  n = (p-eps3)/6,
      beta'_i = coefficient of z^i in ((1+sqrt(1+z))/2)^(-eps3/6)  (mod p);
 (C3) vanishing window of beta'_i and non-vanishing range of beta_i
      (beta_i = coefficient of z^i in ((1+sqrt(1+z))/2)^(+eps3/6)).
usage: python3 cusp_series.py [p ...]
"""
import sys
from math import comb


def chi(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def beta(alpha_num, alpha_den, i, p):
    """coefficient of z^i in ((1+sqrt(1+z))/2)^alpha, alpha = alpha_num/alpha_den, mod p (i < p)."""
    if i == 0:
        return 1
    al = alpha_num * pow(alpha_den, -1, p) % p
    # C(x)^(-alpha) with x = -z/4 : coefficient of x^i is (-alpha) * prod_{t=1}^{i-1} (2i - alpha - t) / i!
    num = (-al) % p
    for t in range(1, i):
        num = num * ((2 * i - al - t) % p) % p
    fact = 1
    for t in range(1, i + 1):
        fact = fact * t % p
    co = num * pow(fact, -1, p) % p
    return co * pow((-pow(4, -1, p)) % p, i, p) % p


def polymul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return r


def poly_from_roots(roots, p):
    f = [1]            # descending coefficients
    for c in roots:
        f = polymul(f, [1, (-c) % p], p)
    return f


def check(p):
    d = (p - 1) // 2
    eps3 = chi(-3, p)
    n = (p - eps3) // 6
    inv27 = pow(27, -1, p)
    half = pow(2, -1, p)
    okC1 = okC2 = True
    nslopes = 0
    for m in range(1, p):
        if chi(3 * m, p) != -1:
            continue
        nslopes += 1
        Sq, Sq3, NSq = [], [], []
        for c in range(p):
            D = (4 * m ** 3 - 27 * c * c) % p
            x = chi(D, p)
            nroots = sum(1 for u in range(p) if (u ** 3 - m * u - c) % p == 0)
            assert x != 0
            if x == 1:
                Sq.append(c)
                assert nroots in (0, 3)
                if nroots == 3:
                    Sq3.append(c)
            else:
                NSq.append(c)
                assert nroots == 1
        assert len(Sq3) == n and len(Sq) == (p - eps3) // 2
        z = (-4 * m ** 3 * inv27) % p
        for k in range(1, p - 1):
            pk = sum(pow(c, k, p) for c in Sq) % p
            if k % 2:
                hk = 0
            else:
                hk = (-eps3 * half * comb(d, k // 2) * pow(z, k // 2, p)) % p
            if pk != hk:
                okC1 = False
        f = poly_from_roots(Sq3, p)
        g = [0] * (n + 1)
        for i in range(n // 2 + 1):
            g[2 * i] = beta(-eps3, 6, i, p) * pow(z, i, p) % p
        if f != g:
            okC2 = False
    # C3
    van_prime = [i for i in range(1, d) if beta(-eps3, 6, i, p) == 0]
    van = [i for i in range(1, d) if beta(eps3, 6, i, p) == 0]
    print(f"p={p} eps3={eps3} n={n} class- slopes={nslopes} C1={okC1} C2={okC2} "
          f"beta' zero for i in {van_prime[:1]}..{van_prime[-1:]} (count {len(van_prime)}), "
          f"beta zero (i<(p-1)/2): first {van[:1]}, count {len(van)}")


if __name__ == '__main__':
    ps = [int(a) for a in sys.argv[1:]] or [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101]
    for p in ps:
        check(p)
