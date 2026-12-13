#!/usr/bin/env python3
"""Third, independent checker (pure stdlib, written for this note; shares no code with the searches or with
src/verify.py / compute/sweep/verify_pairs.py).

usage: check_dual.py FILE p C
Method: for every line [a:b:c] of PG(2,p) (normalised dual vector), the load is computed by counting the points of S
whose dot product with the line vanishes, but organised per point: each point P of S lies on exactly p+1 lines,
listed by solving a*x+b*y+c*z = 0 explicitly (a basis of the orthogonal complement), so the total cost is |S|(p+1).
Checks: p prime, coordinates normalised and distinct, every line load in [1, C], total incidence = |S|(p+1).
Prints OK with the line histogram, or FAIL.
"""
import sys
from collections import Counter


def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            i = pow(x, p - 2, p)
            return tuple(y * i % p for y in v)
    raise ValueError('zero vector')


def lines_through(P, p):
    """the p+1 lines through P = (x,y,z): two independent vectors u, v orthogonal to P, then u + t v and v."""
    x, y, z = P
    cand = [(y, -x, 0), (z, 0, -x), (0, z, -y)]
    basis = []
    for c in cand:
        c = tuple(t % p for t in c)
        if any(c):
            if not basis:
                basis.append(c)
            else:
                u = basis[0]
                cr = ((u[1] * c[2] - u[2] * c[1]) % p, (u[2] * c[0] - u[0] * c[2]) % p, (u[0] * c[1] - u[1] * c[0]) % p)
                if any(cr):
                    basis.append(c)
                    break
    u, v = basis
    out = {norm(v, p)}
    for t in range(p):
        out.add(norm([u[i] + t * v[i] for i in range(3)], p))
    assert len(out) == p + 1
    for L in out:
        assert sum(L[i] * P[i] for i in range(3)) % p == 0
    return out


def main():
    path, p, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    assert isprime(p)
    S = [norm(list(map(int, ln.split())), p) for ln in open(path) if ln.strip() and not ln.startswith('#')]
    assert len(set(S)) == len(S), 'duplicate points'
    load = Counter()
    for P in S:
        for L in lines_through(P, p):
            load[L] += 1
    N = p * p + p + 1
    assert sum(load.values()) == len(S) * (p + 1)
    hist = Counter(load.values())
    hist[0] = N - len(load)
    ok = hist[0] == 0 and max(load.values()) <= C
    print(('OK' if ok else 'FAIL'), f'p={p} C={C} |S|={len(S)} hist={dict(sorted(hist.items()))}')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
