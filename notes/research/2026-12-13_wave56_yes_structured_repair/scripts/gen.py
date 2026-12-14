#!/usr/bin/env python3
"""Singer model of PG(2,q): points Z_N, lines D+j.
usage: gen.py q outprefix   (q prime or prime power)
writes outprefix.D (N, |D|, D) and, for q prime, outprefix.coords (index -> x y z, normalised).
Point i <-> g^i, g = x in F_p[x]/(F), F primitive of degree 3h; D = {i : Tr_{q^3/q}(g^i) = 0}.
For q = p prime we use the functional 'coefficient of x^2', also F_p-linear and nonzero."""
import sys, itertools

def factor(n):
    f, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            f.add(d); n //= d
        d += 1
    if n > 1: f.add(n)
    return f

def polmulmod(a, b, F, p):
    n = len(F) - 1  # F monic, coeffs low->high, length n+1
    r = [0] * (2 * n - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    for k in range(2 * n - 2, n - 1, -1):
        c = r[k]
        if c:
            for t in range(n + 1):
                r[k - n + t] = (r[k - n + t] - c * F[t]) % p
    return r[:n]

def polpow(a, e, F, p):
    n = len(F) - 1
    res = [1] + [0] * (n - 1)
    while e:
        if e & 1: res = polmulmod(res, a, F, p)
        a = polmulmod(a, a, F, p); e >>= 1
    return res

def primitive(p, n):
    Q = p ** n - 1
    fs = factor(Q)
    h1 = (n == 3)
    one = [1] + [0] * (n - 1)
    x = [0, 1] + [0] * (n - 2)
    for tail in itertools.product(range(p), repeat=n):
        if tail[0] == 0: continue
        if h1 and pow(-tail[0] % p, (p - 1) // 2, p) == 1 and p > 2: continue  # norm of x must be a non-square (necessary)
        F = list(tail) + [1]
        if n == 3 and any((F[0] + t * (F[1] + t * (F[2] + t))) % p == 0 for t in range(p)): continue
        if polpow(x, Q, F, p) != one: continue
        if all(polpow(x, Q // r, F, p) != one for r in fs):
            return F

def main():
    q, out = int(sys.argv[1]), sys.argv[2]
    p = min(factor(q)); h = 0; t = q
    while t > 1: t //= p; h += 1
    n = 3 * h
    F = primitive(p, n)
    N = q * q + q + 1
    x = [0, 1] + [0] * (n - 2)
    y = [1] + [0] * (n - 1)
    D = []; coords = []
    for i in range(N):
        if h == 1:
            if y[2] == 0: D.append(i)
            v = y[:]
            inv = pow(next(c for c in v if c), -1, p)
            coords.append(tuple(c * inv % p for c in v))
        else:
            tr = [0] * n; z = y
            for _ in range(3):
                tr = [(a + b) % p for a, b in zip(tr, z)]
                z = polpow(z, q, F, p)
            if not any(tr): D.append(i)
        y = polmulmod(y, x, F, p)
    assert len(D) == q + 1, len(D)
    # sanity: difference set
    if N < 2000:
        seen = set()
        for a in D:
            for b in D:
                if a != b:
                    dd = (a - b) % N; assert dd not in seen; seen.add(dd)
        assert len(seen) == N - 1
    with open(out + ".D", "w") as f:
        f.write(f"{N} {len(D)}\n" + " ".join(map(str, D)) + "\n")
    if h == 1:
        assert len(set(coords)) == N
        with open(out + ".coords", "w") as f:
            for c in coords: f.write("%d %d %d\n" % c)
    print("q", q, "N", N, "F", F)

if __name__ == "__main__": main()
