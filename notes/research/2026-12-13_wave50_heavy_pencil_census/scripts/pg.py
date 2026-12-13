"""PG(2,q) arithmetic and two independent heavy-pencil checkers.

Checker A (line side): loads of all lines (prime q: float matmul mod p; prime power: table dot products),
then h_t(V) by enumerating the q+1 points of every line of load >= 3.  Points normalised FIRST nonzero = 1.
Checker B (point side): for every V, the lines V x s (s in S \\ {V}) via cross products in table
arithmetic, normalised LAST nonzero = 1, multiplicities by sorting; load = multiplicity + [V in S].
Both return H[t][V] = h_t(V) for t = 3..tmax, indexed by checker-A point order (B maps its own order back
through coordinates).
"""
import numpy as np


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


class Field:
    def __init__(self, q):
        self.q = q
        p = next(d for d in range(2, q + 1) if q % d == 0)
        r = 0; t = q
        while t > 1:
            t //= p; r += 1
        assert p ** r == q
        self.p, self.r = p, r
        if r == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % q
            self.mul = (a[:, None] * a[None, :]) % q
        else:
            self._build_ext(p, r)
        self.neg = np.array([int(np.where(self.add[x] == 0)[0][0]) for x in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for x in range(1, q):
            self.inv[x] = int(np.where(self.mul[x] == 1)[0][0])
        self.sub = self.add[:, self.neg]  # sub[a,b] = a + (-b)

    def _build_ext(self, p, r):
        q = p ** r
        def digits(x):
            return [(x // p ** i) % p for i in range(r)]
        def undig(d):
            return sum(int(c) * p ** i for i, c in enumerate(d))
        add = np.zeros((q, q), dtype=np.int64)
        D = [digits(x) for x in range(q)]
        for x in range(q):
            for y in range(q):
                add[x, y] = undig([(a + b) % p for a, b in zip(D[x], D[y])])
        # find a primitive polynomial x^r - c(x): multiply-by-x map, check order q-1
        import itertools
        for coeffs in itertools.product(range(p), repeat=r):
            if coeffs[0] == 0:
                continue
            # x^r = sum coeffs[i] x^i
            def times_x(d):
                top = d[-1]
                nd = [0] + d[:-1]
                return [(nd[i] + top * coeffs[i]) % p for i in range(r)]
            powers = []
            d = [1] + [0] * (r - 1)
            seen = set()
            ok = True
            for k in range(q - 1):
                v = undig(d)
                if v in seen:
                    ok = False; break
                seen.add(v); powers.append(v)
                d = times_x(d)
            if ok and undig(d) == 1 and len(seen) == q - 1:
                break
        log = {v: k for k, v in enumerate(powers)}
        mul = np.zeros((q, q), dtype=np.int64)
        for x in range(1, q):
            for y in range(1, q):
                mul[x, y] = powers[(log[x] + log[y]) % (q - 1)]
        self.add, self.mul = add, mul
        self.powers = powers

    def pw(self, x, e):
        r = 1
        for _ in range(e):
            r = int(self.mul[r, x])
        return r


class Plane:
    """Points normalised with first nonzero coordinate 1; index (1,y,z)->y*q+z, (0,1,z)->q^2+z, (0,0,1)->q^2+q."""
    def __init__(self, F):
        self.F = F; q = F.q; self.q = q
        self.N = q * q + q + 1
        pts = [(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
        self.pts = np.array(pts, dtype=np.int64)

    def canon(self, P):
        """P: (m,3) array, nonzero rows -> index (first nonzero = 1)."""
        F = self.F; q = self.q
        P = np.asarray(P, dtype=np.int64)
        lead = np.where(P[:, 0] != 0, P[:, 0], np.where(P[:, 1] != 0, P[:, 1], P[:, 2]))
        iv = F.inv[lead]
        Q = F.mul[P, iv[:, None]]
        idx = np.where(Q[:, 0] == 1, Q[:, 1] * q + Q[:, 2], np.where(Q[:, 1] == 1, q * q + Q[:, 2], q * q + q))
        return idx

    def index_of(self, coords):
        return self.canon(np.array(coords, dtype=np.int64).reshape(-1, 3))


def dot_tables(F, A, B):
    """A (m,3), B (k,3) -> (m,k) dot products in table arithmetic."""
    m = F.mul
    t = F.add[m[A[:, None, 0], B[None, :, 0]], m[A[:, None, 1], B[None, :, 1]]]
    return F.add[t, m[A[:, None, 2], B[None, :, 2]]]


def loads_A(PL, Sidx):
    F = PL.F; q = PL.q
    S = PL.pts[Sidx]
    L = PL.pts  # lines use the same coordinate list (dual)
    out = np.zeros(PL.N, dtype=np.int64)
    ch = max(1, 4_000_000 // max(1, len(S)))
    for a in range(0, PL.N, ch):
        blk = L[a:a + ch]
        if F.r == 1:
            D = np.rint(blk.astype(np.float64) @ S.T.astype(np.float64)).astype(np.int64) % q
        else:
            D = dot_tables(F, blk, S)
        out[a:a + ch] = (D == 0).sum(1)
    return out


def line_points(PL, Lrows):
    """For lines (m,3) return (m, q+1) point indices (checker-A normalisation)."""
    F = PL.F; q = PL.q
    L = np.asarray(Lrows, dtype=np.int64)
    m = len(L)
    # two independent points on L: cross with two of e1,e2,e3 that give independent results
    e = np.eye(3, dtype=np.int64)
    def cross(a, b):
        mu = F.mul; s = F.sub
        return np.stack([s[mu[a[:, 1], b[:, 1 * 0 + 2]], mu[a[:, 2], b[:, 1]]],
                         s[mu[a[:, 2], b[:, 0]], mu[a[:, 0], b[:, 2]]],
                         s[mu[a[:, 0], b[:, 1]], mu[a[:, 1], b[:, 0]]]], axis=1)
    C = [cross(L, np.repeat(e[i:i + 1], m, 0)) for i in range(3)]
    nz = [np.any(c != 0, axis=1) for c in C]
    # choose P1 = first nonzero cross; P2 = another cross independent of P1
    P1 = np.where(nz[0][:, None], C[0], np.where(nz[1][:, None], C[1], C[2]))
    i1 = np.where(nz[0], 0, np.where(nz[1], 1, 2))
    P2 = np.zeros_like(P1)
    found = np.zeros(m, bool)
    for j in range(3):
        cand = C[j]
        indep = np.any(cross(P1, cand) != 0, axis=1) & (i1 != j)
        take = indep & ~found
        P2[take] = cand[take]; found |= take
    assert found.all()
    t = np.arange(q)
    # points P1 + t*P2 (t in F) and P2
    tm = F.mul[t[None, :, None], P2[:, None, :]]  # (m,q,3)
    X = F.add[P1[:, None, :], tm]
    allp = np.concatenate([X, P2[:, None, :]], axis=1).reshape(-1, 3)
    return PL.canon(allp).reshape(m, q + 1)


def checker_A(PL, Sidx, tmax=9):
    ld = loads_A(PL, Sidx)
    H = {t: np.zeros(PL.N, dtype=np.int64) for t in range(3, tmax + 1)}
    heavy = np.where(ld >= 3)[0]
    ch = max(1, 2_000_000 // (PL.q + 1))
    for a in range(0, len(heavy), ch):
        Ls = heavy[a:a + ch]
        P = line_points(PL, PL.pts[Ls])
        for t in range(3, tmax + 1):
            sel = ld[Ls] >= t
            if sel.any():
                H[t] += np.bincount(P[sel].ravel(), minlength=PL.N)
    return ld, H


def checker_B(PL, Sidx, tmax=9):
    """Projection from every V; independent normalisation (last nonzero = 1)."""
    F = PL.F; q = PL.q
    S = PL.pts[np.asarray(Sidx)]
    inS = np.zeros(PL.N, bool); inS[np.asarray(Sidx)] = True
    mu = F.mul; sb = F.sub
    k = len(S)
    H = {t: np.zeros(PL.N, dtype=np.int64) for t in range(3, tmax + 1)}
    cover = 0.0; maxload = 0
    ch = max(1, 300_000 // k)
    for a in range(0, PL.N, ch):
        V = PL.pts[a:a + ch]; b = len(V)
        A_ = V[:, None, :]; B_ = S[None, :, :]
        c0 = sb[mu[A_[..., 1], B_[..., 2]], mu[A_[..., 2], B_[..., 1]]]
        c1 = sb[mu[A_[..., 2], B_[..., 0]], mu[A_[..., 0], B_[..., 2]]]
        c2 = sb[mu[A_[..., 0], B_[..., 1]], mu[A_[..., 1], B_[..., 0]]]
        zero = (c0 == 0) & (c1 == 0) & (c2 == 0)  # s == V
        last = np.where(c2 != 0, c2, np.where(c1 != 0, c1, np.where(c0 != 0, c0, 1)))
        iv = F.inv[last]
        n0, n1, n2 = mu[c0, iv], mu[c1, iv], mu[c2, iv]
        key = np.where(c2 != 0, n0 * q + n1, np.where(c1 != 0, q * q + n0, q * q + q))
        key = np.where(zero, -1, key)
        rows = np.repeat(np.arange(b), k).reshape(b, k)
        kk = (rows * (q * q + q + 1) + key).ravel()
        kk = kk[key.ravel() >= 0]
        kk.sort()
        if len(kk) == 0:
            continue
        brk = np.flatnonzero(np.diff(kk)) + 1
        starts = np.concatenate([[0], brk]); lens = np.diff(np.concatenate([starts, [len(kk)]]))
        vrow = kk[starts] // (q * q + q + 1)
        add1 = inS[a + vrow].astype(np.int64)
        load = lens + add1
        for t in range(3, tmax + 1):
            sel = load >= t
            H[t][a:a + b] += np.bincount(vrow[sel], minlength=b)
        if len(load):
            maxload = max(maxload, int(load.max()))
        # covering count: sum over V in S of sum over lines through V of 1/load
        vin = add1 == 1
        cnt_lines = np.bincount(vrow[vin], minlength=b)
        cover += float((1.0 / load[vin]).sum()) + float(((q + 1) - cnt_lines)[inS[a:a + b]].sum())
        # lines through V with no other S point have load [V in S] <= 1 < 3: nothing to add
    blocking = abs(cover - PL.N) < 1e-6 * PL.N
    return H, blocking, maxload
