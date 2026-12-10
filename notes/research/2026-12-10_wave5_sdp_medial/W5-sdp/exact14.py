"""Exact verification (arithmetic in Q(sqrt(Dd))) that the pseudo-(1,4)-set moment vector satisfies the
relaxation R = {M2 >= 0, pair-anchored localizers >= 0 (4 sign patterns), line-local, point+line local, SA on all
types used}.  PSD tested on the exact rational regular *-representation Q(c)[k,j] = sum_i c_i p_ij^k / |R_j|."""
import sys, math, itertools
from fractions import Fraction as Fr
from sdp3 import Model
from orbits import orbit_size
from permalg import PermAlgebra

class QD:
    D = None
    __slots__ = ('a', 'b')
    def __init__(self, a, b=0):
        self.a = Fr(a); self.b = Fr(b)
    def __add__(s, o):
        o = o if isinstance(o, QD) else QD(o); return QD(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return QD(-s.a, -s.b)
    def __sub__(s, o): return s + (-(o if isinstance(o, QD) else QD(o)))
    def __rsub__(s, o): return QD(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, QD) else QD(o)
        return QD(s.a * o.a + s.b * o.b * QD.D, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def inv(s):
        n = s.a * s.a - s.b * s.b * QD.D
        return QD(s.a / n, -s.b / n)
    def __truediv__(s, o):
        o = o if isinstance(o, QD) else QD(o); return s * o.inv()
    def __rtruediv__(s, o): return QD(o) * s.inv()
    def sign(s):
        a, b = s.a, s.b
        if b == 0: return (a > 0) - (a < 0)
        if a == 0: return (b > 0) - (b < 0)
        if a > 0 and b > 0: return 1
        if a < 0 and b < 0: return -1
        # opposite signs: compare a^2 with b^2 D
        x = a * a - b * b * QD.D
        if x == 0: return 0
        return (1 if a > 0 else -1) if x > 0 else (1 if b > 0 else -1)
    def __float__(s): return float(s.a) + float(s.b) * math.sqrt(QD.D)
    def iszero(s): return s.a == 0 and s.b == 0

def psd_exact(M):
    """M: list of lists of QD, symmetric. Exact PSD test by pivoted LDL. returns (bool, rank)"""
    n = len(M)
    A = [row[:] for row in M]
    idx = list(range(n))
    rank = 0
    while idx:
        # find positive diagonal
        piv = None
        for i in idx:
            sg = A[i][i].sign()
            if sg < 0: return False, rank
            if sg > 0 and piv is None: piv = i
        if piv is None:
            # all diagonals zero: all entries must be zero
            for i in idx:
                for j in idx:
                    if not A[i][j].iszero(): return False, rank
            return True, rank
        rank += 1
        d = A[piv][piv]
        rest = [i for i in idx if i != piv]
        for i in rest:
            if A[i][piv].iszero(): continue
            f = A[i][piv] / d
            for j in rest:
                if not A[piv][j].iszero():
                    A[i][j] = A[i][j] - f * A[piv][j]
        idx = rest
    return True, rank

def pseudo_moments_exact(m, s):
    q, N = m.p, m.N
    t4 = s * (s - 1) / 12
    L0 = sorted(m.pl.lines[0])
    cls = {}
    for C in itertools.combinations(L0, 4):
        k = m.cn(C); cls[k] = cls.get(k, 0) + 1
    tot4 = sum(cls.values())
    y = {}
    y[m.cn([])] = QD(1)
    for k, T in list(m.types.items()):
        n = len(T)
        if k in y: continue
        if n == 1: num = s
        elif n == 2: num = s * (s - 1) / 2
        elif k == (3, 'c'): num = 4 * t4
        elif k == (3, 't'): num = s * (s - 1) * (s - 4) / 6
        elif n == 4 and k[0] == 'L' and k[2] is False:
            num = t4 * Fr(cls[k], tot4)
        elif n == 4 and k[0] == 'L' and k[2] is True:
            num = 4 * t4 * (s - 4)
        elif n == 4 and k[0] == 'F':
            num = s * (s - 1) * (s - 4) * (s - 9) / 24
        elif n == 5 and k[0] == 'L' and k[2] is True:
            # 4 collinear (class) + 1 off: find class of the collinear part
            Tl = sorted(T)
            col = None
            for extra in Tl:
                rest = [x for x in Tl if x != extra]
                if all(m.pl.det3(rest[0], rest[1], x) == 0 for x in rest[2:]): col = rest
            kc = m.cn(col)
            num = t4 * Fr(cls[kc], tot4) * (s - 4)
        else:
            raise NotImplementedError(k)
        y[k] = QD(num) / orbit_size(m, T) if not isinstance(num, QD) else num / orbit_size(m, T)
    return y

def check(p, verbose=True):
    q = p
    QD.D = 24 * q + 9
    assert math.isqrt(QD.D) ** 2 != QD.D
    m = Model(p, pair_anchor=True, triple_anchor=False, line_point=True, verbose=False)
    results = []
    for sgn in (-1, 1):
        s = QD(Fr(4 * q + 5, 2), Fr(sgn, 2))
        y = pseudo_moments_exact(m, s)
        val = lambda e: sum((QD(c) * y[k] for k, c in e.items()), QD(0))
        ok_lin = all(val(e).sign() >= 0 for e in m.lin_ge if e)
        ok_eq = all(val(e).iszero() for e in m.lin_eq if e)
        ok_nonneg = all(v.sign() >= 0 for v in y.values())
        psd_res = []
        # rebuild exact algebra data: M2 from m.L2, pair from PermAlgebra
        algs = [('M2', m.L2.P, m.L2.sizes, m.psd[0][1])]
        for name, ents, Ls, Us in m.psd[1:]:
            algs.append((name, m._pairalg.P, m._pairalg.sizes, ents))
        for name, P, sizes, ents in algs:
            d = P.shape[0]
            c = [val(e) for e in ents]
            Qm = [[sum((c[i] * int(P[i, j, k]) for i in range(d) if P[i, j, k]), QD(0)) / int(sizes[j])
                   for j in range(d)] for k in range(d)]
            sym = all((Qm[k][j] - Qm[j][k]).iszero() for k in range(d) for j in range(d))
            ok, rk = psd_exact(Qm)
            psd_res.append((name, sym, ok, rk, d))
        res = dict(q=q, s=float(s), lin=ok_lin, eq=ok_eq, nonneg=ok_nonneg, psd=psd_res)
        results.append(res)
        if verbose: print(res, flush=True)
    return results

if __name__ == '__main__':
    for p in map(int, sys.argv[1:]): check(p)
