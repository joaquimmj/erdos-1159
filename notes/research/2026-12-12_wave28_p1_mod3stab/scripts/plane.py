"""PG(2,p), p prime: point/line indexing and line loads (numpy).

Normalisation of a nonzero triple (a,b,c) mod p:
  c != 0 -> (a/c, b/c, 1)  index a*p + b
  c == 0, b != 0 -> (a/b, 1, 0)  index p*p + a
  else -> (1,0,0)  index p*p + p
Lines use the same normalisation of their coefficient triple [u:v:w]
(line = {ux+vy+wz = 0}).
"""
import numpy as np


def norm_index(a, b, c, p):
    a = np.asarray(a) % p
    b = np.asarray(b) % p
    c = np.asarray(c) % p
    out = np.empty(a.shape, dtype=np.int64)
    m1 = c != 0
    ci = np.zeros_like(c)
    ci[m1] = np.array([pow(int(x), p - 2, p) for x in c[m1]]) if m1.any() else ci[m1]
    out[m1] = ((a[m1] * ci[m1]) % p) * p + (b[m1] * ci[m1]) % p
    m2 = (~m1) & (b != 0)
    if m2.any():
        bi = np.array([pow(int(x), p - 2, p) for x in b[m2]])
        out[m2] = p * p + (a[m2] * bi) % p
    m3 = (~m1) & (b == 0)
    out[m3] = p * p + p
    return out


def index_to_triple(i, p):
    if i < p * p:
        return (i // p, i % p, 1)
    if i < p * p + p:
        return (i - p * p, 1, 0)
    return (1, 0, 0)


def read_points(path):
    """Read a witness file with one homogeneous triple per line; '#' comments."""
    pts = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.replace(',', ' ').split()
            if len(parts) != 3:
                return None
            pts.append(tuple(int(x) for x in parts))
    return pts


def lines_through(pt, p):
    """Indices of the p+1 lines through the point pt (homogeneous triple)."""
    x, y, z = (v % p for v in pt)
    # basis u, v of the orthogonal complement {(l) : l.pt = 0}
    if z != 0:
        zi = pow(z, p - 2, p)
        u = (1, 0, (-x * zi) % p)
        v = (0, 1, (-y * zi) % p)
    elif y != 0:
        yi = pow(y, p - 2, p)
        u = (1, (-x * yi) % p, 0)
        v = (0, 0, 1)
    else:
        u = (0, 1, 0)
        v = (0, 0, 1)
    t = np.arange(p)
    A = (u[0] + t * v[0]) % p
    B = (u[1] + t * v[1]) % p
    Cc = (u[2] + t * v[2]) % p
    idx = norm_index(np.append(A, v[0]), np.append(B, v[1]), np.append(Cc, v[2]), p)
    return idx


def loads(points, p):
    """Line load vector y (length p^2+p+1) and the incidence lists per point."""
    N = p * p + p + 1
    y = np.zeros(N, dtype=np.int64)
    inc = []
    for pt in points:
        li = lines_through(pt, p)
        inc.append(li)
        y[li] += 1
    return y, inc


def dedup(points, p):
    idx = norm_index(np.array([q[0] for q in points]), np.array([q[1] for q in points]),
                     np.array([q[2] for q in points]), p)
    _, keep = np.unique(idx, return_index=True)
    return [points[k] for k in sorted(keep)]
