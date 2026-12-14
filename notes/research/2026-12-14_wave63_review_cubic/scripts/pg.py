"""Minimal PG(2,p) toolkit (p prime) for the wave-63 cubic review.

Points and lines share the same canonical index:
  (x,y,1) -> x*p+y,  (x,1,0) -> p*p+x,  (1,0,0) -> p*p+p.
Line with normal vector n contains point v iff n.v = 0 mod p.
Independent of the external notes' scripts.
"""
import numpy as np


def canon(v, p):
    v = [int(t) % p for t in v]
    if v[2]:
        i = pow(v[2], -1, p)
        return (v[0] * i % p, v[1] * i % p, 1)
    if v[1]:
        i = pow(v[1], -1, p)
        return (v[0] * i % p, 1, 0)
    return (1, 0, 0)


def index(v, p):
    x, y, z = canon(v, p)
    if z:
        return x * p + y
    if y:
        return p * p + x
    return p * p + p


def all_points(p):
    pts = np.zeros((p * p + p + 1, 3), dtype=np.int64)
    k = 0
    for x in range(p):
        for y in range(p):
            pts[k] = (x, y, 1)
            k += 1
    for x in range(p):
        pts[k] = (x, 1, 0)
        k += 1
    pts[k] = (1, 0, 0)
    return pts


def vindex(V, p):
    """Vectorised canonical index of an (n,3) array of nonzero vectors."""
    V = V % p
    n = V.shape[0]
    out = np.empty(n, dtype=np.int64)
    z = V[:, 2] != 0
    if z.any():
        inv = np.array([pow(int(t), -1, p) for t in range(1, p)], dtype=np.int64)
        iz = inv[V[z, 2] - 1]
        out[z] = (V[z, 0] * iz % p) * p + (V[z, 1] * iz % p)
    y = (~z) & (V[:, 1] != 0)
    if y.any():
        inv = np.array([pow(int(t), -1, p) for t in range(1, p)], dtype=np.int64)
        iy = inv[V[y, 1] - 1]
        out[y] = p * p + (V[y, 0] * iy % p)
    r = (~z) & (V[:, 1] == 0)
    out[r] = p * p + p
    return out


def incidence(p):
    """L[l] = sorted array of the p+1 point indices on line l (line index = index of its normal)."""
    pts = all_points(p)
    n = len(pts)
    # point-line incidence by dot product, chunked
    L = np.empty((n, p + 1), dtype=np.int32)
    chunk = max(1, 2_000_000 // n)
    for s in range(0, n, chunk):
        D = (pts[s:s + chunk] @ pts.T) % p
        for j in range(D.shape[0]):
            L[s + j] = np.nonzero(D[j] == 0)[0]
    return pts, L


def join_index(P, Q, p):
    a, b, c = P
    x, y, z = Q
    return index((b * z - c * y, c * x - a * z, a * y - b * x), p)


def chi(x, p):
    x %= p
    if x == 0:
        return 0
    return 1 if pow(x, (p - 1) // 2, p) == 1 else -1
