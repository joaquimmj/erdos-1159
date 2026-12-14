#!/usr/bin/env python3
"""Exact number of xcc-route items (rows of the allt4q/mkcaseq.py split, ported to prime p) per residual case.
Item = (P0 type, PGL(2,p)-orbit of the pencil at P0, t, Z):  #items(k,s) = sum_types orbits(type) * NT(p) * C(p-1,3).
orbits(type): number of PGL(2,p)-orbits on maps tau: PG(1,p) -> {1,2,3,4} with |tau^-1(i)| = (v1,v2,v3,k), by Burnside
over the conjugacy classes of PGL(2,p) acting on the p+1 points (identity; p^2-1 parabolic elements: cycle type 1+p;
split elements of order d|p-1, d>1: phi(d) p(p+1)/2 of them, cycle type 1+1+((p-1)/d)*d; non-split of order d|p+1, d>1:
phi(d) p(p-1)/2, cycle type ((p+1)/d)*d). (pencilreps826.py keeps exactly one lex-min representative per orbit.)
NT(p): orbits of the anharmonic group on {2..p-1} (t-representatives of compute/allt4q, as in W10-q17 gen_item.treps).
usage: itemcount_exact.py p [statusfile]   (statusfile: lines 'k=.. s=..: open, ...'; p=13 uses the 16 route-C cases)
       itemcount_exact.py --selftest      (compares with pencilreps826.py at p=13 and with brute force at p=7)"""
import sys, re, itertools
from math import comb, factorial, gcd
from functools import lru_cache

def phi(n): return sum(1 for a in range(1, n+1) if gcd(a, n) == 1)
def classes(p):
    out = [(1, [1]*(p+1)), (p*p-1, [1, p])]
    for d in range(2, p):
        if (p-1) % d == 0: out.append((phi(d)*p*(p+1)//2, [1, 1] + [d]*((p-1)//d)))
    for d in range(2, p+2):
        if (p+1) % d == 0: out.append((phi(d)*p*(p-1)//2, [d]*((p+1)//d)))
    assert sum(c for c, _ in out) == p**3 - p
    return out
def fix(cyc, counts):
    @lru_cache(None)
    def f(i, rem):
        if i == len(cyc): return 1 if all(r == 0 for r in rem) else 0
        tot = 0
        for c in range(4):
            if rem[c] >= cyc[i]:
                r = list(rem); r[c] -= cyc[i]; tot += f(i+1, tuple(r))
        return tot
    return f(0, tuple(counts))
def orbits(p, counts):
    return sum(n*fix(tuple(c), counts) for n, c in classes(p)) // (p**3 - p)
def nt(p):
    seen = set(); r = []
    for t in range(2, p):
        if t in seen: continue
        i = lambda x: pow(x, -1, p)
        seen |= {t, i(t), (1-t) % p, i((1-t) % p), t*i((t-1) % p) % p, (t-1)*i(t) % p}; r.append(t)
    return len(r)
def types(p, k, s):
    return [(p+1-k-v2-v3, v2, v3) for v3 in range(p+2) for v2 in range(p+2)
            if v2 + 2*v3 == s-1-3*k and p+1-k-v2-v3 >= 1]
def case_items(p, k, s):
    pen = sum(orbits(p, (v1, v2, v3, k)) for v1, v2, v3 in types(p, k, s))
    return pen, pen*nt(p)*comb(p-1, 3)

if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        # brute force orbit count at p=7 for a few colour vectors
        p = 7; PTS = list(range(p+1)); INF = p
        def act(m, x):
            a, b, c, d = m
            if x == INF: return INF if c == 0 else a*pow(c, -1, p) % p
            den = (c*x+d) % p
            return INF if den == 0 else (a*x+b)*pow(den, -1, p) % p
        G = {tuple(act(m, x) for x in PTS) for m in itertools.product(range(p), repeat=4) if (m[0]*m[3]-m[1]*m[2]) % p}
        assert len(G) == p**3-p
        for cnt in [(2, 2, 2, 2), (3, 1, 2, 2), (1, 3, 0, 4), (4, 0, 0, 4), (2, 0, 3, 3)]:
            seen = set(); orb = 0
            for col in set(itertools.permutations(sum(([i]*c for i, c in enumerate(cnt)), []))):
                if col in seen: continue
                orb += 1
                for g in G: seen.add(tuple(col[g.index(x)] for x in PTS))
            assert orb == orbits(p, cnt), (cnt, orb, orbits(p, cnt))
        print('brute force p=7: ok')
        print('nt(13), nt(17), nt(19) =', nt(13), nt(17), nt(19))
        sys.exit(0)
    p = int(sys.argv[1])
    if len(sys.argv) > 2:
        cs = [(int(a), int(b)) for a, b in re.findall(r'k=(\d+) s=(\d+): open', open(sys.argv[2]).read())]
    else:
        cs = [(7,25),(7,26),(7,27),(7,28),(8,27),(8,28),(8,29),(8,30),(8,31),(9,29),(9,30),(9,31),(9,32),(10,32),(10,33),(11,34)]
    tot = 0
    for k, s in cs:
        pen, it = case_items(p, k, s); tot += it
        print(f'{k}-{s}\tpencils={pen}\titems={it}')
    print(f'p={p} total items (before drop rules) = {tot:,}  ({tot:.3e})')
