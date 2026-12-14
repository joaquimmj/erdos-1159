# Two-pencil (Moebius) dictionary for point sets of PG(2,q), and the Steiner extension
# to all of PGL(2,q) (conics through A and B).  Works for prime q and q = 9, 27.
# pg.py is copied unchanged from the wave-30 closure folder (same encodings).
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pg import PG, read_coords

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')


class Frame:
    """Fix A, B not in S and a reference line l0 not through A, B.
    Pencil(A) and pencil(B) are both identified with the points of l0, and l0 is
    parametrised as P^1(F_q) by t -> U + t V (t in F_q), infinity -> V, where
    V = O := AB cap l0.  So O is the point at infinity of both pencils."""

    def __init__(self, G, A, B, l0, U):
        self.G, self.A, self.B, self.l0 = G, A, B, l0
        F = G.F; q = G.q
        AB = G.join(A, B)
        O = G.meet(AB, l0); self.O, self.AB = O, AB
        Uv, Vv = G.P[U], G.P[O]
        pts = []
        for t in range(q):
            v = tuple(int(F.add[Uv[i], F.mul[t, Vv[i]]]) for i in range(3))
            pts.append(G.idx[G.normalize(v)])
        pts.append(O)                      # index q = infinity
        self.pts = np.array(pts)           # P^1 coordinate -> point of l0
        assert len(set(pts)) == q + 1 and all(G.I[l0, p] for p in pts)
        self.lA = np.array([G.join(A, x) for x in pts])   # line A x
        self.lB = np.array([G.join(B, x) for x in pts])
        # meet table: X[s, t] = point (A x_s) cap (B x_t); undefined (-1) at (inf, inf)
        X = -np.ones((q + 1, q + 1), int)
        for s in range(q + 1):
            for t in range(q + 1):
                if s == q and t == q:
                    continue
                X[s, t] = G.meet(self.lA[s], self.lB[t])
        self.X = X

    def matrix(self, S):
        q = self.G.q
        ind = np.zeros(self.G.N, bool); ind[list(S)] = True
        M = np.zeros((q + 1, q + 1), int)
        m = self.X >= 0
        M[m] = ind[self.X[m]]
        return M


# ---- PGL(2,q) as normalised 2x2 matrices over GF(q) (table arithmetic) ----
class PGL2:
    def __init__(self, F):
        self.F = F; q = self.q = F.q
        els = []
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    for d in range(q):
                        det = F.add[F.mul[a, d], F.neg[F.mul[b, c]]]
                        if det == 0:
                            continue
                        # normalised: first nonzero of (a,b,c,d) equals 1
                        first = a if a else (b if b else c)
                        if first != 1:
                            continue
                        els.append((a, b, c, d))
        self.E = np.array(els)
        assert len(els) == q ** 3 - q, (len(els), q)
        self.code = {tuple(e): i for i, e in enumerate(els)}

    def norm_codes(self, a, b, c, d):
        F = self.F; q = self.q
        first = np.where(a != 0, a, np.where(b != 0, b, c))
        iv = F.inv[first]
        a, b, c, d = F.mul[iv, a], F.mul[iv, b], F.mul[iv, c], F.mul[iv, d]
        return ((a * q + b) * q + c) * q + d

    def build_index(self):
        q = self.q; E = self.E
        key = ((E[:, 0] * q + E[:, 1]) * q + E[:, 2]) * q + E[:, 3]
        self.lut = -np.ones(q ** 4, int); self.lut[key] = np.arange(len(E))

    def mul(self, i, j):
        """elementwise product of element-index arrays i, j"""
        F = self.F; E = self.E
        a1, b1, c1, d1 = E[i].T; a2, b2, c2, d2 = E[j].T
        a = F.add[F.mul[a1, a2], F.mul[b1, c2]]
        b = F.add[F.mul[a1, b2], F.mul[b1, d2]]
        c = F.add[F.mul[c1, a2], F.mul[d1, c2]]
        d = F.add[F.mul[c1, b2], F.mul[d1, d2]]
        return self.lut[self.norm_codes(a, b, c, d)]

    def inv(self, i):
        F = self.F; a, b, c, d = self.E[i].T
        return self.lut[self.norm_codes(d, F.neg[b], F.neg[c], a)]

    def act(self):
        """table T[g, x] = g(x) for x in P^1 = {0..q-1, q=inf}; g(t) = (a t + b)/(c t + d)"""
        F = self.F; q = self.q; E = self.E
        T = np.zeros((len(E), q + 1), int)
        a, b, c, d = E.T
        for t in range(q):
            num = F.add[F.mul[a, t], b]; den = F.add[F.mul[c, t], d]
            T[:, t] = np.where(den == 0, q, F.mul[num, F.inv[den]])
        T[:, q] = np.where(c == 0, q, F.mul[a, F.inv[np.where(c == 0, 1, c)]])
        return T


def load_set(name):
    """returns (q, S as point indices of PG(q))"""
    if name.startswith('baer9'):
        G = PG(9)
        S = [i for i, v in enumerate(G.P) if all(c < 3 for c in v)]
        return 9, G, S
    if name.startswith('q9_'):
        k = int(name[3:]); G = PG(9)
        return 9, G, json.load(open(os.path.join(DATA, 'sets_q9.json')))[k]
    if name == 'q27':
        G = PG(27)
        return 27, G, json.load(open(os.path.join(DATA, 'sets_q27.json')))[0]
    files = {7: 'q7_cap4.txt', 11: 'q11_cap4.txt', 13: 'q13_cap5.txt', 17: 'q17_cap5.txt',
             19: 'q19_cap5.txt', 37: 'cap5_PG2_37_coords.txt', 47: 'PG2_47_cap6_129pts.txt'}
    q = int(name[1:]); G = PG(q)
    return q, G, read_coords(os.path.join(DATA, files[q]), G)


def random_frame(G, S, rng):
    inS = np.zeros(G.N, bool); inS[list(S)] = True
    out = np.nonzero(~inS)[0]
    while True:
        A, B = rng.choice(out, 2, replace=False)
        AB = G.join(A, B)
        cand = [l for l in range(G.N) if not G.I[l, A] and not G.I[l, B]]
        l0 = cand[rng.integers(len(cand))]
        O = G.meet(AB, l0)
        U = [p for p in G.Lpts[l0] if p != O][rng.integers(G.q)]
        return Frame(G, int(A), int(B), int(l0), int(U))
