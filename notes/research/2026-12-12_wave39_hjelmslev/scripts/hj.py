"""First-order lift obstruction of a point set S in PG(2,q), q = p^r, to the
projective Hjelmslev plane PH(2, W_2(F_q))  (W_2(F_p) = Z/p^2, W_2(F_{3^r}) = GR(9,r)).

Notation (memo section 2).  Base lifts: Teichmueller  w(s) = (w(s0), w(s1), w(s2))
of the normalised representative of each point s and each line l.  A lift of the
incidence structure (S, rich lines) is X_s = w(s) + p xi_s, L_l = w(l) + p alpha_l with
L_l . X_s = 0 mod p^2 for every s in S on every line l with |S n l| >= 3.
Writing c(s,l) = (w(l).w(s))/p mod p  (the Witt carry), the condition is
        c(s,l) + alpha_l . s + l . xi_s = 0   in F_q.
Eliminating alpha_l (s_j = a_j s_1 + b_j s_2 on l) leaves, for j >= 3,
        l.xi_j - a_j l.xi_1 - b_j l.xi_2 = -c_j + a_j c_1 + b_j c_2 .     (E)
ob(S) = class of the right-hand side in coker(J), J the F_q-linear map on the xi's;
ob(S) = 0  iff (E) is solvable.  Over the dual numbers F_q[eps] the carry is 0, so the
constant lift always works; ob is a pure Witt (char p^2) quantity.

The solver decides solvability exactly over F_p (an F_q-system is expanded to F_p):
it solves a random subsystem, checks the particular solution on every row and adds
violated rows; it stops with a certificate either way (an inconsistent subsystem,
or a solution of the full system).
"""
import numpy as np, random, itertools


# ---------------------------------------------------------------- fields
def irreducible(p, r):
    """monic irreducible f of degree r over F_p, coefficient list low->high (f[r]=1)."""
    for tail in itertools.product(range(p), repeat=r):
        f = list(tail) + [1]
        if f[0] == 0:
            continue
        # no roots / no factors: brute force by checking x^(p^r) = x and no smaller
        if r == 1:
            return f
        ok = True
        # test irreducibility by trial division with all monic polys of degree <= r//2
        for d in range(1, r // 2 + 1):
            for g in itertools.product(range(p), repeat=d):
                g = list(g) + [1]
                if polymod(f, g, p) == [0] * d:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return f
    raise ValueError


def polymod(a, g, m):
    a = list(a)
    dg = len(g) - 1
    inv = pow(g[-1], -1, m) if m > 1 else 1
    while len(a) - 1 >= dg:
        c = a[-1] * inv % m
        sh = len(a) - 1 - dg
        for i in range(len(g)):
            a[sh + i] = (a[sh + i] - c * g[i]) % m
        a.pop()
    a = a + [0] * (dg - len(a))
    return a[:dg]


class GF:
    """F_q, q = p^r; elements are ints 0..q-1 = base-p digit vectors (poly basis mod f)."""

    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        self.f = irreducible(p, r) if r > 1 else [0, 1]
        if r == 1:
            self.tab = False
            return
        self.tab = True
        dig = np.array([[(a // p ** i) % p for i in range(r)] for a in range(q)])
        self.dig = dig
        pw = p ** np.arange(r)
        self.ADD = ((dig[:, None, :] + dig[None, :, :]) % p) @ pw
        self.NEG = ((-dig) % p) @ pw
        # multiplication table
        mul = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(a, q):
                pa, pb = dig[a].tolist(), dig[b].tolist()
                prod = [0] * (2 * r - 1)
                for i in range(r):
                    for j in range(r):
                        prod[i + j] += pa[i] * pb[j]
                red = polymod([x % p for x in prod], self.f, p)
                v = sum(red[i] * p ** i for i in range(r))
                mul[a, b] = mul[b, a] = v
        self.MUL = mul
        self.INV = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.INV[a] = int(np.where(mul[a] == 1)[0][0])

    # vectorised ops on int arrays
    def add(self, a, b):
        return self.ADD[a, b] if self.tab else (a + b) % self.p

    def sub(self, a, b):
        return self.ADD[a, self.NEG[b]] if self.tab else (a - b) % self.p

    def mul(self, a, b):
        return self.MUL[a, b] if self.tab else (np.asarray(a, dtype=np.int64) * b) % self.p

    def inv(self, a):
        if self.tab:
            return self.INV[a]
        return np.vectorize(lambda x: pow(int(x), -1, self.p))(a) if np.ndim(a) else pow(int(a), -1, self.p)

    def neg(self, a):
        return self.NEG[a] if self.tab else (-np.asarray(a)) % self.p

    def frob_fixed(self, e):
        """elements of the subfield F_{p^e}"""
        out = []
        for a in range(self.q):
            x = a
            for _ in range(e):
                x = self.powe(x, self.p)
            if x == a:
                out.append(a)
        return out

    def powe(self, a, n):
        res, b = 1, a
        while n:
            if n & 1:
                res = int(self.mul(res, b))
            b = int(self.mul(b, b))
            n >>= 1
        return res

    def multmat(self, k):
        """r x r matrix over F_p of x -> k x in the poly basis"""
        if not self.tab:
            return np.array([[k % self.p]])
        cols = [self.dig[int(self.MUL[k, self.p ** e])] for e in range(self.r)]
        return np.array(cols).T

    # ------------------------------------------------ Teichmueller in W_2(F_q)
    def teich_table(self):
        """omega(a) as an r-vector over Z/p^2 (prime case: integer mod p^2)."""
        p, r, q = self.p, self.r, self.q
        m = p * p
        if r == 1:
            return np.array([pow(a, p, m) for a in range(p)], dtype=np.int64)
        f = self.f  # monic lift with coefficients in 0..p-1 : defines GR(p^2, r)
        def gmul(a, b):
            prod = [0] * (2 * r - 1)
            for i in range(r):
                for j in range(r):
                    prod[i + j] += a[i] * b[j]
            return polymod([x % m for x in prod], f, m)
        T = np.zeros((q, r), dtype=np.int64)
        for a in range(q):
            base = [int(x) for x in self.dig[a]]
            res, b, n = [1] + [0] * (r - 1), base, q
            while n:
                if n & 1:
                    res = gmul(res, b)
                b = gmul(b, b)
                n >>= 1
            T[a] = res
        return T

    def carry3(self, prods):
        """prods: (N,3) array of F_q elements u_i with u_0+u_1+u_2 = 0.
        returns (sum omega(u_i))/p mod p as F_q elements."""
        if not hasattr(self, "_T"):
            self._T = self.teich_table()
        p, m = self.p, self.p * self.p
        T = self._T
        if self.r == 1:
            if getattr(self, "naive", False):  # base lift = integer representatives in [0,p)
                s = (prods[:, 0] + prods[:, 1] + prods[:, 2]) % m
                assert np.all(s % p == 0)
                return s // p
            s = (T[prods[:, 0]] + T[prods[:, 1]] + T[prods[:, 2]]) % m
            assert np.all(s % p == 0)
            return s // p
        s = (T[prods[:, 0]] + T[prods[:, 1]] + T[prods[:, 2]]) % m
        assert np.all(s % p == 0)
        s = s // p
        return s @ (p ** np.arange(self.r))


# ---------------------------------------------------------------- geometry
def normalise(F, v):
    """v: (N,3) int array, nonzero rows -> scaled so that the last nonzero coord is 1"""
    v = np.array(v, dtype=np.int64)
    out = v.copy()
    piv = np.full(len(v), -1)
    for j in (2, 1, 0):
        m = (piv < 0) & (v[:, j] != 0)
        piv[m] = j
    assert np.all(piv >= 0)
    inv = F.inv(v[np.arange(len(v)), piv])
    for j in range(3):
        out[:, j] = F.mul(v[:, j], inv)
    return out, piv


def cross(F, a, b):
    c0 = F.sub(F.mul(a[:, 1], b[:, 2]), F.mul(a[:, 2], b[:, 1]))
    c1 = F.sub(F.mul(a[:, 2], b[:, 0]), F.mul(a[:, 0], b[:, 2]))
    c2 = F.sub(F.mul(a[:, 0], b[:, 1]), F.mul(a[:, 1], b[:, 0]))
    return np.stack([c0, c1, c2], axis=1)


def rich_lines(F, P, kmin=3):
    """P: normalised (n,3). returns dict line_key -> (line vector, sorted point indices)"""
    n = len(P)
    I, J = np.triu_indices(n, 1)
    L = cross(F, P[I], P[J])
    Ln, _ = normalise(F, L)
    q = F.q
    key = (Ln[:, 0] * q + Ln[:, 1]) * q + Ln[:, 2]
    order = np.argsort(key, kind="stable")
    key, I, J = key[order], I[order], J[order]
    Ln = Ln[order]
    out = {}
    bounds = np.flatnonzero(np.diff(key)) + 1
    starts = np.concatenate([[0], bounds])
    ends = np.concatenate([bounds, [len(key)]])
    for st, en in zip(starts, ends):
        npairs = en - st
        if npairs < 3:  # k(k-1)/2 >= 3  <=> k >= 3
            continue
        pts = sorted(set(I[st:en].tolist()) | set(J[st:en].tolist()))
        if len(pts) >= kmin:
            out[int(key[st])] = (Ln[st], pts)
    return out


def line_loads(F, P):
    """histogram of |S n l| over all lines of PG(2,q) (q small enough)."""
    q = F.q
    lines = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, m, 0) for m in range(q)] + [(0, 1, 0)]
    Lm = np.array(lines, dtype=np.int64)
    # dot products
    d = F.add(F.add(F.mul(Lm[:, None, 0], P[None, :, 0]), F.mul(Lm[:, None, 1], P[None, :, 1])),
              F.mul(Lm[:, None, 2], P[None, :, 2]))
    loads = (d == 0).sum(axis=1)
    return np.bincount(loads)


# ---------------------------------------------------------------- the system (E)
def build_system(F, P, piv, lines):
    """returns sparse rows over F_q: list of (cols, coefs, rhs); unknown slots 2 per point."""
    slot = {}
    for i in range(len(P)):
        js = [j for j in range(3) if j != piv[i]]
        for t, j in enumerate(js):
            slot[(i, j)] = 2 * i + t
    rows = []
    for key, (l, pts) in lines.items():
        s1, s2 = pts[0], pts[1]
        A1, A2 = P[s1], P[s2]
        # carries for all points of the line
        if getattr(F, "naive", False):  # raw integer products of the representatives in [0,p)
            pr = np.stack([int(l[t]) * P[pts, t] for t in range(3)], axis=1)
        else:
            pr = np.stack([F.mul(np.full(len(pts), l[t]), P[pts, t]) for t in range(3)], axis=1)
        c = F.carry3(pr)
        cdict = dict(zip(pts, c.tolist()))
        # 2x2 nonzero minor of (A1, A2)
        for (u, v) in ((0, 1), (0, 2), (1, 2)):
            det = int(F.sub(F.mul(A1[u], A2[v]), F.mul(A1[v], A2[u])))
            if det:
                break
        dinv = int(F.inv(det))
        for sj in pts[2:]:
            B = P[sj]
            # B = a A1 + b A2 on coords u,v (Cramer)
            a = int(F.mul(F.sub(F.mul(B[u], A2[v]), F.mul(B[v], A2[u])), dinv))
            b = int(F.mul(F.sub(F.mul(A1[u], B[v]), F.mul(A1[v], B[u])), dinv))
            chk = F.add(F.mul(a, A1), F.mul(b, A2))
            assert np.all(chk == B)
            cols, coefs = [], []
            for (pt, mult) in ((sj, 1), (s1, int(F.neg(a))), (s2, int(F.neg(b)))):
                for j in range(3):
                    if j == piv[pt] or l[j] == 0 or mult == 0:
                        continue
                    cols.append(slot[(pt, j)])
                    coefs.append(int(F.mul(mult, int(l[j]))))
            rhs = int(F.add(F.add(F.neg(cdict[sj]), F.mul(a, cdict[s1])), F.mul(b, cdict[s2])))
            rows.append((cols, coefs, rhs))
    return rows, 2 * len(P)


def expand(F, rows, ncols):
    """F_q rows -> dense F_p matrix rows (r per F_q row), ncols*r columns."""
    r, p = F.r, F.p
    N = len(rows)
    A = np.zeros((N * r, ncols * r), dtype=np.int64)
    b = np.zeros(N * r, dtype=np.int64)
    for k, (cols, coefs, rhs) in enumerate(rows):
        for c, co in zip(cols, coefs):
            A[k * r:(k + 1) * r, c * r:(c + 1) * r] = (A[k * r:(k + 1) * r, c * r:(c + 1) * r] + F.multmat(co)) % p
        b[k * r:(k + 1) * r] = F.dig[rhs] if F.tab else rhs % p
    return A, b


# ---------------------------------------------------------------- linear algebra mod p
def rref_solve(A, b, p):
    """Gaussian elimination of [A|b] mod p. returns (consistent, x0, rank)."""
    M = np.concatenate([A % p, (b % p)[:, None]], axis=1).astype(np.int64)
    nr, nc = M.shape
    ncol = nc - 1
    row = 0
    pivcols = []
    for col in range(ncol):
        if row >= nr:
            break
        nz = np.flatnonzero(M[row:, col])
        if len(nz) == 0:
            continue
        k = row + nz[0]
        if k != row:
            M[[row, k]] = M[[k, row]]
        inv = pow(int(M[row, col]), -1, p)
        M[row] = (M[row] * inv) % p
        f = M[:, col].copy()
        f[row] = 0
        nzr = np.flatnonzero(f)
        if len(nzr):
            M[nzr] = (M[nzr] - np.outer(f[nzr], M[row])) % p
        pivcols.append(col)
        row += 1
    rank = row
    consistent = not np.any(M[rank:, ncol] % p)
    x = np.zeros(ncol, dtype=np.int64)
    if consistent:
        for i, col in enumerate(pivcols):
            x[col] = M[i, ncol]
    return consistent, x, rank


def decide(A, b, p, seed=0, verbose=False):
    """exact decision of solvability of A x = b over F_p, by growing subsystems.
    returns dict(ob_zero: bool, rows_used, rank)"""
    rng = np.random.default_rng(seed)
    N, n = A.shape
    sub = list(rng.permutation(N)[:min(N, n + 40)])
    insub = np.zeros(N, dtype=bool)
    insub[sub] = True
    for it in range(60):
        cons, x, rank = rref_solve(A[sub], b[sub], p)
        if not cons:
            return dict(ob_zero=False, rows_used=len(sub), rank=rank, iters=it + 1)
        res = (A @ x - b) % p
        bad = np.flatnonzero(res)
        if len(bad) == 0:
            return dict(ob_zero=True, rows_used=len(sub), rank=rank, iters=it + 1)
        add = rng.permutation(bad)[: max(20, n // 4)]
        add = [k for k in add if not insub[k]]
        insub[add] = True
        sub += add
    raise RuntimeError("no decision")


def obstruction(F, pts, seed=0, want_rank=False):
    """pts: list of projective points (3-tuples over F_q). returns dict of statistics."""
    P, piv = normalise(F, np.array(pts))
    lines = rich_lines(F, P)
    rows, nc = build_system(F, P, piv, lines)
    stats = dict(n=len(P), rich=len(lines), eqs=len(rows),
                 hist=np.bincount([len(v[1]) for v in lines.values()]).tolist() if lines else [])
    if not rows:
        stats.update(ob_zero=True, rows_used=0, rank=0)
        return stats
    A, b = expand(F, rows, nc)
    d = decide(A, b, F.p, seed=seed)
    stats.update(d)
    stats["unknowns_Fq"] = nc
    if want_rank and A.shape[0] * A.shape[1] < 4e7:
        _, _, rk = rref_solve(A, np.zeros(A.shape[0], dtype=np.int64), F.p)
        stats["rankJ_Fp"] = rk
        stats["dimH1_Fq"] = (A.shape[0] - rk) // F.r
    return stats


def read_points(path, p):
    pts = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        a = [int(t) % p for t in line.replace(",", " ").split()[:3]]
        pts.append(tuple(a))
    return pts
