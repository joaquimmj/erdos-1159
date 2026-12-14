"""Self-contained PG(2,q) toolkit (q prime, 9, 27): field tables, point normalisation,
lines through >= 2 points of a set, line spectra.  No dependency on other repo code."""
import itertools, numpy as np

IRRED = {(3, 2): [2, 2], (3, 3): [1, 2, 0], (2, 2): [1, 1], (2, 3): [1, 1, 0], (5, 2): [2, 4]}


class GF:
    """Elements 0..q-1 (base-p digits = polynomial coefficients). add/mul/inv tables."""
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % p
            self.mul = (a[:, None] * a[None, :]) % p
        else:
            digs = [[(a // p ** k) % p for k in range(r)] for a in range(q)]
            enc = lambda v: sum((c % p) * p ** k for k, c in enumerate(v))
            self.add = np.array([[enc([x + y for x, y in zip(digs[a], digs[b])]) for b in range(q)] for a in range(q)])
            red = IRRED[(p, r)]
            mul = np.zeros((q, q), dtype=np.int64)
            for a in range(q):
                for b in range(q):
                    pr = [0] * (2 * r - 1)
                    for i in range(r):
                        for j in range(r):
                            pr[i + j] += digs[a][i] * digs[b][j]
                    for d in range(2 * r - 2, r - 1, -1):
                        c = pr[d]; pr[d] = 0
                        for k in range(r):
                            pr[d - r + k] -= c * red[k]
                    mul[a, b] = enc(pr[:r])
            self.mul = mul
        self.neg = np.array([int(np.nonzero(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.nonzero(self.mul[a] == 1)[0][0])
        # sanity: multiplicative group cyclic of order q-1 (irreducibility check)
        assert len({int(x) for x in self.mul[1:, 1:].ravel()}) == q - 1 and all(self.mul[a, b] for a in range(1, q) for b in range(1, q))

    def sub(self, a, b):
        return self.add[a, self.neg[b]]

    def pw(self, x, e):
        y = 1
        for _ in range(e):
            y = int(self.mul[y, x])
        return y


def norm(F, v):
    k = next(x for x in v if x)
    ki = F.inv[k]
    return tuple(int(F.mul[ki, x]) for x in v)


def all_points(F):
    q = F.q
    return [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]


def cross(F, u, v):
    m, s = F.mul, F.sub
    return (s(m[u[1], v[2]], m[u[2], v[1]]), s(m[u[2], v[0]], m[u[0], v[2]]), s(m[u[0], v[1]], m[u[1], v[0]]))


def dot(F, u, v):
    m, a = F.mul, F.add
    return a[a[m[u[0], v[0]], m[u[1], v[1]]], m[u[2], v[2]]]


def lines_of_set(F, P):
    """dict line-key -> sorted list of indices of points of P on it, for lines with >= 2 points."""
    P = [norm(F, v) for v in P]
    assert len(set(P)) == len(P)
    if F.r == 1:
        p = F.p
        A = np.array(P, dtype=np.int64)
        n = len(P)
        I, J = np.triu_indices(n, 1)
        u, v = A[I], A[J]
        L = np.stack([(u[:, 1] * v[:, 2] - u[:, 2] * v[:, 1]) % p, (u[:, 2] * v[:, 0] - u[:, 0] * v[:, 2]) % p,
                      (u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]) % p], 1)
        first = np.where(L[:, 0] != 0, L[:, 0], np.where(L[:, 1] != 0, L[:, 1], L[:, 2]))
        inv = np.array([0] + [pow(int(x), p - 2, p) for x in range(1, p)], dtype=np.int64)
        L = (L * inv[first][:, None]) % p
        key = L[:, 0] * p * p + L[:, 1] * p + L[:, 2]
        order = np.argsort(key, kind="stable")
        out = {}
        ks, Is, Js = key[order], I[order], J[order]
        brk = np.nonzero(np.diff(ks))[0] + 1
        for a, b in zip(np.r_[0, brk], np.r_[brk, len(ks)]):
            out[int(ks[a])] = sorted(set(Is[a:b].tolist()) | set(Js[a:b].tolist()))
        return out
    out = {}
    for i, j in itertools.combinations(range(len(P)), 2):
        out.setdefault(norm(F, cross(F, P[i], P[j])), set()).update((i, j))
    return {k: sorted(v) for k, v in out.items()}


def spectrum(F, P):
    from collections import Counter
    return dict(sorted(Counter(len(l) for l in lines_of_set(F, P).values()).items()))


def line_loads(F, P):
    """loads of all q^2+q+1 lines (for checking (1..C)-property)."""
    Ls = all_points(F)  # lines have the same normal forms as points
    if F.r == 1:
        A = np.array([norm(F, v) for v in P], dtype=np.int64)
        Lm = np.array(Ls, dtype=np.int64)
        out = np.zeros(len(Ls), dtype=np.int64)
        for s in range(0, len(Ls), 4096):
            out[s:s + 4096] = ((Lm[s:s + 4096] @ A.T) % F.p == 0).sum(1)
        return out
    return np.array([sum(1 for v in P if dot(F, l, v) == 0) for l in Ls])


def read_triples(path, p):
    P = []
    for ln in open(path):
        ln = ln.split('#')[0].split()
        if len(ln) >= 3:
            P.append(tuple(int(x) % p for x in ln[:3]))
    return P
