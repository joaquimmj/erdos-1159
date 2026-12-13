"""Linear systems for direction-dependent partition-of-unity weights, and D_min computations.

Rows: affine lines (m, b): y = m x + b for m in F_q, and (q, c): x = c (vertical). Each row asks
  sum_{P in S on the line} w(P, m) = 1.
Models:
  'hom' : affine P has f_P(m) = sum_{k<=D} a_{P,k} m^k at finite m and a_{P,D} at the vertical direction
          (binary form of degree D at representatives (1,m), (0,1)).
  'sep' : same at finite m; free value v_P at the vertical direction.
  ideal points of S: one free scalar each (they lie only on the lines of their own direction).
Options: only_small (V2: keep rows with |S cap L| <= 2), prime_coeffs (V3: unknowns in F_p, equations
expanded digitwise), v1 (global polynomial G(x,y,m) of total degree <= D, see build_v1)."""
import ctypes, os
import numpy as np

_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), "libgelim.so"))
_lib.gelim.restype = ctypes.c_int


def gelim(F, M):
    """M: int array nr x (nc+1) over F. Returns (solvable, rankA, solution or None)."""
    nr, W = M.shape
    nc = W - 1
    A = np.ascontiguousarray(M, dtype=np.uint8)
    tabs = [np.ascontiguousarray(t, dtype=np.uint8) for t in (F.add, F.mul, F.neg, F.inv)]
    rk = ctypes.c_int(0)
    sol = np.zeros(max(nc, 1), dtype=np.uint8)
    ptr = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    ok = _lib.gelim(nr, nc, ptr(A), F.q, *[ptr(t) for t in tabs], ctypes.byref(rk), ptr(sol))
    return bool(ok), rk.value, (sol[:nc].astype(np.int64) if ok else None)


def matvec(F, M, x):
    """(A x) over F, A = M[:, :-1]; plain loops over nonzeros (independent of the C code)."""
    A = M[:, :-1]
    out = np.zeros(A.shape[0], dtype=np.int64)
    rows, cols = np.nonzero(A)
    for r, c in zip(rows.tolist(), cols.tolist()):
        if x[c]:
            out[r] = F.add[out[r], F.mul[A[r, c], x[c]]]
    return out


class Instance:
    def __init__(self, F, S):
        self.F, self.S = F, S
        q = F.q
        aff, ide = S
        self.aff, self.ide = aff, ide
        # incidences: for each affine point, row index per direction
        self.inc = []  # list of (point idx, direction, row)
        for i, (x, y) in enumerate(aff):
            for m in range(q):
                b = F.sub(y, int(F.mul[m, x]))
                self.inc.append((i, m, m * q + b))
            self.inc.append((i, q, q * q + x))
        L = np.zeros((q + 1) * q, dtype=np.int64)
        for (i, m, r) in self.inc:
            L[r] += 1
        for d in ide:
            L[d * q:(d + 1) * q] += 1
        self.load = L
        self.mpow = np.array([[F.pw(m, k) for k in range(2 * q + 2)] for m in range(q)], dtype=np.int64)

    def build(self, D, model="hom", only_small=False):
        F, q = self.F, self.F.q
        na, ni = len(self.aff), len(self.ide)
        per = D + 1 + (1 if model == "sep" else 0)
        nc = na * per + ni
        rows = np.arange((q + 1) * q)
        if only_small:
            rows = rows[self.load <= 2]
        rmap = -np.ones((q + 1) * q, dtype=np.int64)
        rmap[rows] = np.arange(len(rows))
        M = np.zeros((len(rows), nc + 1), dtype=np.int64)
        M[:, nc] = 1
        for (i, m, r) in self.inc:
            rr = rmap[r]
            if rr < 0:
                continue
            if m < q:
                M[rr, i * per:i * per + D + 1] = self.mpow[m, :D + 1]
            else:
                M[rr, i * per + (D if model == "hom" else D + 1)] = 1
        for j, d in enumerate(self.ide):
            for b in range(q):
                rr = rmap[d * q + b]
                if rr >= 0:
                    M[rr, na * per + j] = 1
        return M

    def solve(self, D, model="hom", only_small=False, prime_coeffs=False, check=True):
        M = self.build(D, model, only_small)
        F = self.F
        if prime_coeffs and F.h > 1:
            from ff import GF
            Fp = GF(F.p, 1)
            nr, W = M.shape
            M2 = np.zeros((nr * F.h, W), dtype=np.int64)
            for k in range(F.h):
                M2[k::F.h, :] = F.dig[M][:, :, k]
            ok, rk, sol = gelim(Fp, M2)
            if ok and check:
                assert (matvec(Fp, M2, sol) == M2[:, -1]).all()
            return ok, rk, M.shape
        ok, rk, sol = gelim(F, M)
        if ok and check:
            assert (matvec(F, M, sol) == M[:, -1]).all(), "solution check failed"
        return ok, rk, M.shape


def dmin_sep(inst, **kw):
    """least D with the (monotone) separate-block model solvable; binary search on [0, q-1]."""
    q = inst.F.q
    lo, hi = 0, q - 1
    assert inst.solve(hi, "sep", **kw)[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if inst.solve(mid, "sep", **kw)[0]:
            hi = mid
        else:
            lo = mid + 1
    return lo


def dmin_hom(inst, start=0, **kw):
    """least D with the homogeneous model solvable (scan upward; not monotone in general)."""
    q = inst.F.q
    for D in range(start, q + 1):
        if inst.solve(D, "hom", **kw)[0]:
            return D
    return None


def _echelon_greedy(F, vecs):
    """indices of a greedy maximal independent subsequence of vecs (list of int arrays over F)."""
    piv = []  # list of (pivot position, normalised row)
    keep = []
    for idx, v in enumerate(vecs):
        v = v.copy()
        for (pc, r) in piv:
            c = v[pc]
            if c:
                v = F.add[v, F.mul[F.neg[c], r]]
        nz = np.nonzero(v)[0]
        if len(nz):
            pc = nz[0]
            v = F.mul[F.inv[v[pc]], v]
            piv.append((pc, v))
            keep.append(idx)
            if len(piv) == len(v):
                break
    return keep


class V1:
    """global weight rule: w(P, m) = G(x_P, y_P, m) with total degree <= D at finite slopes, G_v(x, y) of degree
    <= D at the vertical direction, free scalars at the ideal points of S."""

    def __init__(self, inst):
        self.inst = inst
        F, q = inst.F, inst.F.q
        aff = inst.aff
        xs = np.array([a for a, b in aff]); ys = np.array([b for a, b in aff])
        px = np.array([[F.pw(int(x), a) for a in range(q)] for x in xs])  # |S| x q
        py = np.array([[F.pw(int(y), b) for b in range(q)] for y in ys])
        mons = sorted(((a, b) for a in range(q) for b in range(q)), key=lambda t: (t[0] + t[1], t))
        vecs = [F.mul[px[:, a], py[:, b]] for (a, b) in mons]
        keep = _echelon_greedy(F, vecs)
        self.basis = [(mons[i][0] + mons[i][1], vecs[i]) for i in keep]  # (degree, vector) nested by degree

    def U(self, d):
        return [v for (deg, v) in self.basis if deg <= d]

    def build(self, D):
        inst = self.inst
        F, q = inst.F, inst.F.q
        cols = []  # list of (kind, k, vec)
        for k in range(0, min(D, q - 1) + 1):
            for v in self.U(D - k):
                cols.append(("f", k, v))
        for v in self.U(D):
            cols.append(("v", 0, v))
        nc = len(cols) + len(inst.ide)
        M = np.zeros(((q + 1) * q, nc + 1), dtype=np.int64)
        M[:, nc] = 1
        # point-by-row incidence
        for (i, m, r) in inst.inc:
            for c, (kind, k, v) in enumerate(cols):
                if v[i] == 0:
                    continue
                if kind == "f" and m < q:
                    M[r, c] = F.add[M[r, c], F.mul[v[i], inst.mpow[m, k]]]
                elif kind == "v" and m == q:
                    M[r, c] = F.add[M[r, c], v[i]]
        for j, d in enumerate(inst.ide):
            M[d * q:(d + 1) * q, len(cols) + j] = 1
        return M

    def solvable(self, D):
        M = self.build(D)
        ok, rk, sol = gelim(self.inst.F, M)
        if ok:
            assert (matvec(self.inst.F, M, sol) == M[:, -1]).all()
        return ok

    def dmin(self, lo=0):
        q = self.inst.F.q
        hi = 3 * (q - 1)
        assert self.solvable(hi)
        while lo < hi:
            mid = (lo + hi) // 2
            if self.solvable(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
