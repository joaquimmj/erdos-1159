"""Small finite fields, PG(2,q), frames, projectivities, invariants.  q in {p prime} or 9 (= F3[i], i^2=-1)."""
import itertools, numpy as np

class GF:
    def __init__(self, q):
        self.q = q
        if q == 9:
            p = 3; self.p = 3
            def enc(a, b): return a % 3 + 3 * (b % 3)
            def dec(x): return x % 3, x // 3
            A = np.zeros((9, 9), int); M = np.zeros((9, 9), int)
            for x in range(9):
                for y in range(9):
                    a, b = dec(x); c, d = dec(y)
                    A[x, y] = enc(a + c, b + d)
                    M[x, y] = enc(a * c - b * d, a * d + b * c)
            self.add, self.mul = A, M
            self.frob = np.array([M[M[x, x], x] for x in range(9)])  # x -> x^3
        else:
            self.p = q
            r = np.arange(q)
            self.add = (r[:, None] + r[None, :]) % q
            self.mul = (r[:, None] * r[None, :]) % q
            self.frob = None
        self.neg = np.array([int(np.where(self.add[x] == 0)[0][0]) for x in range(q)])
        self.inv = np.zeros(q, int)
        for x in range(1, q):
            self.inv[x] = int(np.where(self.mul[x] == 1)[0][0])
        self.sub = self.add[:, self.neg]  # sub[x,y] = x + (-y)

class Plane:
    def __init__(self, q):
        self.F = F = GF(q); self.q = q
        pts = []
        for v in itertools.product(range(q), repeat=3):
            if any(v):
                lead = next(x for x in v if x)
                if lead == 1: pts.append(v)
        pts.sort()
        self.pts = np.array(pts)
        self.N = len(pts)
        # normalisation lookup for all q^3 vectors
        self.nidx = -np.ones(q ** 3, int)
        for v in itertools.product(range(q), repeat=3):
            if any(v):
                lead = next(x for x in v if x)
                il = F.inv[lead]
                w = tuple(F.mul[il, x] for x in v)
                self.nidx[v[0] * q * q + v[1] * q + v[2]] = pts.index(w) if False else -2
        idx = {P: i for i, P in enumerate(pts)}
        for v in itertools.product(range(q), repeat=3):
            if any(v):
                lead = next(x for x in v if x)
                il = F.inv[lead]
                w = tuple(int(F.mul[il, x]) for x in v)
                self.nidx[v[0] * q * q + v[1] * q + v[2]] = idx[w]
        self.idx = idx
        # incidence: line with dual coords pts[l] contains point j iff dot = 0
        P = self.pts
        dot = np.zeros((self.N, self.N), int)
        for k in range(3):
            dot = F.add[dot, F.mul[P[:, None, k], P[None, :, k]]]
        self.inc = (dot == 0)  # inc[l, j]
        self.lines = [np.where(self.inc[l])[0] for l in range(self.N)]
        self.pt_lines = [np.where(self.inc[:, j])[0] for j in range(self.N)]
        # line through two points
        self.join = -np.ones((self.N, self.N), int)
        for l in range(self.N):
            Lp = self.lines[l]
            for a in Lp:
                self.join[a, Lp] = l

    def vec_index(self, V):
        q = self.q
        return self.nidx[V[..., 0] * q * q + V[..., 1] * q + V[..., 2]]

    def loads(self, S):
        x = np.zeros(self.N, int); x[list(S)] = 1
        return self.inc.astype(int) @ x

    def inv3(self, B):
        """inverse of 3x3 matrix over F (list of lists of ints), None if singular"""
        F = self.F; m, a, s = F.mul, F.add, F.sub
        def det2(x, y, z, w): return int(s[m[x, w], m[y, z]])
        C = [[0] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                r = [k for k in range(3) if k != i]; c = [k for k in range(3) if k != j]
                d = det2(B[r[0]][c[0]], B[r[0]][c[1]], B[r[1]][c[0]], B[r[1]][c[1]])
                if (i + j) % 2: d = int(F.neg[d])
                C[i][j] = d
        det = 0
        for j in range(3): det = int(a[det, m[B[0][j], C[0][j]]])
        if det == 0: return None
        di = int(F.inv[det])
        return [[int(m[di, C[j][i]]) for j in range(3)] for i in range(3)]  # adj^T / det

    def apply(self, M, Sarr):
        """apply matrix M (3x3 ints) to points (array of point vectors) -> indices"""
        F = self.F
        V = self.pts[Sarr]
        out = np.zeros_like(V)
        for i in range(3):
            acc = np.zeros(len(V), int)
            for j in range(3):
                acc = F.add[acc, F.mul[M[i][j], V[:, j]]]
            out[:, i] = acc
        return self.vec_index(out)

    def frames(self, S):
        """ordered 4-tuples of S with no three collinear"""
        S = list(S); res = []
        J = self.join
        for a, b, c in itertools.permutations(S, 3):
            if J[a, b] == J[a, c]: continue
            lab, lac, lbc = J[a, b], J[a, c], J[b, c]
            for d in S:
                if d in (a, b, c): continue
                if J[a, d] in (lab, lac) or J[b, d] == lbc: continue
                res.append((a, b, c, d))
        return res

    def to_standard(self, fr):
        """matrix sending a,b,c,d to e1,e2,e3,(1,1,1)"""
        F = self.F
        a, b, c, d = [self.pts[i] for i in fr]
        B = [[int(a[i]), int(b[i]), int(c[i])] for i in range(3)]
        Bi = self.inv3(B)
        lam = [0, 0, 0]
        for i in range(3):
            acc = 0
            for j in range(3): acc = int(F.add[acc, F.mul[Bi[i][j], int(d[j])]])
            lam[i] = acc
        return [[int(F.mul[F.inv[lam[i]], Bi[i][j]]) for j in range(3)] for i in range(3)]

    def std_frame(self):
        return [self.idx[(1, 0, 0)], self.idx[(0, 1, 0)], self.idx[(0, 0, 1)], self.idx[(1, 1, 1)]]

    def frame_images(self, S, frob=True):
        """all distinct images of S under collineations mapping an ordered frame of S to the standard frame.
        Returns (set of frozensets, number of ordered frames, stabiliser order in PGamma L)."""
        S = sorted(S); Sarr = np.array(S)
        frs = self.frames(S)
        imgs = set()
        sets = [Sarr]
        if frob and self.F.frob is not None:
            V = self.F.frob[self.pts[Sarr]]
            sets.append(self.vec_index(V))
        cnt = 0
        for T in sets:
            Tl = list(T)
            pos = {s: k for k, s in enumerate(S)}
            for fr in frs:
                frT = tuple(Tl[pos[x]] for x in fr) if T is not Sarr else fr
                M = self.to_standard(frT)
                imgs.add(frozenset(self.apply(M, T).tolist()))
                cnt += 1
        stab = cnt // len(imgs)
        return imgs, len(frs), stab
