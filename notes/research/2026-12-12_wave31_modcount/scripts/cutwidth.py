"""Transfer-matrix width along a point order: at each cut, number of 'open' lines (points on both
sides).  A transfer matrix / DP along the order needs state >= product over open lines of the
possible partial loads, i.e. >= 2^{open lines}.  Orders tried: Singer cyclic order (all multipliers t,
i.e. point order t*i mod n) and the greedy line-completion order.  Primes q only (Singer via
difference set found by brute force on PG(2,q) coordinates is avoided: we use the cyclic structure
from a primitive cubic)."""
import itertools
from plane import plane
from writeplane import good_order

def singer_diffset(q):
    # F_{q^3} = F_q[x]/(f), f primitive cubic; points = x^i, i mod n; line = {i : Tr-like coordinate 0}
    n = q * q + q + 1
    for c0, c1, c2 in itertools.product(range(q), repeat=3):
        f = (c0, c1, c2)  # x^3 = c0 + c1 x + c2 x^2
        if c0 == 0: continue
        v = (1, 0, 0); pts = []
        def mulx(v):
            a, b, c = v
            return ((c * c0) % q, (a + c * c1) % q, (b + c * c2) % q)
        seen = set(); ok = True
        for i in range(n):
            # projective normalisation
            for k in (2, 1, 0):
                if v[k]:
                    inv = pow(v[k], q - 2, q); key = tuple((x * inv) % q for x in v); break
            if key in seen: ok = False; break
            seen.add(key); pts.append(key); v = mulx(v)
        if ok and len(seen) == n:
            D = [i for i, pt in enumerate(pts) if pt[0] == 0]  # line a=0
            return n, D
    return None

def width(order, lines, n):
    pos = {p: i for i, p in enumerate(order)}
    span = [(min(pos[p] for p in l), max(pos[p] for p in l)) for l in lines]
    return max(sum(1 for a, b in span if a < t <= b) for t in range(1, n))

for q in (3, 5, 7, 11, 13):
    n, D = singer_diffset(q)
    lines_s = [[(d + s) % n for d in D] for s in range(n)]
    best = min(width([(t * i) % n for i in range(n)], lines_s, n) for t in range(1, n) if __import__('math').gcd(t, n) == 1)
    P, lines, idx, A, M = plane(q)
    g = width(good_order(len(P), lines), lines, len(P))
    print(f"q={q} n={n}: min over Singer multipliers of max open lines = {best}; greedy order = {g}; n/2 = {n/2:.0f}")
