"""Point sets: repo witness loader (coordinate files 'x y z'), characteristic-3 two-graph sets."""
import numpy as np


def load_witness(P, path):
    pts = []
    for line in open(path):
        line = line.split('#')[0].strip()
        if not line:
            continue
        v = [int(t) % P.q for t in line.split()]
        if len(v) != 3:
            return None
        pts.append(v)
    if not pts:
        return None
    a = np.array(pts)
    idx = P.index(a[:, 0], a[:, 1], a[:, 2])
    return sorted(set(int(i) for i in idx))


def frob(F, x, k):
    for _ in range(k):
        x = F.mul[F.mul[x, x], x]
    return x


def twograph(P, k, g):
    """{(x, x^(3^k), 1)} u {(x, g x^(3^k), 1)} (x != 0) u {(1:0:0), (0:1:0)} ; characteristic 3."""
    F = P.F
    xs = np.arange(1, P.q)
    ys = frob(F, xs, k)
    one = np.ones_like(xs)
    A = P.index(xs, ys, one)
    B = P.index(xs, F.mul[g, ys], one)
    S = set(int(i) for i in A) | set(int(i) for i in B) | {0 * P.q, P.q * P.q}
    # (1:0:0) has index 0 (y=0,z=0), (0:1:0) has index q^2
    return sorted(S)
