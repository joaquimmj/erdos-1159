"""Minimal PG(2,p) helpers for prime p (normalised points, line loads, projectivities, Hesse pencil)."""
import numpy as np, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))


def all_points(p):
    """Normalised reps: (1,y,z), (0,1,z), (0,0,1) -- last nonzero... we use first nonzero = 1."""
    P = []
    for y in range(p):
        for z in range(p):
            P.append((1, y, z))
    for z in range(p):
        P.append((0, 1, z))
    P.append((0, 0, 1))
    return np.array(P, dtype=np.int64)


def norm(v, p):
    v = np.asarray(v, dtype=np.int64) % p
    if v.ndim == 1:
        v = v[None, :]
    out = v.copy()
    for i in range(len(v)):
        for k in range(3):
            if v[i, k]:
                inv = pow(int(v[i, k]), p - 2, p)
                out[i] = v[i] * inv % p
                break
    return out


def index_of(V, p):
    """Index in all_points ordering of normalised vectors V (n x 3)."""
    V = norm(V, p)
    idx = np.empty(len(V), dtype=np.int64)
    a = V[:, 0] == 1
    idx[a] = V[a, 1] * p + V[a, 2]
    b = (V[:, 0] == 0) & (V[:, 1] == 1)
    idx[b] = p * p + V[b, 2]
    c = (V[:, 0] == 0) & (V[:, 1] == 0)
    idx[c] = p * p + p
    return idx


def read_set(path):
    pts = []
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith('#'):
            continue
        pts.append([int(x) for x in ln.split()[:3]])
    return np.array(pts, dtype=np.int64)


def loads(S, p, P=None):
    """Load of every line (lines indexed like points, dual coordinates)."""
    if P is None:
        P = all_points(p)
    L = np.zeros(len(P), dtype=np.int64)
    for i in range(0, len(S), 64):
        L += ((P @ S[i:i + 64].T) % p == 0).sum(1)
    return L


def hesse_param(X, p):
    """t with x^3+y^3+z^3 = t xyz ; -1 if xyz = 0."""
    X = np.asarray(X, dtype=np.int64)
    c = (X[:, 0] ** 3 + X[:, 1] ** 3 + X[:, 2] ** 3) % p
    m = X[:, 0] * X[:, 1] % p * X[:, 2] % p
    t = np.full(len(X), -1, dtype=np.int64)
    nz = m != 0
    t[nz] = c[nz] * np.array([pow(int(v), p - 2, p) for v in m[nz]], dtype=np.int64) % p
    return t


def on_hesse(X, p, t):
    X = np.asarray(X, dtype=np.int64)
    return ((X[:, 0] ** 3 + X[:, 1] ** 3 + X[:, 2] ** 3 - t * (X[:, 0] * X[:, 1] % p) * X[:, 2]) % p) == 0


def root3(p):
    for g in range(2, p):
        w = pow(g, (p - 1) // 3, p)
        if w != 1:
            return w


def proj_key(M, p):
    f = (np.asarray(M, dtype=np.int64) % p).flatten()
    for a in f:
        if a:
            inv = pow(int(a), p - 2, p)
            return tuple((f * inv % p).tolist())


def solve_proj(src, dst, p):
    """Projectivity mapping 4 points src[i] -> dst[i] (general position); returns 3x3 or None."""
    def frame(Q):
        A = np.array(Q[:3], dtype=np.int64).T % p
        # solve A c = Q[3]
        c = solve3(A, np.array(Q[3]) % p, p)
        if c is None or any(int(x) % p == 0 for x in c):
            return None
        return A * c[None, :] % p
    A = frame(src); B = frame(dst)
    if A is None or B is None:
        return None
    Ai = inv3(A, p)
    return B @ Ai % p


def det3(A, p):
    A = [[int(x) for x in r] for r in A]
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])) % p


def inv3(A, p):
    A = [[int(x) for x in r] for r in A]
    d = det3(A, p)
    if d == 0:
        return None
    di = pow(d, p - 2, p)
    C = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m = [[A[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
            C[j][i] = ((-1) ** (i + j)) * (m[0][0] * m[1][1] - m[0][1] * m[1][0])
    return np.array(C, dtype=np.int64) * di % p


def solve3(A, b, p):
    Ai = inv3(A, p)
    if Ai is None:
        return None
    return Ai @ np.asarray(b, dtype=np.int64) % p
