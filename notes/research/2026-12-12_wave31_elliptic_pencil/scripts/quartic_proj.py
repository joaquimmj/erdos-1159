"""Genus-1 normal quartic E = Q1 cap Q2 in P^3(F_p), projected from a point c not on E to P^2.
Lines of P^2 <-> planes of P^3 through c; a plane section of E is a degree-4 divisor (hyperplane
sections sum to a constant in the group law), so every line meets the image in <= 4 points
(counted on E). Reports the fraction of planes through c with no rational point of E, versus the
S_4 derangement fraction 9/24 = 0.375 (Chebotarev heuristic), and the same for a union of k
random such curves (k independent quadric pairs and centres) versus 0.375^k.
Usage: python3 quartic_proj.py p k [seed]"""
import sys
import random
import itertools
import numpy as np

p = int(sys.argv[1])
k = int(sys.argv[2])
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)

# points of P^3, normalised
pts = []
for a in itertools.product(range(p), repeat=3):
    pts.append((1,) + a)
for a in itertools.product(range(p), repeat=2):
    pts.append((0, 1) + a)
for a in range(p):
    pts.append((0, 0, 1, a))
pts.append((0, 0, 0, 1))
P = np.array(pts, dtype=np.int64)


def rand_quad():
    M = np.array([[rng.randrange(p) for _ in range(4)] for _ in range(4)], dtype=np.int64)
    return (M + M.T) % p


def qv(M, X):
    return np.einsum("ij,jk,ik->i", X, M, X) % p


def planes_through(c):
    # planes = dual points h with h.c = 0
    d = (P @ np.array(c)) % p
    return P[d == 0]


c = pts[rng.randrange(len(pts))]
H = planes_through(c)
miss_all = np.ones(len(H), dtype=bool)
tot = np.zeros(len(H), dtype=np.int64)
for j in range(k):
    while True:
        A, B = rand_quad(), rand_quad()
        on = (qv(A, P) == 0) & (qv(B, P) == 0)
        cin = ((qv(A, np.array([c])) == 0) & (qv(B, np.array([c])) == 0))[0]
        if on.sum() > 0 and not cin:
            break
    E = P[on]
    inc = (H @ E.T) % p == 0
    loads = inc.sum(axis=1)
    hit = loads > 0
    miss_all &= ~hit
    tot += loads
    print({"curve": j, "|E(F_p)|": len(E), "planes": len(H), "miss frac": round(1 - hit.mean(), 4),
           "max load": int(loads.max()), "union miss frac": round(miss_all.mean(), 4),
           "0.375^(j+1)": round(0.375 ** (j + 1), 4), "union max load": int(tot.max())})
