"""Shared helpers (W40-defect-ilp): finite fields by tables (prime q and q = 9, 27), PG(2,q) incidence,
line-centred coordinates, pencil data (loads n_m(c), defect polynomials E_m), set loading.

Coordinates for a line l and a point V in l: pick R0 in l (R0 != V) and O not in l, and use the frame
new (x, y, z) -> x R0 + y V + z O.  Then l = {z = 0}, V = (0,1,0), R_m = (1,m,0) = R0 + m V, and affine
points are (a, b) <-> a R0 + b V + O.  The line of slope m through (a, b) is y = m x + c with c = b - m a."""
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', '..'))
REPO = os.path.normpath(os.path.join(RES, '..', '..'))
sys.path.insert(0, os.path.join(RES, '2026-12-12_wave30_closure', 'scripts'))
import pg as _pg  # noqa: E402  (wave-30 toolkit: GF tables, PG point order of the index-based q = 9, 27 sets)

_PG = {}


def plane(q):
    if q not in _PG:
        _PG[q] = _pg.PG(q)
    return _PG[q]


class Fld:
    def __init__(self, q):
        G = plane(q); F = G.F
        self.q, self.p = q, F.p
        self.add, self.mul, self.neg, self.inv = F.add, F.mul, F.neg, F.inv
        self.sub = np.array([[F.add[a, F.neg[b]] for b in range(q)] for a in range(q)])
        # integer n -> field element n*1
        self.of_int = lambda n: int(n % F.p) if F.h == 1 else int(n % F.p)  # prime subfield elements are 0..p-1
        self.pw = np.zeros((q, q + 2), dtype=np.int64)
        for a in range(q):
            v = 1
            for j in range(q + 2):
                self.pw[a, j] = v; v = self.mul[v, a]


def load_coords(path, q):
    return _pg.read_coords(path, plane(q))


def load_index_set(path, i, key=None):
    d = json.load(open(path))
    return sorted(d[i] if key is None else d[key][i])


def mat_inv3(Fd, M):
    """inverse of a 3x3 matrix over the field (Gauss-Jordan with tables)."""
    A = [list(map(int, r)) + [int(i == j) for j in range(3)] for i, r in enumerate(M)]
    for c in range(3):
        piv = next(r for r in range(c, 3) if A[r][c])
        A[c], A[piv] = A[piv], A[c]
        iv = Fd.inv[A[c][c]]; A[c] = [int(Fd.mul[iv, x]) for x in A[c]]
        for r in range(3):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [int(Fd.sub[x, Fd.mul[f, y]]) for x, y in zip(A[r], A[c])]
    return [r[3:] for r in A]


def matvec(Fd, M, v):
    out = []
    for r in M:
        a = 0
        for x, y in zip(r, v):
            a = Fd.add[a, Fd.mul[x, y]]
        out.append(int(a))
    return out


def frame(q, l, V, rng=None):
    """returns (Minv, R0, O): Minv maps old homogeneous coords to new ones."""
    G = plane(q); Fd = Fld(q)
    pts = G.Lpts[l]
    R0 = next(int(x) for x in pts if x != V)
    O = next(x for x in range(G.N) if not G.I[l, x])
    M = [[int(G.P[R0][i]), int(G.P[V][i]), int(G.P[O][i])] for i in range(3)]  # columns R0, V, O
    return mat_inv3(Fd, M)


def pencil_data(q, S, l, V, C):
    """For line l, V in l: returns dict with
       A: list of affine (a,b) of S minus l; w = |S cap l|; e = |A| - q;
       dirs: list of m with R_m notin S; n[m]: length-q array of loads n_m(c) (points of A on y = mx+c);
       clean[m]: all n_m(c) in [1, C]."""
    G = plane(q); Fd = Fld(q)
    Minv = frame(q, l, V)
    Sset = set(S)
    A = []
    onl = []
    for P in S:
        x, y, z = matvec(Fd, Minv, G.P[P])
        if z == 0:
            onl.append((x, y))
        else:
            iz = Fd.inv[z]; A.append((int(Fd.mul[x, iz]), int(Fd.mul[y, iz])))
    # direction m of a point on l: (1, m, 0) up to scalar; V = (0,1,0)
    Sdirs = set()
    for x, y in onl:
        if x == 0:
            continue  # V
        Sdirs.add(int(Fd.mul[y, Fd.inv[x]]))
    a = np.array([u for u, _ in A]); b = np.array([v for _, v in A])
    n, clean, dirs = {}, {}, []
    for m in range(q):
        if m in Sdirs:
            continue
        c = Fd.sub[b, Fd.mul[m, a]]
        cnt = np.bincount(c, minlength=q)
        n[m] = cnt; clean[m] = bool(cnt.min() >= 1 and cnt.max() <= C); dirs.append(m)
    return dict(A=A, w=len(onl), e=len(A) - q, dirs=dirs, n=n, clean=clean, Fd=Fd)


def poly_from_roots(Fd, roots):
    """monic poly coefficients c[0..d], c[i] = coeff of X^{d-i}."""
    c = [1]
    for r in roots:
        nc = c + [0]
        for i in range(1, len(nc)):
            nc[i] = int(Fd.sub[nc[i], Fd.mul[r, c[i - 1]]])
        c = nc
    return c


def polymul(Fd, A, B):
    out = [0] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(B):
                out[i + j] = int(Fd.add[out[i + j], Fd.mul[x, y]])
    return out


def witnesses():
    """(label, q, S, C_nominal) for the prime and char-3 sets used here."""
    out = []
    R = os.path.join(REPO, 'results')
    for f, q, C in [('q7_cap4.txt', 7, 4), ('q11_cap4.txt', 11, 4), ('q13_cap5.txt', 13, 5), ('q17_cap5.txt', 17, 5),
                    ('q19_cap5.txt', 19, 5)]:
        out.append((f[:-4], q, load_coords(os.path.join(R, f), q), C))
    W32 = os.path.join(RES, '2026-12-12_wave32_target_cap4', 'data')
    for f in ['q7_cap4_k5_s16.txt', 'q7_cap4_k5_s17.txt', 'q7_cap4_k6_s19.txt', 'q7_cap4_k6_s20.txt']:
        out.append((f[:-4], 7, load_coords(os.path.join(W32, f), 7), 4))
    for f in ['arc28_4external.txt', 'set29_one_8secant.txt']:
        out.append(('q13nm_' + f[:-4], 13, load_coords(os.path.join(R, 'q13_nearmiss', f), 13), 4))
    W30 = os.path.join(RES, '2026-12-12_wave30_closure', 'data')
    for i in range(3):
        out.append((f'q9_set{i}', 9, load_index_set(os.path.join(W30, 'sets_q9.json'), i), 4))
    out.append(('q27_54set', 27, load_index_set(os.path.join(W30, 'sets_q27.json'), 0), 4))
    return out
