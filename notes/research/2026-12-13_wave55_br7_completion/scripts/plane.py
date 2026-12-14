"""Minimal PG(2,q) toolkit for q prime and q = 8, 9, 16, 25, 27 (copied from the wave-51 gap audit, extended with q = 8, 16).
Points/lines are normalised homogeneous triples; incidence via dot product over GF(q)."""
import itertools
import numpy as np

class GF:
    def __init__(self, q):
        self.q = q
        p = q; r = 1
        for pp in (2, 3, 5, 7):
            if q % pp == 0 and q != pp:
                p = pp; r = 0; t = q
                while t > 1: t //= pp; r += 1
        self.p, self.r = p, r
        if r == 1:
            self.add = np.add.outer(np.arange(q), np.arange(q)) % q
            self.mul = np.multiply.outer(np.arange(q), np.arange(q)) % q
        else:
            # elements = integers 0..q-1 as base-p digit vectors; modulus: x^2+1 (q=9) or x^3-x-1 (q=27)
            mod = {8: [1, 1, 0, 1], 16: [1, 1, 0, 0, 1], 9: [1, 0, 1], 25: [3, 0, 1], 27: [-1, -1, 0, 1]}[q]
            def tovec(a): return [(a // p**i) % p for i in range(r)]
            def toint(v): return sum((v[i] % p) * p**i for i in range(r))
            def mulv(a, b):
                c = [0] * (2 * r - 1)
                for i in range(r):
                    for j in range(r): c[i + j] += a[i] * b[j]
                for k in range(2 * r - 2, r - 1, -1):
                    co = c[k]; c[k] = 0
                    for i in range(r): c[k - r + i] -= co * mod[i]
                return [x % p for x in c[:r]]
            V = [tovec(a) for a in range(q)]
            self.add = np.array([[toint([(V[a][i] + V[b][i]) % p for i in range(r)]) for b in range(q)] for a in range(q)])
            self.mul = np.array([[toint(mulv(V[a], V[b])) for b in range(q)] for a in range(q)])
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.array([0] + [int(np.where(self.mul[a] == 1)[0][0]) for a in range(1, q)])

class PG2:
    def __init__(self, q):
        self.q = q; F = self.F = GF(q)
        pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, a) for a in range(q)] + [(0, 0, 1)]
        self.pts = pts; self.N = len(pts); self.idx = {v: i for i, v in enumerate(pts)}
        P = np.array(pts)
        inc = np.zeros((self.N, self.N), dtype=np.int8)
        for j, L in enumerate(pts):
            s = F.mul[P[:, 0], L[0]]
            s = F.add[s, F.mul[P[:, 1], L[1]]]
            s = F.add[s, F.mul[P[:, 2], L[2]]]
            inc[j] = (s == 0)
        self.inc = inc          # inc[line, point]
    def normalise(self, v):
        F = self.F
        for c in v:
            if c % self.q:
                i = F.inv[c % self.q]
                return tuple(int(F.mul[x % self.q, i]) for x in v)
        raise ValueError
    def index(self, v): return self.idx[self.normalise(v)]
    def loads(self, S):
        x = np.zeros(self.N, dtype=np.int64); x[list(S)] = 1
        return self.inc.astype(np.int64) @ x

def read_homog(P, path):
    S = []
    for line in open(path):
        line = line.split('#')[0].strip()
        if not line: continue
        a = [int(t) for t in line.replace(',', ' ').split()]
        S.append(P.index(tuple(a)))
    return sorted(set(S))

def S_A(P, Q=3):
    """Char-3 two additive graphs {(x,x^Q)} u {(x,nu x^Q)} u {(0,1,0)} (construction as in the wave-33/42 memos)."""
    F, q = P.F, P.q
    def pw(a, e):
        r = 1
        for _ in range(e): r = int(F.mul[r, a])
        return r
    pows = {pw(a, Q - 1) for a in range(1, q)}
    nu = next(a for a in range(1, q) if a not in pows)
    S = {P.index((1, x, pw(x, Q))) for x in range(q)}
    S |= {P.index((1, x, int(F.mul[nu, pw(x, Q)]))) for x in range(q)}
    S.add(P.index((0, 0, 1)))
    return sorted(S)
