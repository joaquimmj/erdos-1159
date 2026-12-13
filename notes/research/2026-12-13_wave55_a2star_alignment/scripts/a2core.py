"""Core for W55-A2star-alignment: fields by tables (prime q, and q = 9, 25, 27, 49 via the wave-30 toolkit),
line-centred pencil data, defect polynomials, exact cofactor-free alignment search, the exact A2* bound,
and the null model (defect intercepts re-drawn).

Conventions follow W40 (2026-12-12_wave40_defect_ilp/scripts/common.py, s3_align.py):
line l, V in S cap l, frame (R0, V, O) with l = {z = 0}, R_m = (1, m, 0); A = S minus l, e = |A| - q;
n_m(c) = |A cap {y = m x + c}|; m is *clean* if R_m notin S and 1 <= n_m(c) <= C for all c;
k = C - 1, eps = (n - 1) mod k, E_m = prod (X - c)^eps, d_m = deg E_m;
M' (subset of the clean m with d_m = d0) is *aligned* (cofactor-free) iff for each i = 1..d0 the points
(m, coeff_{X^{d0-i}} E_m) lie on one polynomial of degree <= i in m.
Theorem A2* (W40 sec. 1): |M'| <= B := h (q + e - h) / (e - rho_bar),  h = (e + (k-1) d0)/k,
rho_m = sum_c (mu_m(c) - 1)_+, mu = ((n-1) + (k-1) eps)/k; admissible (A2 applies) iff d0 < p and h <= p - 2."""
import os, sys, itertools, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', '..'))
REPO = os.path.normpath(os.path.join(RES, '..', '..'))
sys.path.insert(0, os.path.join(RES, '2026-12-12_wave30_closure', 'scripts'))
import pg as _pg  # noqa: E402

LMAX = 14  # coefficient levels kept for primes q > 50 (exact as long as the aligned maxima stay <= LMAX + 1)


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


class Field:
    def __init__(self, q):
        self.q = q
        if is_prime(q):
            self.p = q
            r = np.arange(q)
            self.add = (r[:, None] + r[None, :]) % q
            self.mul = (r[:, None] * r[None, :]) % q
            self.inv = np.array([0] + [pow(int(a), q - 2, q) for a in range(1, q)])
            self.neg = (-r) % q
        else:
            F = _pg.GF(q)
            self.p = F.p
            self.add, self.mul, self.inv, self.neg = F.add, F.mul, F.inv, F.neg
        self.sub = self.add[:, self.neg]  # sub[a, b] = a - b
        self.one = 1

    def int_(self, n):
        """n * 1 in the field (prime subfield elements are 0..p-1 in both encodings)."""
        return int(n % self.p)

    def dot(self, u, P):
        """u . P for one vector u and an array P of shape (s, 3)."""
        a, m = self.add, self.mul
        return a[a[m[u[0], P[:, 0]], m[u[1], P[:, 1]]], m[u[2], P[:, 2]]]

    def cross(self, u, v):
        m, s = self.mul, self.sub
        return np.array([s[m[u[1], v[2]], m[u[2], v[1]]], s[m[u[2], v[0]], m[u[0], v[2]]],
                         s[m[u[0], v[1]], m[u[1], v[0]]]])

    def normalize(self, v):
        for i in (2, 1, 0):
            if v[i]:
                iv = self.inv[v[i]]
                return tuple(int(self.mul[iv, c]) for c in v)
        raise ValueError

    def all_points(self):
        q = self.q
        return np.array([(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)])

    def mat_inv3(self, M):
        A = [list(map(int, r)) + [int(i == j) for j in range(3)] for i, r in enumerate(M)]
        for c in range(3):
            piv = next(r for r in range(c, 3) if A[r][c])
            A[c], A[piv] = A[piv], A[c]
            iv = self.inv[A[c][c]]; A[c] = [int(self.mul[iv, x]) for x in A[c]]
            for r in range(3):
                if r != c and A[r][c]:
                    f = A[r][c]; A[r] = [int(self.sub[x, self.mul[f, y]]) for x, y in zip(A[r], A[c])]
        return np.array([r[3:] for r in A])

    def matapply(self, Mi, P):
        """rows of P (s, 3) -> Mi @ P^T, returned as (s, 3)."""
        out = np.zeros_like(P)
        for i in range(3):
            out[:, i] = self.dot(Mi[i], P)
        return out


def read_coords(path, F):
    S = set()
    for line in open(path):
        t = line.split()
        if not t or t[0].startswith('#'):
            continue
        try:
            v = [int(x) % F.q for x in t[:3]]
        except ValueError:
            continue
        if len(v) < 3 or not any(v):
            continue
        S.add(F.normalize(v))
    return np.array(sorted(S))


def all_loads(F, S, lines=None):
    """loads of all lines (or of the given line vectors) on S."""
    L = F.all_points() if lines is None else lines
    out = np.zeros(len(L), dtype=np.int32)
    for j in range(0, len(L), 512):
        B = L[j:j + 512]
        a, m = F.add, F.mul
        d = a[a[m[B[:, None, 0], S[None, :, 0]], m[B[:, None, 1], S[None, :, 1]]], m[B[:, None, 2], S[None, :, 2]]]
        out[j:j + 512] = (d == 0).sum(1)
    return out


def pencils(F, S, Lv, C):
    """pencil data for the line with dual vector Lv. Returns None if S misses the line."""
    q = F.q
    on = F.dot(Lv, S) == 0
    if not on.any():
        return None
    V = S[np.nonzero(on)[0][0]]
    R0 = None
    for i in range(3):
        ei = np.zeros(3, dtype=np.int64); ei[i] = 1
        c = F.cross(Lv, ei)
        if c.any() and F.cross(c, V).any():
            R0 = c; break
    O = None
    for i in range(3):
        ei = np.zeros(3, dtype=np.int64); ei[i] = 1
        if F.dot(Lv, ei[None, :])[0]:
            O = ei; break
    M = np.array([[R0[i], V[i], O[i]] for i in range(3)])
    Mi = F.mat_inv3(M)
    N = F.matapply(Mi, S)
    onl = N[:, 2] == 0
    Aff = N[~onl]
    iz = F.inv[Aff[:, 2]]
    a = F.mul[Aff[:, 0], iz]; b = F.mul[Aff[:, 1], iz]
    Sdirs = set()
    for x, y, _ in N[onl]:
        if x:
            Sdirs.add(int(F.mul[y, F.inv[x]]))
    ms = np.array([m for m in range(q) if m not in Sdirs], dtype=np.int64)
    cs = F.sub[b[None, :], F.mul[ms[:, None], a[None, :]]]        # (len(ms), |A|)
    cnt = np.zeros((len(ms), q), dtype=np.int64)
    np.add.at(cnt, (np.repeat(np.arange(len(ms)), cs.shape[1]), cs.ravel()), 1)
    clean = (cnt.min(1) >= 1) & (cnt.max(1) <= C)
    return dict(w=int(onl.sum()), e=int(len(Aff) - q), ms=ms, cnt=cnt, clean=clean)


def defect_coeffs(F, cnt_row, k, levels):
    """coefficients c_0..c_levels of E_m = prod (X - c)^eps (c_i = coeff of X^{d-i}), and d."""
    q = F.q
    eps = (cnt_row - 1) % k
    d = int(eps.sum())
    L = min(d, levels)
    if q <= 50:
        c = [1]
        for r in range(q):
            for _ in range(int(eps[r])):
                nc = c + [0]
                for i in range(1, len(nc)):
                    nc[i] = int(F.sub[nc[i], F.mul[r, c[i - 1]]])
                c = nc
        return c[:L + 1] + [0] * 0, d
    # prime q > 50: power sums + Newton (i <= L < p)
    p = q
    cvals = np.arange(q, dtype=np.int64)
    P = [0] * (L + 1)
    pw = np.ones(q, dtype=np.int64)
    for j in range(1, L + 1):
        pw = pw * cvals % p
        P[j] = int((eps * pw).sum() % p)
    e = [1] + [0] * L
    for i in range(1, L + 1):
        s = 0
        for j in range(1, i + 1):
            s += (-1) ** (j - 1) * e[i - j] * P[j]
        e[i] = s * pow(i, p - 2, p) % p
    # coefficient of X^{d-i} is (-1)^i e_i
    return [((-1) ** i * e[i]) % p for i in range(L + 1)], d


def lagrange_vals(F, xs, ys_targets):
    L = []
    for t, xt in enumerate(xs):
        den = 1
        for u, xu in enumerate(xs):
            if u != t:
                den = F.mul[den, F.sub[xt, xu]]
        iden = F.inv[den]
        row = []
        for y in ys_targets:
            num = 1
            for u, xu in enumerate(xs):
                if u != t:
                    num = F.mul[num, F.sub[y, xu]]
            row.append(int(F.mul[num, iden]))
        L.append(row)
    return np.array(L, dtype=np.int64)


def max_fit(F, items, i, dmax, floor=0):
    """items: list of (m, coefvec); largest subset whose level-j values fit degree <= j for j = i..dmax.
    (W40 s3_align.max_fit, unchanged logic.)"""
    n = len(items)
    if i > dmax or n <= i + 1:
        return n, items
    best, bestset = i + 1, items[:i + 1]
    if n <= max(best, floor):
        return best, bestset
    ms = [m for m, _ in items]
    for base in itertools.combinations(range(n), i + 1):
        xs = [ms[b] for b in base]
        Lm = lagrange_vals(F, xs, ms)
        val = np.zeros(n, dtype=np.int64)
        for t, b in enumerate(base):
            val = F.add[val, F.mul[Lm[t], items[b][1][i]]]
        mem = [items[j] for j in range(n) if val[j] == items[j][1][i]]
        if len(mem) > max(best, floor):
            sz, ss = max_fit(F, mem, i + 1, dmax, max(best, floor))
            if sz > best:
                best, bestset = sz, ss
        if best == n:
            break
    return best, bestset


def a2star(q, p, e, k, d0, rho_bar):
    h = (e + (k - 1) * d0) / k
    adm = (d0 < p) and (h <= p - 2)
    den = e - rho_bar
    B = h * (q + e - h) / den if den > 0 else float('inf')
    return h, B, adm


def rho(cnt_row, k):
    eps = (cnt_row - 1) % k
    mu = ((cnt_row - 1) + (k - 1) * eps) // k
    return int(np.clip(mu - 1, 0, None).sum())


def analyse_line(F, S, Lv, C, rng=None, exact=True, levels=LMAX, max_class=60):
    """per-line summary: number of clean directions, class sizes N_d, best exact aligned set (cofactor-free),
    the A2* bound for that set, and (if rng) the null-model maximum."""
    q, p, k = F.q, F.p, C - 1
    D = pencils(F, S, Lv, C)
    if D is None:
        return None
    e = D['e']
    cl = np.nonzero(D['clean'])[0]
    dvals = ((D['cnt'][cl] - 1) % k).sum(1) if len(cl) else np.array([], dtype=np.int64)
    classes = {}
    for idx, d in zip(cl, dvals):
        classes.setdefault(int(d), []).append(int(idx))
    out = dict(w=D['w'], e=e, nclean=int(len(cl)), ndir=int(len(D['ms'])),
               Nd_max=max((len(v) for v in classes.values()), default=0),
               Nd_max_adm=max((len(v) for d, v in classes.items()
                               if a2star(q, q, e, k, d, 0)[2]), default=0),
               best=None, best_adm=None, null=None, null_adm=None, pure=0)
    if not exact:
        return out
    best, best_adm, nbest, nbest_adm = None, None, 0, 0
    for d0, idxs in sorted(classes.items()):
        if len(idxs) > max_class:
            idxs = idxs[:max_class]
        lev = d0 if q <= 50 else min(d0, levels)
        items = []
        for ix in idxs:
            co, d = defect_coeffs(F, D['cnt'][ix], k, lev)
            items.append((int(D['ms'][ix]), co))
        if d0 == 0:
            sz, ss = len(items), items
        else:
            sz, ss = max_fit(F, items, 1, lev)
        if sz > LMAX + 1 and lev < d0:
            raise RuntimeError('truncation not safe')
        mset = set(m for m, _ in ss)
        rb = np.mean([rho(D['cnt'][ix], k) for ix in idxs if int(D['ms'][ix]) in mset]) if mset else 0.0
        h, B, adm = a2star(q, q, e, k, d0, rb)  # formal (q in place of p) for prime powers
        rec = dict(size=int(sz), d0=d0, h=h, B=round(float(B), 2), adm=bool(adm), ncls=len(idxs))
        if d0 == 0:
            out['pure'] = int(sz)
            continue
        if best is None or sz > best['size']:
            best = rec
        if adm and (best_adm is None or sz > best_adm['size']):
            best_adm = rec
        if rng is not None and d0 >= 1:
            # null model: keep each direction's eps-profile, redraw defect intercepts uniformly (distinct)
            nitems = []
            for ix in idxs:
                eps = (D['cnt'][ix] - 1) % k
                prof = [int(x) for x in eps if x]
                cs = rng.sample(range(q), len(prof))
                row = np.ones(q, dtype=np.int64)
                for c, ee in zip(cs, prof):
                    row[c] = 1 + ee
                co, _ = defect_coeffs(F, row, k, lev)
                nitems.append((int(D['ms'][ix]), co))
            nsz, _ = max_fit(F, nitems, 1, lev)
            nbest = max(nbest, nsz)
            if adm:
                nbest_adm = max(nbest_adm, nsz)
    out.update(best=best, best_adm=best_adm, null=nbest, null_adm=nbest_adm)
    return out
