#!/usr/bin/env python3
"""Representatives of PGL(3,q)-conjugacy classes of cyclic subgroups <g>, q prime, with projective order d of g.
RCF enumeration as in results/q13_symmetric/classes.py (whose completeness check is the class equation);
classes of cyclic subgroups: A ~ mu*A^k (gcd(k,d)=1), keyed by (charpoly, minpoly) of all such mu*A^k.
usage: cyc.py q  -> JSON lines {"d":..., "type":..., "A":...}, sorted by d
"""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'q13_symmetric'))
from classes import rcfs, mat_mul, mat_pow, is_scalar, minpoly_charpoly

def divisors(n):
    return sorted(d for d in range(1, n + 1) if n % d == 0) if n < 10**6 else None

def proj_order(A, q, cands):
    for d in cands:
        if is_scalar(mat_pow(A, d, q)): return d
    raise RuntimeError('order not found')

def classes(q):
    L = math.lcm(q * q + q + 1, q * q - 1, q * (q - 1))
    cands = [d for d in range(1, L + 1) if L % d == 0]
    seen = set(); out = []
    for typ, A in rcfs(q):
        if typ == 'S' or str(minpoly_charpoly(A, q)) in seen: continue
        d = proj_order(A, q, cands)
        Ak = A
        for k in range(1, d + 1):
            if math.gcd(k, d) == 1:
                for mu in range(1, q):
                    seen.add(str(minpoly_charpoly(tuple(tuple(mu * x % q for x in r) for r in Ak), q)))
            Ak = mat_mul(Ak, A, q)
        out.append((d, typ, A))
    return sorted(out, key=lambda x: x[0])

if __name__ == '__main__':
    q = int(sys.argv[1])
    for d, t, A in classes(q):
        print(json.dumps(dict(d=d, type=t, A=A)))
