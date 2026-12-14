"""Load statistics of a (1..C)-set S in PG(2,q) relevant to the dual set U = {lines of load >= 2}.
Works for primes via integer arithmetic (chunked) and for q = 3^r etc. via plane.PG2."""
import math, numpy as np
from scipy.optimize import linprog

def all_triples(q):
    return [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]

class Incidence:
    """prime q: on-the-fly; otherwise dense from plane.PG2"""
    def __init__(self, q):
        self.q = q
        self.prime = all(q % d for d in range(2, int(q**.5) + 1))
        if self.prime:
            self.T = np.array(all_triples(q), dtype=np.int64); self.N = len(self.T)
        else:
            import plane
            self.P = plane.PG2(q); self.N = self.P.N
    def index_of(self, v):
        if self.prime:
            q = self.q; v = [c % q for c in v]
            for k in (2, 1, 0):
                if v[k]:
                    iv = pow(v[k], q - 2, q); w = tuple(c * iv % q for c in v); break
            return all_triples_index(q)[w]
        return self.P.index(v)
    def block(self, line_idx, point_idx):
        """bool matrix [len(line_idx), len(point_idx)]"""
        if self.prime:
            L = self.T[line_idx]; P = self.T[point_idx]
            return (L @ P.T) % self.q == 0
        return self.P.inc[np.ix_(line_idx, point_idx)]

_tidx = {}
def all_triples_index(q):
    if q not in _tidx: _tidx[q] = {t: i for i, t in enumerate(all_triples(q))}
    return _tidx[q]

def lp_range(q, s, C):
    """min/max of |U| = sum_{i>=2} t_i over real t >= 0 (loads 1..C) with the three moment equations."""
    N = q * q + q + 1
    A = [[1] * C, [i for i in range(1, C + 1)], [i * (i - 1) // 2 for i in range(1, C + 1)]]
    b = [N, s * (q + 1), s * (s - 1) // 2]
    c = [0] + [1] * (C - 1)
    lo = linprog(c, A_eq=A, b_eq=b, bounds=[(0, None)] * C, method='highs')
    hi = linprog([-x for x in c], A_eq=A, b_eq=b, bounds=[(0, None)] * C, method='highs')
    return (lo.fun if lo.status == 0 else None, -hi.fun if hi.status == 0 else None)

def analyse(I, S, name=""):
    q = I.q; N = I.N; S = sorted(set(S)); s = len(S); Sset = set(S)
    allL = np.arange(N)
    M = I.block(allL, np.array(S))            # lines x S
    x = M.sum(1)
    C = int(x.max()); assert x.min() >= 1, f"{name}: not blocking"
    t = {i: int((x == i).sum()) for i in range(1, C + 1)}
    T = s - q - 1
    Uidx = np.nonzero(x >= 2)[0]; U = len(Uidx)
    # per point of S
    nS = M[Uidx].sum(0)                        # U-lines through P in S
    tau = (q + 1) - nS
    xs = x[:, None] * M                        # loads of lines through each P
    eP = ((C - x[:, None]) * (M & (x[:, None] >= 2))).sum(0)
    # per point off S: number of U-lines through Q
    off = np.array([i for i in range(N) if i not in Sset])
    nQ = np.zeros(len(off), dtype=np.int64); eQ = np.zeros(len(off), dtype=np.int64)
    w = (C - x[Uidx])
    for a in range(0, len(off), 1500):
        B = I.block(Uidx, off[a:a + 1500])
        nQ[a:a + 1500] = B.sum(0); eQ[a:a + 1500] = (w[:, None] * B).sum(0)
    tmin = math.ceil(T / (C - 1))
    lo, hi = lp_range(q, s, C)
    res = dict(name=name, q=q, C=C, s=s, T=T, t=t, U=U, U_lp=(round(lo, 2), round(hi, 2)),
               prop41=round(s * (s - 1) / (C * (C - 1)), 1), tfold=tmin,
               ball=(round(min((tmin + .5) * (q + 1), (tmin + 1) * q), 1) if (I.prime and q > 3 and 2 <= tmin < q) else None),
               tplus1_q=(tmin + 1) * q,
               tau=(int(tau.min()), round(float(tau.mean()), 2), int(tau.max())),
               tau0=int((tau == 0).sum()),
               eP=(int(eP.min()), round(float(eP.mean()), 2), int(eP.max())),
               nQ=(int(nQ.min()), round(float(nQ.mean()), 2), int(nQ.max())),
               nQ_at_min=round(float((nQ == tmin).mean()), 3),
               eQ=(int(eQ.min()), round(float(eQ.mean()), 2), int(eQ.max())),
               Z_ge_q=int((nQ >= q).sum() + (nS >= q).sum()),
               dual_dirs_all_determined=bool(U - max(nQ.max(), nS.max()) > q))
    if C == 4:
        F = 2 * s * (q + 1) - s * (s - 1) // 2 - 2 * N
        D = s * (s - 1) // 2 - (s * (q + 1) - N)
        res.update(F=F, D=D, pin_ok=(t.get(2, 0) + t.get(3, 0) == F and U == F + t.get(4, 0)),
                   U_interval=(F + (D - F) / 3, F + D / 3))
    return res
