#!/usr/bin/env python3
"""Write the line->points incidence of PG(2,q), q = p^e <= 64, to a text file.
Format: first line 'q N', then N lines each listing the q+1 point indices of one line.
Point i is the i-th normalised triple (last nonzero coord = 1... see norm()); also writes points file."""
import sys, itertools

def gf(q):
    p = next(d for d in range(2, q+1) if q % d == 0)
    e = 0; t = q
    while t > 1: t //= p; e += 1
    if e == 1:
        add = [[(a+b) % p for b in range(q)] for a in range(q)]
        mul = [[(a*b) % p for b in range(q)] for a in range(q)]
        return p, e, add, mul, None
    # elements = coefficient vectors base p (int encoding); find monic irreducible of degree e
    def pmul(a, b, mod):  # polys as lists low->high, reduce by monic mod
        r = [0]*(2*e)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i+j] = (r[i+j] + x*y) % p
        for k in range(2*e-1, e-1, -1):
            c = r[k]
            if c:
                for j in range(e+1):
                    r[k-e+j] = (r[k-e+j] - c*mod[j]) % p
        return r[:e]
    def enc(v): return sum(c*p**i for i, c in enumerate(v))
    def dec(x): return [(x // p**i) % p for i in range(e)]
    for low in itertools.product(range(p), repeat=e):
        mod = list(low) + [1]
        if mod[0] == 0: continue
        # irreducible iff the multiplicative group generated has no zero divisors: check no root-ish via brute zero-divisor test
        ok = True
        for a in range(1, q):
            for b in range(1, q):
                if enc(pmul(dec(a), dec(b), mod)) == 0: ok = False; break
            if not ok: break
        if ok: break
    add = [[enc([(x+y) % p for x, y in zip(dec(a), dec(b))]) for b in range(q)] for a in range(q)]
    mul = [[enc(pmul(dec(a), dec(b), mod)) for b in range(q)] for a in range(q)]
    return p, e, add, mul, mod

def main():
    q = int(sys.argv[1]); out = sys.argv[2]
    p, e, add, mul, mod = gf(q)
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q): pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    idx = {t: i for i, t in enumerate(pts)}
    N = len(pts); assert N == q*q+q+1
    lines = []
    for L in pts:  # dual coordinates
        row = []
        for i, P in enumerate(pts):
            s = 0
            for u, v in zip(L, P): s = add[s][mul[u][v]]
            if s == 0: row.append(i)
        assert len(row) == q+1
        lines.append(row)
    with open(out, 'w') as f:
        f.write(f"{q} {N}\n")
        for r in lines: f.write(" ".join(map(str, r)) + "\n")
    with open(out + ".pts", 'w') as f:
        f.write(f"# PG(2,{q}) points, field poly (low->high) {mod}\n")
        for P in pts: f.write(" ".join(map(str, P)) + "\n")

if __name__ == '__main__':
    main()
