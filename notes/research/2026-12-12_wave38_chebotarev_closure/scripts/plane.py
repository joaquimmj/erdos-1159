"""Point/line incidence helpers for PG(2,p), p prime (numpy).

Line indexing:
  non-vertical  y = a x + b      -> a*p + b          (p^2 lines)
  vertical      x = c            -> p^2 + c          (p lines)
  line at infinity z = 0         -> p^2 + p
Point encodings: affine (x,y,1) as ('A', x, y); at infinity (1:a:0) as ('I', a); (0:1:0) as ('V',).
"""
import numpy as np


def nlines(p):
    return p * p + p + 1


def line_hits_affine(p, xs, ys):
    """Return hit-count array over all lines for affine points (xs, ys) (numpy int arrays)."""
    cnt = np.zeros(nlines(p), dtype=np.int32)
    a = np.arange(p, dtype=np.int64)
    for x0, y0 in zip(xs.tolist(), ys.tolist()):
        b = (y0 - a * x0) % p
        np.add.at(cnt, a * p + b, 1)
        cnt[p * p + x0] += 1
    return cnt


def line_hits_affine_fast(p, xs, ys):
    """Vectorised version: same result as line_hits_affine."""
    xs = np.asarray(xs, dtype=np.int64)
    ys = np.asarray(ys, dtype=np.int64)
    a = np.arange(p, dtype=np.int64)
    idx = a[None, :] * p + ((ys[:, None] - a[None, :] * xs[:, None]) % p)
    cnt = np.bincount(idx.ravel(), minlength=nlines(p)).astype(np.int32)
    cnt[p * p: p * p + p] += np.bincount(xs, minlength=p).astype(np.int32)
    return cnt


def add_infinite_points(p, cnt, slopes, vert):
    """Add points (1:a:0) for a in slopes, and (0:1:0) if vert."""
    for a in slopes:
        cnt[a * p: a * p + p] += 1
        cnt[p * p + p] += 1
    if vert:
        cnt[p * p: p * p + p] += 1
        cnt[p * p + p] += 1
    return cnt


def eval_poly_grid(p, coeffs):
    """coeffs: dict (i,j,k)->c for homogeneous F(x,y,z); evaluate F(x,y,1) on F_p^2 grid.
    Returns array V[x,y]."""
    x = np.arange(p, dtype=np.int64)
    X = x[:, None]
    Y = x[None, :]
    maxd = max(i + j + k for (i, j, k) in coeffs)
    xp = [np.ones_like(x)]
    for _ in range(maxd):
        xp.append((xp[-1] * x) % p)
    V = np.zeros((p, p), dtype=np.int64)
    for (i, j, k), c in coeffs.items():
        V = (V + c * (xp[i][:, None] * xp[j][None, :] % p)) % p
    return V


def curve_points(p, coeffs):
    """F_p-points of the projective curve F=0 (F homogeneous). Returns (xs, ys, slopes_inf, vert_inf)."""
    V = eval_poly_grid(p, coeffs)
    xs, ys = np.nonzero(V == 0)
    d = max(i + j + k for (i, j, k) in coeffs)
    # points at infinity (1:a:0): F(1,a,0) = 0 ; (0:1:0): F(0,1,0)=0
    top = {(i, j): c for (i, j, k), c in coeffs.items() if k == 0}
    a = np.arange(p, dtype=np.int64)
    val = np.zeros(p, dtype=np.int64)
    ap = [np.ones_like(a)]
    for _ in range(d):
        ap.append((ap[-1] * a) % p)
    for (i, j), c in top.items():
        val = (val + c * ap[j]) % p
    slopes = np.nonzero(val == 0)[0].tolist()
    vert = (top.get((0, d), 0) % p) == 0
    return xs, ys, slopes, vert


def random_curve(p, d, rng):
    coeffs = {}
    for i in range(d + 1):
        for j in range(d + 1 - i):
            k = d - i - j
            coeffs[(i, j, k)] = int(rng.integers(0, p))
    return coeffs


def der_ratio(d):
    """der(d)/d! = sum_{j<=d} (-1)^j / j!"""
    s, f = 0.0, 1.0
    for j in range(d + 1):
        if j > 0:
            f *= j
        s += (-1) ** j / f
    return s
