#!/usr/bin/env python3
"""Independent brute-force check of ksearch.c on small cases: builds PG(2,p) lines as explicit point sets (vectors),
the Singer cycle as the companion matrix, the union of cosets T + m Z_N as explicit points, and counts loads directly.
usage: python3 brute_check.py p m k Ccap"""
import sys, itertools
from collections import Counter
p, m, k, Ccap = map(int, sys.argv[1:5])
N = p * p + p + 1


def prim(p):
    for a in range(1, p):
        if p % 3 == 1 and pow(a, (p - 1) // 3, p) == 1: continue
        for b in range(p):
            for c in range(p):
                u, i = (1, 0, 0), 0
                while True:
                    t = u[2]; u = (t * a % p, (u[0] + t * b) % p, (u[1] + t * c) % p); i += 1
                    if u[1] == 0 and u[2] == 0: break
                    if i > N: break
                if i == N: return a, b, c
a, b, c = prim(p)
pts = []
u = (1, 0, 0)
for i in range(N):
    pts.append(u); t = u[2]; u = (t * a % p, (u[0] + t * b) % p, (u[1] + t * c) % p)
# all lines as dual vectors
def norm(v):
    for x in v:
        if x % p:
            inv = pow(x, p - 2, p); return tuple(y * inv % p for y in v)
lines = sorted({norm((x, y, z)) for x in range(p) for y in range(p) for z in range(p) if (x, y, z) != (0, 0, 0)})
assert len(lines) == N
inc = [[i for i, v in enumerate(pts) if (l[0] * v[0] + l[1] * v[1] + l[2] * v[2]) % p == 0] for l in lines]
hist = Counter()
for rest in itertools.combinations(range(1, m), k - 1):
    T = (0,) + rest
    inS = [ (i % m) in T for i in range(N)]
    loads = [sum(inS[i] for i in l) for l in inc]
    if min(loads) >= 1 and max(loads) <= Ccap: hist[max(loads)] += 1
cum = 0; out = []
for C in range(1, Ccap + 1): cum += hist[C]; out.append(cum)
print('poly', (a, b, c), 'cum', *out)
