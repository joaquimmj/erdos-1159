"""Minimal finite fields GF(p^r) with numpy tables (elements = ints 0..q-1)."""
import itertools
import numpy as np

class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % p
            self.mul = (a[:, None] * a[None, :]) % p
            self.neg = (-a) % p
        else:
            dig = np.array([[(e // p ** k) % p for k in range(r)] for e in range(q)])
            w = np.array([p ** k for k in range(r)])
            self.add = np.array([((dig[a] + dig) % p) @ w for a in range(q)])
            self.neg = ((-dig) % p) @ w
            for tail in itertools.product(range(p), repeat=r):
                if tail[0] == 0:
                    continue
                mod = list(tail) + [1]
                seen = self._powers(mod)
                if len(set(seen)) == q - 1:
                    break
            exp = seen
            log = {e: k for k, e in enumerate(exp)}
            self.mul = np.zeros((q, q), dtype=np.int64)
            for a in range(1, q):
                la = log[a]
                self.mul[a, 1:] = [exp[(la + log[b]) % (q - 1)] for b in range(1, q)]
        self.sub = self.add[:, self.neg]
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])

    def _powers(self, mod):
        p, r, q = self.p, self.r, self.q
        cur = [1] + [0] * (r - 1)
        seen = []
        for _ in range(q - 1):
            seen.append(sum(c * p ** k for k, c in enumerate(cur)))
            nxt = [0] + cur  # multiply by x
            c = nxt[r]
            nxt = nxt[:r]
            if c:
                nxt = [(nxt[k] - c * mod[k]) % p for k in range(r)]
            cur = nxt
        return seen

    def pw(self, a, n):
        res, b = 1, a
        while n:
            if n & 1:
                res = int(self.mul[res, b])
            b = int(self.mul[b, b])
            n >>= 1
        return res

def norm(F, v):
    for c in (2, 1, 0):
        if v[c]:
            iv = int(F.inv[v[c]])
            return tuple(int(F.mul[iv, t]) for t in v)
    raise ValueError

def all_lines(F):
    q = F.q
    L = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
    return L

def loads(F, S):
    """line loads of point list S (list of triples); returns array over all_lines order."""
    q = F.q
    P = np.array(S)
    L = np.array(all_lines(F))
    out = np.zeros(len(L), dtype=np.int64)
    for i, l in enumerate(L):
        v = F.add[F.add[F.mul[l[0], P[:, 0]], F.mul[l[1], P[:, 1]]], F.mul[l[2], P[:, 2]]]
        out[i] = int((v == 0).sum())
    return out

def read_set(path, F):
    S = []
    for ln in open(path):
        ln = ln.split('#')[0].split()
        if len(ln) == 3:
            S.append(norm(F, tuple(int(t) % F.p for t in ln)))
    return sorted(set(S))
