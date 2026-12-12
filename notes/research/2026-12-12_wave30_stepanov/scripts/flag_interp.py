# Flag interpolation invariant e*(S) (memo Section 4).
# For a point set S in PG(2,q), a cap C and e >= 0, let V_{C,e}(S) be the space of bihomogeneous forms
# G(P,X) of bidegree (C,e), taken modulo (P.X), such that G(P,X) = 0 for every P in S and every X on the
# dual line l_P = {X : P.X = 0}.  Normal-form basis mod (P.X): monomials P^a X^b with not(a1>=1 and b1>=1);
# its size is h0(C,e) = (C+1)(e+1)(C+e+2)/2.  Conditions: for each P in S, e+1 distinct rational X on l_P
# (a binary form of degree e vanishing at e+1 points of P^1 is zero; needs e <= q).
# rank r(C,e) of the condition matrix;  dim V = h0 - r;  generic expectation r = min(h0, |S|(e+1)).
# speciality sigma = min(h0, |S|(e+1)) - r  (>= 0).   e*(S) = min{e : dim V > 0}.
import sys, itertools, random, json
import numpy as np
from ff import Field, rank, PG, normalize

def monos(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]

def basis(C, e):
    return [(a, b) for a in monos(C) for b in monos(e) if not (a[0] >= 1 and b[0] >= 1)]

def h0(C, e): return (C + 1) * (e + 1) * (C + e + 2) // 2

class Interp:
    def __init__(self, q):
        self.q = q; self.G = PG(q); self.Fd = Field(q); F = self.G.F
        # power table
        self.POW = [[1] * (q + 2) for _ in range(q)]
        for x in range(q):
            for k in range(1, q + 2): self.POW[x][k] = F.mul[self.POW[x][k - 1]][x]
    def mono_val(self, v, a):
        F = self.G.F; P = self.POW
        return F.mul[F.mul[P[v[0]][a[0]]][P[v[1]][a[1]]]][P[v[2]][a[2]]]
    def matrix(self, S, C, e, rng=None):
        G = self.G; F = G.F; B = basis(C, e)
        rows = []
        for Pi in S:
            P = G.P[Pi]
            Xs = G.L[Pi]          # lines are indexed by dual coords = point coords; G.L[i] = points X with P_i . X = 0
            Xs = list(Xs)
            if rng: rng.shuffle(Xs)
            Xs = Xs[:e + 1]
            assert len(Xs) == e + 1
            pa = {}
            for Xi in Xs:
                X = G.P[Xi]; row = []
                for (a, b) in B:
                    if a not in pa: pa[a] = self.mono_val(P, a)
                    row.append(F.mul[pa[a]][self.mono_val(X, b)])
                rows.append(row)
        return rows
    def stats(self, S, C, e):
        M = self.matrix(S, C, e)
        r = rank(self.Fd, M); H = h0(C, e); s = len(S)
        return dict(e=e, h0=H, conds=s * (e + 1), rank=r, dimV=H - r, sigma=min(H, s * (e + 1)) - r)
    def estar(self, S, C, emax=None, verbose=False):
        s = len(S); out = []
        e = 0
        e0 = generic_e0(s, C)
        emax = emax if emax is not None else e0
        while e <= emax:
            st = self.stats(S, C, e); out.append(st)
            if verbose: print(st, flush=True)
            if st['dimV'] > 0: return e, e0, out
            e += 1
        return None, e0, out

def generic_e0(s, C):
    e = 0
    while h0(C, e) <= s * (e + 1): e += 1
    return e

if __name__ == '__main__':
    q = int(sys.argv[1]); C = int(sys.argv[2])
    I = Interp(q)
    S = json.loads(sys.argv[3])
    print(I.estar(S, C, verbose=True))

def estar_fast(I, S, C):
    """e*(S) by monotonicity (G in V_e => X_1 G in V_{e+1}): test e0-1 first, then binary search below."""
    s = len(S); e0 = generic_e0(s, C)
    rec = {}
    def dimV(e):
        if e not in rec: rec[e] = I.stats(S, C, e)
        return rec[e]['dimV']
    if e0 == 0 or dimV(e0 - 1) == 0:
        hi = e0
        if dimV(e0) == 0:   # sub-generic (should not happen: dimV >= h0 - s(e+1) > 0)
            hi = None
        return hi, e0, rec
    lo, hi = -1, e0 - 1     # dimV(lo)=0 (virtual), dimV(hi)>0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if dimV(mid) > 0: hi = mid
        else: lo = mid
    return hi, e0, rec
