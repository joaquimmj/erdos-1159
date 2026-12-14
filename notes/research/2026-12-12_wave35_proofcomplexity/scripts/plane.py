"""PG(2,q) for q in {2,3,4,5,7,8,9,11,13,16,25,27,...}; exact PGL(3,q) canonical forms of small point sets.
Canonical form: min over ordered frames (quadrangles) of the sorted image; degenerate sets handled separately.
Pure python; no external deps."""
import itertools

def _irreducible(p, k):
    # find monic irreducible poly of degree k over F_p (coeff list low->high), brute force
    for c in itertools.product(range(p), repeat=k):
        f = list(c) + [1]
        if f[0] == 0: continue
        # check no roots in extension trivially via: no factor of degree <= k//2 -> brute: test all monic polys of degree d<=k/2
        ok = True
        for d in range(1, k // 2 + 1):
            for g in itertools.product(range(p), repeat=d):
                gg = list(g) + [1]
                # polynomial remainder f mod gg
                r = f[:]
                while len(r) >= len(gg):
                    lead = r[-1]
                    sh = len(r) - len(gg)
                    for i in range(len(gg)):
                        r[sh + i] = (r[sh + i] - lead * gg[i]) % p
                    r.pop()
                    while r and r[-1] == 0: r.pop()
                if not r: ok = False; break
            if not ok: break
        if ok: return f
    raise ValueError

class GF:
    def __init__(self, q):
        p = None
        for d in range(2, q + 1):
            if q % d == 0: p = d; break
        k = 0; t = q
        while t > 1:
            assert t % p == 0; t //= p; k += 1
        self.q, self.p, self.k = q, p, k
        if k == 1:
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        else:
            f = _irreducible(p, k)
            def tovec(a): return [(a // p**i) % p for i in range(k)]
            def toint(v): return sum(v[i] * p**i for i in range(k))
            self.add = [[toint([(x + y) % p for x, y in zip(tovec(a), tovec(b))]) for b in range(q)] for a in range(q)]
            def pmul(a, b):
                va, vb = tovec(a), tovec(b)
                r = [0] * (2 * k)
                for i in range(k):
                    for j in range(k):
                        r[i + j] = (r[i + j] + va[i] * vb[j]) % p
                for d in range(2 * k - 1, k - 1, -1):
                    c = r[d]
                    if c:
                        for i in range(k + 1):
                            r[d - k + i] = (r[d - k + i] - c * f[i]) % p
                return toint(r[:k])
            self.mul = [[pmul(a, b) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
    def sub(self, a, b): return self.add[a][self.neg[b]]

class Plane:
    def __init__(self, q):
        self.q = q
        F = self.F = GF(q)
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for x in range(q): pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.idx = {v: i for i, v in enumerate(pts)}
        self.N = len(pts)
        # lines: same normalized coords as duals
        A, M = F.add, F.mul
        lines = []
        self.lines_through = [[] for _ in pts]
        for li, l in enumerate(pts):
            L = [i for i, v in enumerate(pts) if A[A[M[l[0]][v[0]]][M[l[1]][v[1]]]][M[l[2]][v[2]]] == 0]
            lines.append(L)
            for i in L: self.lines_through[i].append(li)
        self.lines = lines
        self.lineset = [frozenset(L) for L in lines]
        self.join = {}
        for li, L in enumerate(lines):
            for a in L:
                for b in L:
                    if a != b: self.join[(a, b)] = li
    def normalize(self, v):
        F = self.F
        for c in (2, 1, 0):
            if v[c]:
                iv = F.inv[v[c]]
                return self.idx[tuple(F.mul[iv][x] for x in v)]
        raise ValueError
    def collinear(self, a, b, c):
        if a == b or b == c or a == c: return True
        return c in self.lineset[self.join[(a, b)]]
    # 3x3 linear algebra over F
    def _det(self, m):
        F = self.F; A, M = F.add, F.mul; s = F.sub
        t1 = M[m[0][0]][s(M[m[1][1]][m[2][2]], M[m[1][2]][m[2][1]])]
        t2 = M[m[0][1]][s(M[m[1][0]][m[2][2]], M[m[1][2]][m[2][0]])]
        t3 = M[m[0][2]][s(M[m[1][0]][m[2][1]], M[m[1][1]][m[2][0]])]
        return A[s(t1, t2)][t3]
    def _inv3(self, m):
        F = self.F; M = F.mul; s = F.sub
        d = self._det(m); assert d
        idd = F.inv[d]
        c = [[0] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                r = [x for x in range(3) if x != j]; cc = [x for x in range(3) if x != i]
                mi = s(M[m[r[0]][cc[0]]][m[r[1]][cc[1]]], M[m[r[0]][cc[1]]][m[r[1]][cc[0]]])
                if (i + j) % 2: mi = F.neg[mi]
                c[i][j] = M[mi][idd]   # inverse[i][j] = cofactor[j][i]/det
        return c
    def _apply(self, g, i):
        F = self.F; A, M = F.add, F.mul
        v = self.pts[i]
        w = tuple(A[A[M[g[r][0]][v[0]]][M[g[r][1]][v[1]]]][M[g[r][2]][v[2]]] for r in range(3))
        return self.normalize(w)
    def frame_map(self, a, b, c, d):
        """projectivity sending a,b,c,d (quadrangle) to e1,e2,e3,(1,1,1)"""
        P = self.pts
        m = [[P[a][r], P[b][r], P[c][r]] for r in range(3)]
        mi = self._inv3(m)
        lam = [self.F.add[self.F.add[self.F.mul[mi[r][0]][P[d][0]]][self.F.mul[mi[r][1]][P[d][1]]]][self.F.mul[mi[r][2]][P[d][2]]] for r in range(3)]
        # g = diag(lam)^-1 * mi
        F = self.F
        return [[F.mul[F.inv[lam[r]]][mi[r][c2]] for c2 in range(3)] for r in range(3)]
    def lines_of_set(self, W):
        """maximal collinear subsets of size>=3"""
        W = list(W); res = set()
        for a, b in itertools.combinations(W, 2):
            L = self.lineset[self.join[(a, b)]]
            S = frozenset(x for x in W if x in L)
            if len(S) >= 3: res.add(S)
        return res
    def canon(self, W):
        """canonical form (tuple) of point set W under PGL(3,q)."""
        W = tuple(sorted(set(W)))
        n = len(W)
        if n <= 2: return ('s', n)
        big = self.lines_of_set(W)
        if n == 3: return ('c3',) if big else ('t3',)
        # invariant per point: sorted sizes of big lines through it
        inv = {x: tuple(sorted((len(S) for S in big if x in S), reverse=True)) for x in W}
        # quadrangles?
        quads = []
        for a, b, c, d in itertools.combinations(W, 4):
            if not any(len(S & {a, b, c, d}) >= 3 for S in big):
                quads.append((a, b, c, d))
        if quads:
            # restrict to quadrangles whose sorted invariant multiset is minimal
            key = lambda Q: tuple(sorted(inv[x] for x in Q))
            kmin = min(key(Q) for Q in quads)
            best = None
            for Q in quads:
                if key(Q) != kmin: continue
                for a, b, c, d in itertools.permutations(Q):
                    g = self.frame_map(a, b, c, d)
                    img = tuple(sorted(self._apply(g, x) for x in W))
                    if best is None or img < best: best = img
            return ('f',) + best
        # degenerate: subset of line + point
        S = max(big, key=len)
        off = [x for x in W if x not in S]
        assert len(off) <= 1, W
        best = None
        for a, b, c in itertools.permutations(sorted(S), 3):
            if off:
                o = off[0]
                # frame: a->e1, b->e2, o->e3, c->(1,1,0)  : use d = c + o  (a point on line co) -- instead build matrix directly
                P = self.pts; F = self.F
                m = [[P[a][r], P[b][r], P[o][r]] for r in range(3)]
                mi = self._inv3(m)
                lam = [F.add[F.add[F.mul[mi[r][0]][P[c][0]]][F.mul[mi[r][1]][P[c][1]]]][F.mul[mi[r][2]][P[c][2]]] for r in range(3)]
                # lam[2]==0 since c on line ab
                g = [[F.mul[F.inv[lam[r]]][mi[r][k]] for k in range(3)] if r < 2 else mi[2][:] for r in range(3)]
            else:
                # choose any o off the line for the frame, image of line points independent of o up to line-fixing maps
                L = self.lineset[self.join[(a, b)]]
                o = next(x for x in range(self.N) if x not in L)
                P = self.pts; F = self.F
                m = [[P[a][r], P[b][r], P[o][r]] for r in range(3)]
                mi = self._inv3(m)
                lam = [F.add[F.add[F.mul[mi[r][0]][P[c][0]]][F.mul[mi[r][1]][P[c][1]]]][F.mul[mi[r][2]][P[c][2]]] for r in range(3)]
                g = [[F.mul[F.inv[lam[r]]][mi[r][k]] for k in range(3)] if r < 2 else mi[2][:] for r in range(3)]
            img = tuple(sorted(self._apply(g, x) for x in W))
            if best is None or img < best: best = img
        return ('d', len(off)) + best

def sanity(q):
    P = Plane(q)
    assert all(len(L) == q + 1 for L in P.lines)
    import random
    random.seed(1)
    # canon invariance under random projectivities
    for _ in range(30):
        W = random.sample(range(P.N), random.randint(3, 7))
        while True:
            g = [[random.randrange(q) for _ in range(3)] for _ in range(3)]
            if P._det(g): break
        W2 = [P._apply(g, x) for x in W]
        assert P.canon(W) == P.canon(W2), (W, W2)
    # degenerate collinear case
    L = P.lines[0]
    for _ in range(10):
        W = random.sample(L, min(len(L), 5)) + [x for x in range(P.N) if x not in P.lineset[0]][:1]
        g = [[random.randrange(q) for _ in range(3)] for _ in range(3)]
        if not P._det(g): continue
        assert P.canon(W) == P.canon([P._apply(g, x) for x in W])
    return True

if __name__ == '__main__':
    for q in (3, 4, 5, 7, 8, 9):
        print(q, sanity(q))
