"""Direct check of the key step of Theorem B (memo section 3) on explicit blocking sets.

S_aff = X u R with X = {(u,u^3)}, R = a line x = x0 minus its point of X, or a random superset of it.
For every slope m != 0:  G_m(T) = prod_c (T-c)^(y(m,c)-1) / (Sq3_m(T)^2 Tan_m(T))  must be a polynomial of
degree g = |S_aff| - p - (p-eps3)/3, and its coefficient of T^(g-j), as a function of m in F_p^*, must be
given by a polynomial q_j of degree <= 3j/2 whose coefficient of m^(3j/2) (j even) is
beta_{j/2}(eps3/3) * (-4/27)^(j/2).  Checked by Lagrange interpolation on the p-1 slopes for all j with
3j/2 <= p-2.
usage: python3 thmB_check.py [p ...]
"""
import sys, random
from cusp_series import chi, beta, polymul


def polydivmod(a, b, p):
    a = a[:]
    out = []
    ib = pow(b[0], -1, p)
    while len(a) >= len(b):
        q = a[0] * ib % p
        out.append(q)
        for i in range(len(b)):
            a[i] = (a[i] - q * b[i]) % p
        a.pop(0)
    return out, a


def interpolate(xs, ys, p):
    """coefficients (ascending) of the polynomial of degree < len(xs) through the points."""
    n = len(xs)
    coef = [0] * n
    for i in range(n):
        num = [1]
        den = 1
        for j in range(n):
            if j != i:
                num = polymul(num, [(-xs[j]) % p, 1], p)   # ascending
                den = den * (xs[i] - xs[j]) % p
        f = ys[i] * pow(den, -1, p) % p
        for k, c in enumerate(num):
            coef[k] = (coef[k] + f * c) % p
    return coef


def run(p, extra, seed):
    random.seed(seed)
    eps3 = chi(-3, p)
    X = {(u, pow(u, 3, p)) for u in range(p)}
    R = {(0, b) for b in range(p)} - X
    others = [(a, b) for a in range(1, p) for b in range(p) if (a, b) not in X]
    R |= set(random.sample(others, extra))
    S = X | R
    g = len(S) - p - (p - eps3) // 3
    coeffs = {}
    for m in range(1, p):
        load = [0] * p
        for (a, b) in S:
            load[(b - m * a) % p] += 1
        assert min(load) >= 1
        F1 = [1]
        den = [1]
        for c in range(p):
            for _ in range(load[c] - 1):
                F1 = polymul(F1, [1, (-c) % p], p)
            roots = sum(1 for u in range(p) if (u ** 3 - m * u - c) % p == 0)
            D = (4 * m ** 3 - 27 * c * c) % p
            if D == 0:
                den = polymul(den, [1, (-c) % p], p)
            elif roots == 3:
                den = polymul(polymul(den, [1, (-c) % p], p), [1, (-c) % p], p)
        G, rem = polydivmod(F1, den, p)
        assert not any(rem) and len(G) == g + 1
        coeffs[m] = G
    ok = True
    jmax = min(g, (2 * (p - 2)) // 3)
    kappa = (-4 * pow(27, -1, p)) % p
    for j in range(1, jmax + 1):
        xs = list(range(1, p))
        ys = [coeffs[m][j] for m in xs]
        pol = interpolate(xs, ys, p)
        deg = max([k for k, c in enumerate(pol) if c], default=-1)
        if 2 * deg > 3 * j:
            ok = False
        if j % 2 == 0:
            top = pol[3 * j // 2] if 3 * j // 2 < len(pol) else 0
            want = beta(eps3, 3, j // 2, p) * pow(kappa, j // 2, p) % p
            if top != want:
                ok = False
    print(f"p={p} |S_aff|={len(S)} g={g} checked j=1..{jmax}: degree bound and leading coefficients ok={ok}")


if __name__ == '__main__':
    ps = [int(a) for a in sys.argv[1:]] or [7, 11, 13, 17, 19, 23, 29, 31]
    for p in ps:
        run(p, 0, 1)
        run(p, 5, 2)
