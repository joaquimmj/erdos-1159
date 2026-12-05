"""R10 (tight cases s = 3k+1 only): K up to PGL(2,p) on the pencil of P0 (re-choice of L0 among the tangents at P0).
canon_P(K): lexmin of g(K) over all g in PGL(2,p) with g(K) inside F_p (no infinity) and 0, 1 in g(K)."""
import itertools, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from gen2 import canon_X
INF = None
def mob(a, b, c, d, x, p):  # x -> (a x + b)/(c x + d) on P^1(F_p), INF = None
    if x is INF: return INF if c == 0 else a * pow(c, -1, p) % p
    den = (c * x + d) % p
    return INF if den == 0 else (a * x + b) * pow(den, -1, p) % p
def pgl(p):
    G = []
    for a, b, c, d in itertools.product(range(p), repeat=4):
        if (a * d - b * c) % p and next(v for v in (c, d) if v) == 1 if (c or d) else False:
            G.append((a, b, c, d))
    return G
def canon_P(K, p, G):
    best = None
    for g in G:
        im = [mob(*g, x, p) for x in K]
        if INF in im or 0 not in im or 1 not in im: continue
        im = tuple(sorted(im))
        if best is None or im < best: best = im
    return best
if __name__ == "__main__":
    p, k = int(sys.argv[1]), int(sys.argv[2])
    G = pgl(p); assert len(G) == p * (p * p - 1), len(G)
    for M in canon_X(p, k):
        K = (0, 1) + M
        if canon_P(K, p, G) == K: print(".".join(map(str, M)))
