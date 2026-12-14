"""PG(2,9) over GF(9) = F_3[i]/(i^2+1), ternary point-line code, hull, group generators.
Standalone (independent of plane.py). Elements of GF(9): a + b*i encoded as a + 3b."""
import numpy as np, itertools

Q = 9
def add(x, y): return ((x % 3 + y % 3) % 3) + 3 * ((x // 3 + y // 3) % 3)
def neg(x): return ((-(x % 3)) % 3) + 3 * ((-(x // 3)) % 3)
def mul(x, y):
    a, b = x % 3, x // 3; c, d = y % 3, y // 3
    return ((a * c - b * d) % 3) + 3 * ((a * d + b * c) % 3)
ADD = [[add(x, y) for y in range(Q)] for x in range(Q)]
MUL = [[mul(x, y) for y in range(Q)] for x in range(Q)]
INV = [0] + [next(y for y in range(1, Q) if MUL[x][y] == 1) for x in range(1, Q)]
FROB = [MUL[x][MUL[x][x]] for x in range(Q)]  # x^3

def normalize(v):
    for c in v:
        if c:
            ic = INV[c]
            return tuple(MUL[ic][t] for t in v)
    raise ValueError

PTS = sorted({normalize(v) for v in itertools.product(range(Q), repeat=3) if any(v)})
assert len(PTS) == 91
PIDX = {p: k for k, p in enumerate(PTS)}
def dot(u, v):
    s = 0
    for a, b in zip(u, v): s = ADD[s][MUL[a][b]]
    return s
# lines indexed by the same normalized triples (dual coordinates)
INC = np.zeros((91, 91), dtype=np.int64)  # INC[line, point]
for l, L in enumerate(PTS):
    for p, P in enumerate(PTS):
        if dot(L, P) == 0: INC[l, p] = 1
LINES = [tuple(np.nonzero(INC[l])[0]) for l in range(91)]
assert all(len(L) == 10 for L in LINES)
PENCIL = [tuple(np.nonzero(INC[:, p])[0]) for p in range(91)]

# ---------- F_3 linear algebra ----------
def rref(M):
    M = M.copy() % 3; r = 0; piv = []
    rows, cols = M.shape
    for c in range(cols):
        pr = next((i for i in range(r, rows) if M[i, c]), None)
        if pr is None: continue
        M[[r, pr]] = M[[pr, r]]
        if M[r, c] == 2: M[r] = (2 * M[r]) % 3
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % 3
        piv.append(c); r += 1
        if r == rows: break
    return M[:r], piv

def nullspace(M):
    R, piv = rref(M); n = M.shape[1]
    free = [c for c in range(n) if c not in piv]
    B = []
    for f in free:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for i, c in enumerate(piv): v[c] = (-R[i, f]) % 3
        B.append(v)
    return np.array(B, dtype=np.int64)

def rank(M): return rref(M)[0].shape[0]

def code_C(): return rref(INC)[0]                    # row space of lines
def hull():
    C = code_C(); Cperp = nullspace(C)
    # hull = C ∩ C^perp = vectors in C orthogonal to C: x = m C, m C C^T = 0
    G = (C @ C.T) % 3
    K = nullspace(G.T)   # m with m G = 0  <=> G^T m^T = 0
    H = (K @ C) % 3
    return rref(H)[0], C, Cperp

# ---------- collineations ----------
def apply_mat(Mt, P, frob=False):
    if frob: P = tuple(FROB[t] for t in P)
    v = [0, 0, 0]
    for i in range(3):
        s = 0
        for j in range(3): s = ADD[s][MUL[Mt[i][j]][P[j]]]
        v[i] = s
    return normalize(v)
def perm_of(Mt, frob=False):
    return np.array([PIDX[apply_mat(Mt, P, frob)] for P in PTS], dtype=np.int64)
def random_invertible(rng):
    while True:
        M = [[int(rng.integers(Q)) for _ in range(3)] for _ in range(3)]
        # determinant
        d = 0
        for (a, b, c), sgn in [((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)]:
            t = MUL[MUL[M[0][a]][M[1][b]]][M[2][c]]
            d = ADD[d][t if sgn == 1 else neg(t)]
        if d: return M
def gens():
    """generators of PGammaL(3,9) as point permutations"""
    g = 3  # i ; primitive element? use x = 1+i
    w = 1 + 3  # 1+i
    gl = []
    gl.append(perm_of([[w, 0, 0], [0, 1, 0], [0, 0, 1]]))
    gl.append(perm_of([[1, 1, 0], [0, 1, 0], [0, 0, 1]]))
    gl.append(perm_of([[0, 1, 0], [0, 0, 1], [1, 0, 0]]))
    gl.append(perm_of([[0, 1, 0], [1, 0, 0], [0, 0, 1]]))
    gl.append(perm_of([[1, 0, 0], [0, 1, 0], [0, 0, 1]], frob=True))
    return gl
