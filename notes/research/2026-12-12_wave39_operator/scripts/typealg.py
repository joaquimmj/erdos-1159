"""Incidence-type coherent algebra for the synchronous (1..C) game on PG(2,q).

Index set: line events X = (L, a), a subset of L with 1 <= |a| <= C.
Types of ordered pairs (X, Z):
  ('s', ka, kc, ki)        same line, |a|=ka, |c|=kc, |a & c| = ki
  ('d', ka, kc, fa, fc)    different lines meeting at O, fa = [O in a], fc = [O in c]
structure constants p[i][j][k] = #{Z : type(X,Z)=i, type(Z,Y)=j} for (X,Y) of type k.
"""
import itertools, random
from math import comb
import numpy as np
from plane import Plane

def C_(n, k):
    return comb(n, k) if 0 <= k <= n else 0

def types_list(q, C):
    T = []
    for ka in range(1, C + 1):
        for kc in range(1, C + 1):
            for ki in range(0, min(ka, kc) + 1):
                if ka + kc - ki <= q + 1:
                    T.append(('s', ka, kc, ki))
    for ka in range(1, C + 1):
        for kc in range(1, C + 1):
            for fa in (0, 1):
                for fc in (0, 1):
                    if ka - fa <= q and kc - fc <= q:
                        T.append(('d', ka, kc, fa, fc))
    return T

def transpose(t):
    if t[0] == 's':
        return ('s', t[2], t[1], t[3])
    return ('d', t[2], t[1], t[4], t[3])

class TypeAlgebra:
    def __init__(self, q, C, seed=0, plane=None):
        self.q, self.C = q, C
        self.P = plane or Plane(q)
        self.T = types_list(q, C)
        self.idx = {t: i for i, t in enumerate(self.T)}
        self.rng = random.Random(seed)

    def rep(self, t):
        """random representative pair (X, Y) of type t; X=(L, frozenset a)."""
        P, rng = self.P, self.rng
        L = rng.randrange(P.N)
        pts = list(P.lines[L])
        if t[0] == 's':
            _, ka, kc, ki = t
            sh = pts[:]; rng.shuffle(sh)
            a = sh[:ka]
            c = a[:ki] + sh[ka:ka + kc - ki]
            return (L, frozenset(a)), (L, frozenset(c))
        _, ka, kc, fa, fc = t
        while True:
            M = rng.randrange(P.N)
            if M != L: break
        O = P.meetpt(L, M)
        La = [x for x in pts if x != O]; rng.shuffle(La)
        Mb = [x for x in P.lines[M] if x != O]; rng.shuffle(Mb)
        a = ([O] if fa else []) + La[:ka - fa]
        c = ([O] if fc else []) + Mb[:kc - fc]
        return (L, frozenset(a)), (M, frozenset(c))

    def type_of(self, X, Z):
        (L, a), (N, c) = X, Z
        if L == N:
            return ('s', len(a), len(c), len(a & c))
        O = self.P.meetpt(L, N)
        return ('d', len(a), len(c), int(O in a), int(O in c))

    def count_row(self, X, Y):
        """dict (i,j) -> count of Z with type(X,Z)=i, type(Z,Y)=j."""
        P, q, C = self.P, self.q, self.C
        (L, a), (M, b) = X, Y
        out = {}
        for N in range(P.N):
            line = set(P.lines[N].tolist())
            SA = a if N == L else {P.meetpt(L, N)}
            SB = b if N == M else {P.meetpt(M, N)}
            SA = set(SA); SB = set(SB)
            n11 = len(SA & SB); n10 = len(SA - SB); n01 = len(SB - SA); n00 = q + 1 - n11 - n10 - n01
            for c11 in range(min(n11, C) + 1):
                for c10 in range(min(n10, C - c11) + 1):
                    for c01 in range(min(n01, C - c11 - c10) + 1):
                        for c00 in range(min(n00, C - c11 - c10 - c01) + 1):
                            k = c11 + c10 + c01 + c00
                            if k == 0: continue
                            cnt = C_(n11, c11) * C_(n10, c10) * C_(n01, c01) * C_(n00, c00)
                            if cnt == 0: continue
                            ia = c11 + c10; ib = c11 + c01
                            if N == L:
                                ti = ('s', len(a), k, ia)
                            else:
                                ti = ('d', len(a), k, int(len(SA & a) > 0), ia)
                            if N == M:
                                tj = ('s', k, len(b), ib)
                            else:
                                tj = ('d', k, len(b), ib, int(len(SB & b) > 0))
                            key = (self.idx[ti], self.idx[tj])
                            out[key] = out.get(key, 0) + cnt
        return out

    def structure(self, check=0):
        R = len(self.T)
        p = np.zeros((R, R, R))
        for k, t in enumerate(self.T):
            X, Y = self.rep(t)
            assert self.type_of(X, Y) == t, (t, self.type_of(X, Y))
            row = self.count_row(X, Y)
            for (i, j), v in row.items():
                p[i, j, k] = v
            for _ in range(check):
                X2, Y2 = self.rep(t)
                row2 = self.count_row(X2, Y2)
                assert row2 == row, ("not coherent", t)
        self.p = p
        # fibre sizes and valencies
        q, C = self.q, self.C
        self.fib = {k: self.P.N * C_(q + 1, k) for k in range(1, C + 1)}
        val = np.zeros(R)
        for t, i in self.idx.items():
            ka = t[1]
            diag = self.idx[('s', ka, ka, ka)]
            val[i] = p[i, self.idx[transpose(t)], diag]
        self.val = val
        self.D = np.array([self.fib[t[1]] * val[i] for i, t in enumerate(self.T)])
        return p

    def left_reg(self, m):
        # L[k, j] = sum_i m_i p[i, j, k]
        return np.einsum('i,ijk->kj', m, self.p)

    def sym_left(self, m):
        Lm = self.left_reg(m)
        d = np.sqrt(self.D)
        return (d[:, None] * Lm) / d[None, :]

if __name__ == '__main__':
    import sys
    q, C = int(sys.argv[1]), int(sys.argv[2])
    A = TypeAlgebra(q, C)
    A.structure(check=2)
    R = len(A.T)
    print('q', q, 'C', C, 'types', R, 'coherence check passed (2 extra random reps per type)')
    m = np.random.rand(R)
    # make m "symmetric" (m_t = m_{t^T})
    for t, i in A.idx.items():
        m[A.idx[transpose(t)]] = m[i]
    S = A.sym_left(m)
    print('symmetry defect of D^1/2 L D^-1/2:', np.abs(S - S.T).max() / np.abs(S).max())

def right_sym(A, m):
    Rm = np.einsum('j,ijk->ki', m, A.p)   # R[k,i] = sum_j m_j p[i,j,k]
    d = np.sqrt(A.D)
    return (d[:, None] * Rm) / d[None, :]

def blocks(A, seed=7, tol=1e-6):
    """Orthonormal bases Q_g (R x m_g) such that M >= 0  <=>  Q_g^T Lsym(M) Q_g >= 0 for all g."""
    rng = np.random.default_rng(seed)
    R = len(A.T)
    m = rng.standard_normal(R)
    for t, i in A.idx.items():
        m[A.idx[transpose(t)]] = m[i]
    S = right_sym(A, m); S = (S + S.T) / 2
    ev, V = np.linalg.eigh(S)
    groups, cur = [], [0]
    for i in range(1, R):
        if abs(ev[i] - ev[cur[-1]]) < tol * max(1, abs(ev[i])):
            cur.append(i)
        else:
            groups.append(cur); cur = [i]
    groups.append(cur)
    return [V[:, g] for g in groups]
