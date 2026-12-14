"""GF(q) arithmetic and PG(2,q) incidence, with the same element encoding as src/ls.c
(base-p digit vectors of polynomials modulo the first primitive polynomial found in the
same search order), so that ls output files can be read directly."""
import numpy as np

def field(q):
    P = 2
    while q % P: P += 1
    E = 0; x = q
    while x > 1: x //= P; E += 1
    ad = np.zeros((q, q), dtype=np.int64)
    for a in range(q):
        for b in range(q):
            r, m, x, y = 0, 1, a, b
            while x or y:
                r += ((x % P + y % P) % P) * m; x //= P; y //= P; m *= P
            ad[a, b] = r
    for c in range(q):
        dg = [(c // P**i) % P for i in range(E)]
        cur = [0] * E; cur[0] = 1
        seen = set(); pw = []; ok = True
        for k in range(q - 1):
            v = sum(cur[i] * P**i for i in range(E))
            if v in seen or v == 0: ok = False; break
            seen.add(v); pw.append(v)
            top = cur[E - 1]
            nxt = [0] + cur[:E - 1]
            cur = [((nxt[i] - top * dg[i]) % P + P) % P for i in range(E)]
        if not ok: continue
        lg = {pw[k]: k for k in range(q - 1)}
        mu = np.zeros((q, q), dtype=np.int64)
        for a in range(1, q):
            for b in range(1, q):
                mu[a, b] = pw[(lg[a] + lg[b]) % (q - 1)]
        neg = np.array([int(np.where(ad[a] == 0)[0][0]) for a in range(q)])
        inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q): inv[a] = int(np.where(mu[a] == 1)[0][0])
        return dict(q=q, p=P, e=E, ad=ad, mu=mu, neg=neg, inv=inv, pw=pw, lg=lg)
    raise ValueError

class Plane:
    def __init__(self, q):
        self.F = F = field(q); self.q = q
        pts = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
        self.pts = np.array(pts, dtype=np.int64)
        self.N = len(pts)
        self.idx = {}
        # index every nonzero vector to its point
        for j, (a, b, c) in enumerate(pts):
            for l in range(1, q):
                self.idx[(F['mu'][l, a], F['mu'][l, b], F['mu'][l, c])] = j
        # code array for vectorised lookup
        self.code = -np.ones(q ** 3, dtype=np.int64)
        for (a, b, c), j in self.idx.items(): self.code[(a * q + b) * q + c] = j
        # incidence: line L (dual coords = pts[L]) contains point j iff dot == 0
        D = self.dot(self.pts[:, None, :], self.pts[None, :, :])
        self.inc = (D == 0)          # inc[L, j]
        self.lines_of_pt = [np.where(self.inc[:, j])[0] for j in range(self.N)]
        self.pts_of_line = [np.where(self.inc[L])[0] for L in range(self.N)]

    def add(self, x, y): return self.F['ad'][x, y]
    def mul(self, x, y): return self.F['mu'][x, y]
    def dot(self, u, v):
        ad, mu = self.F['ad'], self.F['mu']
        return ad[ad[mu[u[..., 0], v[..., 0]], mu[u[..., 1], v[..., 1]]], mu[u[..., 2], v[..., 2]]]
    def apply(self, M, vecs):
        """M: (...,3,3) matrices, vecs: (n,3) -> (...,n,3) images (row convention: out_i = sum_j M_ij v_j)."""
        ad, mu = self.F['ad'], self.F['mu']
        out = []
        for i in range(3):
            acc = mu[M[..., i, 0][..., None], vecs[:, 0]]
            for j in (1, 2):
                acc = ad[acc, mu[M[..., i, j][..., None], vecs[:, j]]]
            out.append(acc)
        return np.stack(out, axis=-1)
    def ptid(self, v):
        q = self.q
        return self.code[(v[..., 0] * q + v[..., 1]) * q + v[..., 2]]
    def loads(self, S):
        x = np.zeros(self.N, bool); x[list(S)] = True
        return self.inc[:, x].sum(1)

def read_set(path, P):
    S = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'): continue
        a, b, c = map(int, line.split()[:3])
        S.append(P.idx[(a % P.q, b % P.q, c % P.q)] if P.F['e'] == 1 else P.idx[(a, b, c)])
    return sorted(set(S))
