#!/usr/bin/env python3
"""Full verification of H_{s,t}-invariant candidates: S = (union of orbits O_c = {(x,y,1): y^s x^-t = c}, c in T)
plus any subset of the three vertices; computes the load of every line of PG(2,p) directly (point-line incidence
enumeration) and reports the vertex choices giving loads in [1, C].
Usage: python3 hst_verify.py p s t C c1 c2 ...   (or reads 'p s t C : c1 c2 ...' lines from stdin with -)"""
import sys, itertools

def norm_line(a, b, c, p):
    for v in (a, b, c):
        if v % p:
            iv = pow(v, p - 2, p); return (a * iv % p, b * iv % p, c * iv % p)

def pencil(P, p):
    # all lines through P: span of two vectors orthogonal to P
    x, y, z = P
    basis = []
    for cand in [(y, (-x) % p, 0), (z, 0, (-x) % p), (0, z, (-y) % p)]:
        if any(cand) and (not basis or not all((cand[i] * basis[0][j] - cand[j] * basis[0][i]) % p == 0 for i in range(3) for j in range(3))):
            basis.append(cand)
        if len(basis) == 2: break
    u, v = basis
    L = [norm_line(*u, p)] + [norm_line(*[(lam * u[i] + v[i]) % p for i in range(3)], p) for lam in range(p)]
    return L

def check(p, s, t, C, T):
    pts = []
    for x in range(1, p):
        for y in range(1, p):
            if pow(y, s, p) * pow(x, (p - 1 - t) % (p - 1), p) % p in T: pts.append((x, y, 1))
    V = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    nlines = p * p + p + 1
    base = {}
    for P in pts:
        for L in pencil(P, p): base[L] = base.get(L, 0) + 1
    vp = [set(pencil(v, p)) for v in V]
    res = []
    for mask in range(8):
        lo, hi, zero = 10 ** 9, 0, 0
        # lines with no torus point have load = vertex contributions only
        loads = dict(base)
        for i in range(3):
            if mask >> i & 1:
                for L in vp[i]: loads[L] = loads.get(L, 0) + 1
        zero = nlines - len(loads)
        vals = list(loads.values())
        mn = 0 if zero else min(vals); mx = max(vals)
        if mn >= 1 and mx <= C: res.append((mask, len(pts) + bin(mask).count('1'), mn, mx))
    return len(pts), res

if __name__ == '__main__':
    a = sys.argv[1:]
    p, s, t, C = map(int, a[:4]); T = set(map(int, a[4:]))
    n, res = check(p, s, t, C, T)
    print(f'p={p} (s,t)=({s},{t}) C={C} T={sorted(T)} torus points={n} valid vertex masks (mask,|S|,min,max): {res}')
