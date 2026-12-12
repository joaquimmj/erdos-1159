"""Hermitian unital in PG(2,9): loads 1 or 4, so all loads are nonzero mod 5 (5 | 9+1):
B_5(9) holds although c(PG(2,9)) = 4 < 5.  F_9 = F_3[i], i^2 = -1.
Also lists an odd prime r >= 5 dividing 3^k+1 for k = 2..12 (none of 3^k+1 is a power of 2)."""
import itertools
els = [(a, b) for a in range(3) for b in range(3)]
mul = lambda x, y: ((x[0]*y[0] - x[1]*y[1]) % 3, (x[0]*y[1] + x[1]*y[0]) % 3)
add = lambda x, y: ((x[0]+y[0]) % 3, (x[1]+y[1]) % 3)
inv = {x: next(y for y in els if mul(x, y) == (1, 0)) for x in els if x != (0, 0)}
def nm(v):
    for x in v:
        if x != (0, 0):
            return tuple(mul(c, inv[x]) for c in v)
pts = sorted({nm(v) for v in itertools.product(els, repeat=3) if any(x != (0, 0) for x in v)})
assert len(pts) == 91
def pw(x, e):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def dot(a, b):
    r = (0, 0)
    for x, y in zip(a, b): r = add(r, mul(x, y))
    return r
U = [P for P in pts if add(add(pw(P[0], 4), pw(P[1], 4)), pw(P[2], 4)) == (0, 0)]
loads = [sum(1 for P in U if dot(L, P) == (0, 0)) for L in pts]
print(f"PG(2,9) Hermitian unital: |U|={len(U)}, load set {sorted(set(loads))}, #loads=0 mod 5: {sum(l % 5 == 0 for l in loads)}")
for k in range(2, 13):
    n = 3**k + 1
    ps = [d for d in range(5, n + 1) if n % d == 0 and all(d % j for j in range(2, int(d**.5) + 1))]
    print(f"3^{k}+1 = {n}: smallest prime divisor >= 5: {ps[0] if ps else None}")
