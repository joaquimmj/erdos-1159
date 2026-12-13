"""Independent cross-check of the direction-weight test.

Field: GF(p^r) built here from scratch by polynomial arithmetic (elements = ints whose base-p digits are the
coefficients, low degree first). Linear algebra: every F_q-linear system is rewritten as an F_p-linear system
(each F_q unknown -> r unknowns over F_p, each F_q equation -> r equations) and solved by row echelon
reduction mod p with back substitution. Solutions are checked by evaluating the weights line by line in F_q.

Plane: affine point (x, y); slope m in F_q is the direction (1:m:0); index q is the vertical direction (0:1:0).
Lines with finite slope m: y = m x + b; vertical lines: x = c. The line at infinity carries no condition."""
import itertools, random
import numpy as np


# ---------------------------------------------------------------- field
def polymulmod(a, b, mod, p):
    r = len(mod) - 1
    out = [0] * (2 * r)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] = (out[i + j] + u * v) % p
    for d in range(2 * r - 1, r - 1, -1):
        c = out[d]
        if c:
            for k in range(r + 1):
                out[d - r + k] = (out[d - r + k] - c * mod[k]) % p
    return out[:r]


class Fq:
    def __init__(self, p, r=1, mod=None):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        self.mod = mod
        digs = [[(a // p ** k) % p for k in range(r)] for a in range(q)]
        enc = lambda d: sum(c * p ** k for k, c in enumerate(d))
        self.digs = np.array(digs, dtype=np.int64)
        self.A = np.zeros((q, q), dtype=np.int64)
        self.M = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                self.A[a, b] = enc([(x + y) % p for x, y in zip(digs[a], digs[b])])
                if r == 1:
                    self.M[a, b] = (a * b) % p
                else:
                    self.M[a, b] = enc(polymulmod(digs[a], digs[b], mod, p))
        # field axioms spot check: every nonzero element invertible
        for a in range(1, q):
            assert 1 in self.M[a, 1:].tolist(), "modulus not irreducible"
        self.N = np.array([int(np.where(self.A[a] == 0)[0][0]) for a in range(q)])
        self.I = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.I[a] = int(np.where(self.M[a] == 1)[0][0])
        # matrix over F_p of multiplication by c, in the digit basis
        self.mulmat = np.zeros((q, r, r), dtype=np.int64)
        for c in range(q):
            for j in range(r):
                self.mulmat[c, :, j] = self.digs[self.M[c, p ** j]]

    def power(self, a, e):
        out = 1
        for _ in range(e):
            out = int(self.M[out, a])
        return out

    def sub(self, a, b):
        return int(self.A[a, self.N[b]])


def irreducible_moduli(p, r):
    for co in itertools.product(range(p), repeat=r):
        mod = list(co) + [1]
        if mod[0] == 0:
            continue
        try:
            Fq(p, r, mod)
        except AssertionError:
            continue
        yield mod


# ---------------------------------------------------------------- geometry
def proj_to_set(F, pts):
    aff, ide = set(), set()
    for (x, y, z) in pts:
        x, y, z = x % F.q, y % F.q, z % F.q
        if z:
            iz = F.I[z]
            aff.add((int(F.M[x, iz]), int(F.M[y, iz])))
        elif x:
            ide.add(int(F.M[y, F.I[x]]))
        else:
            ide.add(F.q)
    return sorted(aff), sorted(ide)


def index_to_set(F, idx):
    q = F.q
    return sorted((i // q, i % q) for i in idx if i < q * q), sorted(i - q * q for i in idx if i >= q * q)


def set_to_proj(F, S):
    aff, ide = S
    return [(x, y, 1) for x, y in aff] + [((1, m, 0) if m < F.q else (0, 1, 0)) for m in ide]


def all_points(F):
    q = F.q
    return [(x, y, 1) for x in range(q) for y in range(q)] + [(1, m, 0) for m in range(q)] + [(0, 1, 0)]


def line_of(F, P, m):
    """row index of the affine line through affine P=(x,y) with direction m (0..q)."""
    q = F.q
    x, y = P
    if m == q:
        return q * q + x
    return m * q + F.sub(y, int(F.M[m, x]))


def loads(F, S):
    q = F.q
    aff, ide = S
    L = np.zeros(q * q + q, dtype=np.int64)
    for P in aff:
        for m in range(q + 1):
            L[line_of(F, P, m)] += 1
    for d in ide:
        L[d * q:(d + 1) * q] += 1
    return L, len(ide)


def capof(F, S):
    L, li = loads(F, S)
    return int(min(L.min(), li)), int(max(L.max(), li))


def transform(F, S, G):
    out = []
    for v in set_to_proj(F, S):
        w = [0, 0, 0]
        for i in range(3):
            acc = 0
            for j in range(3):
                acc = int(F.A[acc, F.M[G[i][j], v[j]]])
            w[i] = acc
        out.append(tuple(w))
    return proj_to_set(F, out)


def random_frame(F, rng):
    while True:
        G = [[rng.randrange(F.q) for _ in range(3)] for _ in range(3)]
        # invertible iff image of the 3 unit vectors spans: test via determinant over F_q
        a, b, c = G
        t1 = F.M[a[0], F.sub(int(F.M[b[1], c[2]]), int(F.M[b[2], c[1]]))]
        t2 = F.M[a[1], F.sub(int(F.M[b[0], c[2]]), int(F.M[b[2], c[0]]))]
        t3 = F.M[a[2], F.sub(int(F.M[b[0], c[1]]), int(F.M[b[1], c[0]]))]
        det = int(F.A[F.sub(int(t1), int(t2)), t3])
        if det:
            return G


# ---------------------------------------------------------------- linear algebra mod p
def solve_modp(A, b, p):
    """A x = b over F_p. Returns (solvable, rank(A), x or None)."""
    nr, nc = A.shape
    M = np.concatenate([A % p, (b % p)[:, None]], axis=1).astype(np.int64)
    inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
    piv = []
    r = 0
    for c in range(nc):
        if r == nr:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            M[[r, k]] = M[[k, r]]
        M[r, c:] = (M[r, c:] * inv[M[r, c]]) % p
        below = r + 1 + np.nonzero(M[r + 1:, c])[0]
        if len(below):
            M[np.ix_(below, np.arange(c, nc + 1))] = (M[np.ix_(below, np.arange(c, nc + 1))]
                                                     - np.outer(M[below, c], M[r, c:])) % p
        piv.append(c)
        r += 1
    rank = r
    if np.any(M[rank:, nc] % p):
        return False, rank, None
    x = np.zeros(nc, dtype=np.int64)
    for i in range(rank - 1, -1, -1):
        c = piv[i]
        x[c] = (M[i, nc] - int(np.dot(M[i, c + 1:nc], x[c + 1:]))) % p
    return True, rank, x


# ---------------------------------------------------------------- the weight systems
def build(F, S, D, model="hom", small_only=False, base_only=False):
    """Returns F_p matrix, rhs, and a decoder.  Unknowns over F_q: per affine point coefficients a_0..a_D
    (hom: vertical weight = a_D; sep: plus a free vertical value), per ideal point of S one scalar."""
    q, p, r = F.q, F.p, F.r
    aff, ide = S
    nper = D + 1 + (1 if model == "sep" else 0)
    nunk = len(aff) * nper + len(ide)
    L, _ = loads(F, S)
    rows = [i for i in range(q * q + q) if not small_only or L[i] <= 2]
    rowpos = {i: k for k, i in enumerate(rows)}
    # entries in F_q: list of (row, unknown, coefficient)
    ent = []
    mp = [[F.power(m, k) for k in range(D + 1)] for m in range(q)]
    for i, P in enumerate(aff):
        base = i * nper
        for m in range(q):
            row = line_of(F, P, m)
            if row in rowpos:
                for k in range(D + 1):
                    if mp[m][k]:
                        ent.append((rowpos[row], base + k, mp[m][k]))
        row = line_of(F, P, q)
        if row in rowpos:
            ent.append((rowpos[row], base + (D + 1 if model == "sep" else D), 1))
    for j, d in enumerate(ide):
        for b in range(q):
            row = d * q + b
            if row in rowpos:
                ent.append((rowpos[row], len(aff) * nper + j, 1))
    rr = r if not base_only else 1  # unknown digits kept
    A = np.zeros((len(rows) * r, nunk * rr), dtype=np.int64)
    for (row, u, c) in ent:
        A[row * r:(row + 1) * r, u * rr:(u + 1) * rr] += F.mulmat[c][:, :rr]
    A %= p
    rhs = np.zeros(len(rows) * r, dtype=np.int64)
    rhs[::r] = 1
    return A, rhs, (nper, nunk, rr, rows)


def decode(F, x, rr, nunk):
    vals = []
    for u in range(nunk):
        dg = list(x[u * rr:(u + 1) * rr]) + [0] * (F.r - rr)
        vals.append(int(sum(int(d) * F.p ** k for k, d in enumerate(dg))))
    return vals


def verify(F, S, D, model, vals, rows):
    """evaluate weights line by line in F_q (independent of the F_p expansion)."""
    q = F.q
    aff, ide = S
    nper = D + 1 + (1 if model == "sep" else 0)
    tot = {row: 0 for row in rows}
    for i, P in enumerate(aff):
        co = vals[i * nper:(i + 1) * nper]
        for m in range(q + 1):
            if m < q:
                w = 0
                for k in range(D + 1):
                    w = int(F.A[w, F.M[co[k], F.power(m, k)]])
            else:
                w = co[D + 1] if model == "sep" else co[D]
            row = line_of(F, P, m)
            if row in tot:
                tot[row] = int(F.A[tot[row], w])
    for j, d in enumerate(ide):
        s = vals[len(aff) * nper + j]
        for b in range(q):
            if d * q + b in tot:
                tot[d * q + b] = int(F.A[tot[d * q + b], s])
    return all(v == 1 for v in tot.values())


def solvable(F, S, D, model="hom", **kw):
    A, rhs, (nper, nunk, rr, rows) = build(F, S, D, model, **kw)
    ok, rk, x = solve_modp(A, rhs, F.p)
    if ok:
        vals = decode(F, x, rr, nunk)
        assert verify(F, S, D, model, vals, rows), "solution failed verification"
    return ok, rk


def dmin_sep(F, S, **kw):
    lo, hi = 0, F.q - 1
    if not solvable(F, S, hi, "sep", **kw)[0]:
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if solvable(F, S, mid, "sep", **kw)[0]:
            hi = mid
        else:
            lo = mid + 1
    return lo


def dmin_hom(F, S, start=0, **kw):
    for D in range(start, F.q + 1):
        if solvable(F, S, D, "hom", **kw)[0]:
            return D
    return None


def random_minimal_blocking(F, rng):
    pts = all_points(F)
    rng.shuffle(pts)
    cur = []
    for P in pts:
        cur.append(P)
        if len(cur) >= F.q and capof(F, proj_to_set(F, cur))[0] >= 1:
            break
    order = list(cur)
    rng.shuffle(order)
    for P in order:
        trial = [Q for Q in cur if Q != P]
        if capof(F, proj_to_set(F, trial))[0] >= 1:
            cur = trial
    return proj_to_set(F, cur)
