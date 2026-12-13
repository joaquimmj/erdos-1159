"""GF(q) (q = p^r, small) and PG(2,q) incidence. Points/lines are normalised triples
(first nonzero coordinate from the right equal to 1, as (x,y,1),(x,1,0),(1,0,0))."""
import itertools, numpy as np

IRRED = {4: [1, 1], 8: [1, 1, 0], 9: [1, 0], 16: [1, 1, 0, 0], 25: [3, 0], 27: [1, 2, 0],
         49: [4, 0], 81: [1, 0, 0, 2], 125: [2, 3, 0]}
# x^r = sum c_i x^i  (c_0 + c_1 x + ...) -- checked to give a field below

def factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r = 0; m = q
            while m % p == 0: m //= p; r += 1
            assert m == 1, "not a prime power"
            return p, r

class GF:
    def __init__(self, q):
        self.q = q; p, r = factor(q); self.p, self.r = p, r
        if r == 1:
            self.add = np.add.outer(np.arange(q), np.arange(q)) % q
            self.mul = np.multiply.outer(np.arange(q), np.arange(q)) % q
        else:
            red = None
            dig = lambda a: [(a // p**i) % p for i in range(r)]
            und = lambda d: sum(d[i] * p**i for i in range(r))
            def mul(a, b):
                da, db = dig(a), dig(b); pr = [0] * (2 * r - 1)
                for i in range(r):
                    for j in range(r): pr[i + j] = (pr[i + j] + da[i] * db[j]) % p
                for k in range(2 * r - 2, r - 1, -1):
                    c = pr[k]; pr[k] = 0
                    for i in range(r): pr[k - r + i] = (pr[k - r + i] + c * red[i]) % p
                return und(pr[:r])
            for cand in itertools.product(range(p), repeat=r):
                red = list(cand)
                if red[0] == 0: continue
                # x is primitive-ish check: field test on x
                ok = True
                tbl = {}
                # quick irreducibility: no a*b == 0 with a,b != 0 among all elements (brute)
                if all(mul(a, b) != 0 for a in range(1, q) for b in range(1, q)):
                    break
            self.red = red
            self.add = np.array([[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)])
            self.mul = np.array([[mul(a, b) for b in range(q)] for a in range(q)])
        for a in range(1, q):
            assert (self.mul[a] == 1).sum() == 1, "not a field"
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.array([0] + [int(np.where(self.mul[a] == 1)[0][0]) for a in range(1, q)])
    def pw(self, a, e):
        r = 1
        for _ in range(e): r = self.mul[r, a]
        return int(r)

class PG2:
    def __init__(self, q):
        self.F = F = GF(q); self.q = q
        pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
        self.pts = pts; self.idx = {P: i for i, P in enumerate(pts)}; self.N = len(pts)
        A, M = F.add, F.mul
        P = np.array(pts)
        inc = np.zeros((self.N, self.N), dtype=bool)  # inc[line, point]
        for j, (a, b, c) in enumerate(pts):
            v = A[A[M[a, P[:, 0]], M[b, P[:, 1]]], M[c, P[:, 2]]]
            inc[j] = (v == 0)
        assert (inc.sum(1) == q + 1).all()
        self.inc = inc
        self.lines = [np.nonzero(inc[j])[0] for j in range(self.N)]
        self.ptlines = [np.nonzero(inc[:, i])[0] for i in range(self.N)]
    def normalise(self, v):
        F = self.F; v = list(v)
        for k in (2, 1, 0):
            if v[k] != 0:
                iv = F.inv[v[k]]; return tuple(int(F.mul[iv, x]) for x in v)
        raise ValueError
    def index(self, v): return self.idx[self.normalise(v)]
    def loads(self, S):
        x = np.zeros(self.N, dtype=bool); x[list(S)] = True
        return self.inc[:, x].sum(1)

def read_coords(path):
    out = []
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith('#'): continue
        out.append(tuple(int(t) for t in ln.replace(',', ' ').split()[:3]))
    return out
