"""Singer difference set of PG(2,p): D subset Z_N, N=p^2+p+1, points w^i, lines D+j."""
import random, sys

def mulmod(a, b, f, p):
    # a,b: lists of 3 coeffs (c0,c1,c2); f monic cubic x^3 = -(f0 + f1 x + f2 x^2)
    r = [0]*5
    for i in range(3):
        if a[i]:
            for j in range(3):
                r[i+j] += a[i]*b[j]
    for k in (4, 3):
        c = r[k] % p
        if c:
            r[k] = 0
            for t in range(3):
                r[k-3+t] -= c*f[t]
    return [x % p for x in r[:3]]

def singer(p, seed=1):
    N = p*p + p + 1
    rng = random.Random(seed)
    while True:
        f = [rng.randrange(p) for _ in range(3)]
        if f[0] == 0: continue
        # irreducible cubic: no roots
        if any((x**3 + f[2]*x*x + f[1]*x + f[0]) % p == 0 for x in range(p)): continue
        w = [0, 1, 0]; cur = [1, 0, 0]; D = []
        ok = True
        for i in range(N):
            if cur[2] == 0: D.append(i)
            if i > 0 and cur[1] == 0 and cur[2] == 0: ok = False; break
            cur = mulmod(cur, w, f, p)
        if ok and cur[1] == 0 and cur[2] == 0:
            assert len(D) == p + 1
            return N, D

def divisors(n):
    ds = [d for d in range(1, int(n**0.5)+1) if n % d == 0]
    return sorted(set(ds + [n//d for d in ds]))

if __name__ == '__main__':
    p = int(sys.argv[1]); N, D = singer(p)
    # check difference set
    from collections import Counter
    c = Counter((a-b) % N for a in D for b in D if a != b)
    assert len(c) == N-1 and set(c.values()) == {1}
    print(p, N, D[:10])
