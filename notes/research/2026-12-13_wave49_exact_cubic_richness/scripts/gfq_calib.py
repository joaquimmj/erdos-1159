"""Calibration at q = 9 and 27 (characteristic 3): the invariant-family scan (all curves of degree
d = 3, 4 with nontrivial stabiliser in a given group G, by brute force over each F_q-eigenspace)
on the known YES sets and on random controls.  Self-contained GF(3^r) arithmetic."""
import itertools, math, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


class GF:
    def __init__(self, p, r, modpoly):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        digs = np.array([[(a // p ** k) % p for k in range(r)] for a in range(q)])
        w = p ** np.arange(r)
        self.ADD = ((digs[:, None, :] + digs[None, :, :]) % p) @ w
        # multiplication via polynomial product mod modpoly (monic, coefficients low..high, length r+1)
        MUL = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                prod = [0] * (2 * r - 1)
                for i in range(r):
                    for j in range(r):
                        prod[i + j] += digs[a][i] * digs[b][j]
                for k in range(2 * r - 2, r - 1, -1):
                    c = prod[k] % p
                    if c:
                        for t in range(r + 1):
                            prod[k - r + t] -= c * modpoly[t]
                MUL[a, b] = sum((prod[k] % p) * p ** k for k in range(r))
        self.MUL = MUL
        self.NEG = np.array([int(np.nonzero(self.ADD[a] == 0)[0][0]) for a in range(q)])
        self.INV = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.INV[a] = int(np.nonzero(MUL[a] == 1)[0][0])
        # primitive element
        for g in range(2, q):
            x, k = g, 1
            while x != 1:
                x = MUL[x, g]; k += 1
            if k == q - 1:
                self.gen = g; break

    def pw(self, a, e):
        y = 1
        for _ in range(e): y = int(self.MUL[y, a])
        return y

    def dot(self, A, B):
        """A: (..., k), B: (k, ...) contraction over last/first axis with field ops (small sizes)."""
        k = A.shape[-1]
        out = self.MUL[A[..., 0][..., None], B[0][None, ...]] if B.ndim > 1 else self.MUL[A[..., 0], B[0]]
        for i in range(1, k):
            t = self.MUL[A[..., i][..., None], B[i][None, ...]] if B.ndim > 1 else self.MUL[A[..., i], B[i]]
            out = self.ADD[out, t]
        return out

    def matmul(self, A, B):
        return self.dot(A, B)


def points(F):
    q = F.q
    return np.array([(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)])


def normalise(F, V):
    V = np.atleast_2d(V)
    first = np.argmax(V != 0, axis=1)
    lead = V[np.arange(len(V)), first]
    return F.MUL[V, F.INV[lead][:, None]]


def key(F, V):
    V = normalise(F, V); q = F.q
    return V[:, 0] * q * q + V[:, 1] * q + V[:, 2]


def monomials(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def eval_monos(F, X, d):
    cols = []
    for (a, b, c) in monomials(d):
        v = np.ones(len(X), dtype=np.int64)
        for _ in range(a): v = F.MUL[v, X[:, 0]]
        for _ in range(b): v = F.MUL[v, X[:, 1]]
        for _ in range(c): v = F.MUL[v, X[:, 2]]
        cols.append(v)
    return np.stack(cols, 1)


def form_action(F, M, d):
    """T with (f o M) = T f, built by evaluating at enough points and solving (interpolation-free:
    columns = coefficients of monomial o M computed by polynomial expansion)."""
    mons = monomials(d); ix = {m: i for i, m in enumerate(mons)}
    def pmul(f, g):
        h = {}
        for e1, c1 in f.items():
            for e2, c2 in g.items():
                e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2])
                h[e] = int(F.ADD[h.get(e, 0), F.MUL[c1, c2]])
        return h
    lin = [{(1, 0, 0): int(M[i][0]), (0, 1, 0): int(M[i][1]), (0, 0, 1): int(M[i][2])} for i in range(3)]
    T = np.zeros((len(mons), len(mons)), dtype=np.int64)
    for j, (a, b, c) in enumerate(mons):
        f = {(0, 0, 0): 1}
        for _ in range(a): f = pmul(f, lin[0])
        for _ in range(b): f = pmul(f, lin[1])
        for _ in range(c): f = pmul(f, lin[2])
        for e, v in f.items():
            T[ix[e], j] = F.ADD[T[ix[e], j], v]
    return T


def nullspace(F, A):
    A = np.array(A) % F.q; r, c = A.shape; piv = []; row = 0
    for col in range(c):
        if row == r: break
        nz = np.nonzero(A[row:, col])[0]
        if len(nz) == 0: continue
        k = row + nz[0]; A[[row, k]] = A[[k, row]]
        A[row] = F.MUL[A[row], F.INV[A[row, col]]]
        for i in range(r):
            if i != row and A[i, col]:
                A[i] = F.ADD[A[i], F.NEG[F.MUL[A[i, col], A[row]]]]
        piv.append(col); row += 1
    B = []
    for f in [j for j in range(c) if j not in piv]:
        v = np.zeros(c, dtype=np.int64); v[f] = 1
        for i, pc in enumerate(piv): v[pc] = F.NEG[A[i, f]]
        B.append(v)
    return np.array(B, dtype=np.int64).reshape(len(B), c)


def proj_points(F, k):
    """All normalised points of P^{k-1}(F_q)."""
    q = F.q; out = []
    for i in range(k):
        for tail in itertools.product(range(q), repeat=k - 1 - i):
            out.append([0] * i + [1] + list(tail))
    return np.array(out, dtype=np.int64)


def best_in_family(F, S, B, d, P):
    """Exact max of m* over the projective family spanned by rows of B (brute force)."""
    Es = eval_monos(F, S, d)
    Y = proj_points(F, len(B))
    coefs = F.dot(Y, B) if len(B) > 1 else B.copy()
    vals = F.dot(Es, coefs.T)              # s x ncurves
    raw = (vals == 0).sum(0)
    best = (0, None)
    EP = eval_monos(F, P, d)
    for idx in np.argsort(-raw)[:40]:
        if raw[idx] <= best[0]: break
        coef = coefs[idx]
        Z = F.dot(EP, coef) == 0
        ZP = P[Z]
        # line components: lines with >= d+1 zeros
        cnt = (F.dot(P, ZP.T) == 0).sum(1)
        comps = P[cnt >= d + 1]
        X = S[F.dot(Es, coef) == 0]
        on = (F.dot(X, comps.T) == 0).any(1) if len(comps) else np.zeros(len(X), bool)
        m = int(len(X) - on.sum())
        if m > best[0]: best = (m, dict(coef=coef.tolist(), nE=int(Z.sum()), lines=len(comps), raw=int(raw[idx])))
    return best


def loads(F, S, P):
    return (F.dot(P, S.T) == 0).sum(1)


def inv_scan(F, S, gens, d, P):
    """Max m* over curves semi-invariant under some element of the given list (prime order elements)."""
    best = (0, None)
    for M in gens:
        T = form_action(F, M, d); N = len(T)
        for lam in range(1, F.q):
            A = T.copy()
            for i in range(N): A[i, i] = F.ADD[A[i, i], F.NEG[lam]]
            B = nullspace(F, A)
            if len(B) == 0 or F.q ** (len(B) - 1) > 2e5: continue
            b = best_in_family(F, S, B, d, P)
            if b[0] > best[0]: best = (b[0], dict(b[1], dim=len(B)))
    return best


def run():
    out = []
    rng = np.random.default_rng(9)
    # q = 27: x^3 = x + 2  (modulus x^3 - x - 2 = x^3 + 2x + 1 over F_3: coefficients low..high [1,2,0,1])
    for (p, r, mod) in [(3, 2, [2, 2, 1]), (3, 3, [1, 2, 0, 1])]:
        F = GF(p, r, mod); q = F.q; P = points(F)
        a = F.gen
        D = lambda u, v, w: np.array([[u, 0, 0], [0, v, 0], [0, 0, w]])
        sets = {}
        if q == 27:
            S = [(x, F.pw(x, 3), 1) for x in range(q)] + [(x, int(F.NEG[F.pw(x, 3)]), 1) for x in range(q)] + [(0, 1, 0)]
            S = np.unique(normalise(F, np.array(S)), axis=0)
            # group: diag(t, t^3, 1) and diag(1, -1, 1); prime-order elements: t of order 13 and 2
            g13 = F.pw(a, 2)
            gens = [D(g13, F.pw(g13, 3), 1), D(1, int(F.NEG[1]), 1), D(int(F.NEG[1]), int(F.NEG[1]), 1)]
            sets['twograph'] = (S, gens)
        else:
            # Hermitian unital x^4 + y^4 + z^4 = 0 (q = 9, s = 3): invariant under diag(t, 1, 1), t^4 = 1, and permutations
            Uu = P[eval_monos(F, P, 4) @ np.array([1 if m in ((4, 0, 0), (0, 4, 0), (0, 0, 4)) else 0 for m in monomials(4)]) % 1 == 0]
            herm = np.array([1 if m in ((4, 0, 0), (0, 4, 0), (0, 0, 4)) else 0 for m in monomials(4)])
            Uu = P[F.dot(eval_monos(F, P, 4), herm) == 0]
            i4 = F.pw(a, 2)       # order 4
            gens = [D(F.pw(i4, 2), 1, 1), np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]]), np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]])]
            sets['unital'] = (Uu, gens)
            B = np.unique(normalise(F, np.array([v for v in itertools.product(range(3), repeat=3) if any(v)])), axis=0)
            Bg = [np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]]), np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]])]
            sets['baer'] = (B, Bg)
        for name, (S, gens) in sets.items():
            L = loads(F, S, P)
            for d in (3, 4):
                bw = inv_scan(F, S, gens, d, P)
                ctr = []
                for t in range(3):
                    R = P[rng.choice(len(P), len(S), replace=False)]
                    ctr.append(inv_scan(F, R, gens, d, P)[0])
                rec = dict(q=q, set=name, s=len(S), loads=[int(L.min()), int(L.max())], d=d, inv_best=bw[0],
                           desc=bw[1] and {k: v for k, v in bw[1].items() if k != 'coef'}, uniform_controls=ctr)
                print(json.dumps(rec), flush=True); out.append(rec)
    json.dump(out, open(os.path.join(HERE, '..', 'out', 'gfq_calib.json'), 'w'), indent=1)


if __name__ == '__main__':
    run()
