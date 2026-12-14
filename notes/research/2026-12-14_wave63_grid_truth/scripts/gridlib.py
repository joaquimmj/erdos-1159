"""Shared helpers for the grid_truth track (wave 63).

Plane PG(2,p), p prime. Points are indexed 0..N-1, N = p^2+p+1, with the
standard enumeration (a,b,1), (a,1,0), (1,0,0).  Lines use the same indexing
via duality (line [u:v:w] contains (x:y:z) iff ux+vy+wz = 0).

Grid statistics (numpy, exact):
  op[x,y] = third point of the unique *selected* triple through x,y, or -1.
  A 2-row partial grid is (x,y,z,w) with a=op[x,y], b=op[z,w], c=op[x,z],
  d=op[y,w], e1=op[a,b], e2=op[c,d] all defined and x,y,z,w,a,b,c,d distinct
  (this is exactly the W5 'tot' of med_exact.py).  It is closed if e1 == e2
  and e1 is not among the 8 entries.  kappa = closed/tot, and n*kappa is the
  normalised closure rate (about 1 for random Steiner systems, n for cubics).
  G = number of closed ordered grids; G/n^4 is the grid density.
"""
import itertools
import numpy as np


def plane(p):
    pts = [(a, b, 1) for a in range(p) for b in range(p)]
    pts += [(a, 1, 0) for a in range(p)] + [(1, 0, 0)]
    idx = {pt: i for i, pt in enumerate(pts)}
    P = np.array(pts, dtype=np.int64)
    N = len(pts)
    inc = np.zeros((N, N), dtype=bool)  # inc[line, point]; chunked to save memory
    for s in range(0, N, 512):
        inc[s:s + 512] = (P[s:s + 512] @ P.T) % p == 0
    lp = [np.nonzero(inc[l])[0] for l in range(len(pts))]
    pl = lp                              # self-dual enumeration
    return pts, idx, P, inc, np.array(lp), np.array(pl)


def norm(v, p):
    v = [x % p for x in v]
    for i in (2, 1, 0):
        if v[i]:
            inv = pow(v[i], p - 2, p)
            w = tuple(x * inv % p for x in v)
            return w
    raise ValueError("zero vector")


def canon(v, p):
    """Normalise to the enumeration used by plane(): last nonzero coord 1,
    and for z = 0 points make y = 1, or x = 1."""
    x, y, z = [t % p for t in v]
    if z:
        i = pow(z, p - 2, p); return (x * i % p, y * i % p, 1)
    if y:
        i = pow(y, p - 2, p); return (x * i % p, 1, 0)
    return (1, 0, 0)


def load_points(fn):
    pts = []
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        pts.append(tuple(int(t) for t in line.split()[:3]))
    return pts


def lines_of(S, p, idx, inc):
    """Return dict line -> list of positions in S (indices into list S)."""
    Si = np.array([idx[canon(s, p)] for s in S])
    sub = inc[:, Si]
    out = {}
    for l in np.nonzero(sub.sum(1) >= 1)[0]:
        out[int(l)] = list(np.nonzero(sub[l])[0])
    return out, sub.sum(1)


def op_from_triples(n, triples):
    op = -np.ones((n, n), dtype=np.int64)
    for t in triples:
        for x, y, z in itertools.permutations(t):
            if op[x, y] >= 0 and op[x, y] != z:
                raise ValueError("pair in two triples")
            op[x, y] = z
    return op


def grid_stats(op):
    """Exact (closed, tot, G) for a single-valued partial Steiner operation.
    closed == G here (a closed partial grid is a grid)."""
    n = op.shape[0]
    tot = 0
    closed = 0
    Z = np.arange(n)
    W = np.arange(n)
    for x in range(n):
        c = op[x]                     # c[z] = op[x,z]
        for y in range(n):
            a = op[x, y]
            if a < 0:
                continue
            d = op[y]                 # d[w] = op[y,w]
            b = op                    # b[z,w] = op[z,w]
            m = (c[:, None] >= 0) & (b >= 0) & (d[None, :] >= 0)
            if not m.any():
                continue
            cc = np.broadcast_to(c[:, None], (n, n))
            dd = np.broadcast_to(d[None, :], (n, n))
            zz = np.broadcast_to(Z[:, None], (n, n))
            ww = np.broadcast_to(W[None, :], (n, n))
            e1 = np.where(m, op[a][np.where(b >= 0, b, 0)], -1)
            e2 = np.where(m, op[np.where(cc >= 0, cc, 0), np.where(dd >= 0, dd, 0)], -1)
            m &= (e1 >= 0) & (e2 >= 0)
            # distinctness of the 8 entries x,y,a,z,w,b,c,d
            ent = [np.full((n, n), x), np.full((n, n), y), np.full((n, n), a), zz, ww, b, cc, dd]
            for i in range(8):
                for j in range(i + 1, 8):
                    if i < 3 and j < 3:
                        continue
                    m &= ent[i] != ent[j]
            t = int(m.sum())
            if t == 0:
                continue
            tot += t
            ok = m & (e1 == e2)
            for e in ent:
                ok &= e1 != e
            closed += int(ok.sum())
    return closed, tot


def summarize(op, label=""):
    n = op.shape[0]
    closed, tot = grid_stats(op)
    kappa = closed / tot if tot else float('nan')
    G = closed
    dens = G / float(n) ** 4
    ntrip = int((op >= 0).sum()) // 6
    pairs = n * (n - 1) // 2
    defect = pairs - 3 * ntrip          # pairs not in a selected triple
    return dict(label=label, n=n, triples=ntrip, uncovered_pairs=defect,
                uncovered_frac=defect / pairs, tot=tot, closed=closed,
                kappa=kappa, n_kappa=n * kappa, G=G, G_over_n4=dens,
                n_G_over_n4=n * dens)


def max_on_cubic(R, p, trials=400, rng=None):
    """Largest number of points of R found on one plane cubic (RANSAC over 9-subsets
    + nullspace).  Lower bound on the true maximum; exact when a cubic holds > ~1/3."""
    rng = rng or np.random.default_rng(1)
    R = [canon(r, p) for r in R]
    mons = [(i, j, 3 - i - j) for i in range(4) for j in range(4 - i)]
    M = np.array([[pow(x, i, p) * pow(y, j, p) * pow(z, k, p) % p for (i, j, k) in mons]
                  for (x, y, z) in R], dtype=np.int64)
    best = 0
    n = len(R)
    if n < 9:
        return n
    for _ in range(trials):
        sel = rng.choice(n, 9, replace=False)
        v = nullvec(M[sel], p)
        if v is None:
            continue
        cnt = int(((M @ v) % p == 0).sum())
        best = max(best, cnt)
    return best


def nullvec(A, p):
    """A nonzero vector in the right nullspace of A over F_p (A has 9 rows, 10 cols)."""
    A = A.copy() % p
    r, c = A.shape
    piv = []
    row = 0
    for col in range(c):
        pr = None
        for i in range(row, r):
            if A[i, col]:
                pr = i; break
        if pr is None:
            continue
        A[[row, pr]] = A[[pr, row]]
        A[row] = A[row] * pow(int(A[row, col]), p - 2, p) % p
        for i in range(r):
            if i != row and A[i, col]:
                A[i] = (A[i] - A[i, col] * A[row]) % p
        piv.append(col); row += 1
        if row == r:
            break
    free = [j for j in range(c) if j not in piv]
    if not free:
        return None
    f = free[0]
    v = np.zeros(c, dtype=np.int64); v[f] = 1
    for i, pc in enumerate(piv):
        v[pc] = (-A[i, f]) % p
    return v
