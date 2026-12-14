"""Lemma U test: Tao's uncertainty principle (Z/p, p prime: |supp h| + |supp h^| >= p+1 for h != 0)
applied to pencil projections of a (1..C)-set S of PG(2,q).

For every flag (d, l) (point d, line l through d): the q lines through d other than l form an
affine line AG(1,q) (coordinate t: line_t = <d, B + t*A>, A = l meet m, m a line not through d).
g(t) = |S cap line_t| - [d in S]; h = g - (modal value of g).  If h != 0 we record
margin = |supp h| + |supp h^| - (q+1), Fourier over (F_q,+) with characters exp(2 pi i Tr(lambda t)/p).
For q prime the margin is >= 0 by Tao's theorem; for q = 9, 27 it can be negative.
Usage: python3 uncert.py  (writes a table to stdout)."""
import sys, itertools, random
import numpy as np

IRRED = {(3, 2): [2, 2, 1], (3, 3): [1, 2, 0, 1]}   # x^2+2x+2, x^3+2x+1 (low degree first, monic)

class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        dig = lambda a: [(a // p ** i) % p for i in range(r)]
        und = lambda d: sum(c * p ** i for i, c in enumerate(d))
        self.add = np.array([[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)])
        self.neg = np.array([und([(-x) % p for x in dig(a)]) for a in range(q)])
        if r == 1:
            self.mul = np.array([[(a * b) % p for b in range(q)] for a in range(q)])
        else:
            mod = IRRED[(p, r)]
            def pm(a, b):
                da, db = dig(a), dig(b); pr = [0] * (2 * r - 1)
                for i, x in enumerate(da):
                    for j, y in enumerate(db):
                        pr[i + j] = (pr[i + j] + x * y) % p
                for k in range(2 * r - 2, r - 1, -1):
                    c = pr[k]
                    if c:
                        for i in range(r + 1):
                            pr[k - r + i] = (pr[k - r + i] - c * mod[i]) % p
                return und(pr[:r])
            self.mul = np.array([[pm(a, b) for b in range(q)] for a in range(q)])
        self.inv = np.zeros(q, dtype=int)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])
        assert all(self.inv[a] for a in range(1, q)), 'not a field'
        # absolute trace Tr(a) = a + a^p + ... (as element of F_p = digit 0 after summing)
        def pw(a, e):
            x = 1
            for _ in range(e): x = self.mul[x, a]
            return x
        self.pw = pw
        self.tr = np.zeros(q, dtype=int)
        for a in range(q):
            s = 0
            for i in range(r): s = self.add[s, pw(a, p ** i)]
            assert s < p
            self.tr[a] = s

class Plane:
    def __init__(self, F):
        self.F = F; q = F.q
        self.pts = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
        self.idx = {P: i for i, P in enumerate(self.pts)}
        n = len(self.pts); P = np.array(self.pts); F_ = F
        self.inc = np.zeros((n, n), dtype=bool)
        for j, L in enumerate(self.pts):
            v = F_.add[F_.add[F_.mul[P[:, 0], L[0]], F_.mul[P[:, 1], L[1]]], F_.mul[P[:, 2], L[2]]]
            self.inc[:, j] = (v == 0)
    def norm(self, v):
        F = self.F
        for k in (2, 1, 0):
            if v[k]:
                i = F.inv[v[k]]
                return tuple(int(F.mul[x, i]) for x in v)
        raise ValueError
    def cross(self, u, v):
        F = self.F; m = F.mul; a = F.add; s = lambda x, y: a[x, F.neg[y]]
        return (s(m[u[1], v[2]], m[u[2], v[1]]), s(m[u[2], v[0]], m[u[0], v[2]]), s(m[u[0], v[1]], m[u[1], v[0]]))
    def loads(self, S):
        x = np.zeros(len(self.pts), dtype=bool); x[list(S)] = True
        return self.inc[x].sum(axis=0)

def margins(Pl, S, maxflags=None, rng=None):
    F = Pl.F; q = F.q; p = F.p
    Sset = set(S); ld = Pl.loads(S)
    assert ld.min() >= 1, 'not blocking'
    # character table chi[lam, t] = exp(2 pi i Tr(lam t)/p)
    chi = np.exp(2j * np.pi * F.tr[F.mul] / p)
    out = []
    n = len(Pl.pts)
    flags = [(d, j) for d in range(n) for j in np.where(Pl.inc[d])[0]]
    if maxflags and len(flags) > maxflags:
        flags = rng.sample(flags, maxflags)
    for d, j in flags:
        D = Pl.pts[d]
        # a line m not through d, A = l cap m, B another point of m
        mj = next(k for k in range(n) if not Pl.inc[d, k])
        A = Pl.norm(Pl.cross(Pl.pts[j], Pl.pts[mj]))
        B = next(Pl.pts[i] for i in np.where(Pl.inc[:, mj])[0] if Pl.pts[i] != A)
        g = np.zeros(q, dtype=int)
        for t in range(q):
            X = tuple(int(F.add[B[k], F.mul[t, A[k]]]) for k in range(3))
            L = Pl.idx[Pl.norm(Pl.cross(D, X))]
            g[t] = ld[L] - (1 if d in Sset else 0)
        vals, cnt = np.unique(g, return_counts=True)
        h = g - vals[np.argmax(cnt)]
        if not h.any():
            out.append(None); continue
        hh = chi @ h
        out.append(int((h != 0).sum()) + int((np.abs(hh) > 1e-7).sum()) - (q + 1))
    return out

def baer(Pl):
    F = Pl.F; sub = [a for a in range(F.q) if F.pw(a, F.p) == a]
    return sorted({Pl.idx[Pl.norm(v)] for v in itertools.product(sub, repeat=3) if any(v)})
def hermitian(Pl):
    F = Pl.F; e = int(round(F.q ** 0.5)) + 1
    return [i for i, (a, b, c) in enumerate(Pl.pts) if F.add[F.add[F.pw(a, e), F.pw(b, e)], F.pw(c, e)] == 0]
def two_graph(Pl):
    F = Pl.F; S = set()
    for x in range(F.q):
        y = F.pw(x, 3); S.add(Pl.idx[(x, y, 1)]); S.add(Pl.idx[(x, int(F.neg[y]), 1)])
    ld = Pl.loads(S)
    if ld.min() == 0:       # add the vertical point if needed
        S.add(Pl.idx[(0, 1, 0)])
    return sorted(S)
def read_witness(Pl, path):
    S = []
    for line in open(path):
        if line.startswith('#') or not line.strip(): continue
        S.append(Pl.idx[Pl.norm(tuple(int(t) for t in line.split()))])
    return S

def report(name, Pl, S, rng, maxflags=None):
    ld = Pl.loads(S)
    m = margins(Pl, S, maxflags, rng)
    mm = [x for x in m if x is not None]
    neg = sum(1 for x in mm if x < 0)
    print(f'q={Pl.F.q:3d} {name:14s} |S|={len(S):4d} loads {ld.min()}..{ld.max()} flags={len(m)} const={m.count(None)} '
          f'margin min={min(mm)} median={int(np.median(mm))} max={max(mm)} violations={neg}', flush=True)

if __name__ == '__main__':
    rng = random.Random(1)
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    for p, f in [(7, 'q7_cap4.txt'), (11, 'q11_cap4.txt'), (13, 'q13_cap5.txt'), (17, 'q17_cap5.txt'), (19, 'q19_cap5.txt')]:
        Pl = Plane(GF(p)); report('witness', Pl, read_witness(Pl, f'{root}/results/{f}'), rng)
    Pl = Plane(GF(3, 2))
    report('baer', Pl, baer(Pl), rng); report('hermitian', Pl, hermitian(Pl), rng)
    Pl27 = Plane(GF(3, 3))
    report('two_graph', Pl27, two_graph(Pl27), rng)
    # random blocking sets of comparable density (q = 9, 27, 13) as controls
    for Pl_, k in [(Pl, 30), (Pl27, 110), (Plane(GF(13)), 40)]:
        while True:
            S = rng.sample(range(len(Pl_.pts)), k)
            if Pl_.loads(S).min() >= 1: break
        report('random', Pl_, S, rng)
