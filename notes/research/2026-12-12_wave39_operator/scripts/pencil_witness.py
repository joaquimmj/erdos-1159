"""Hypergeometric-pencil pseudo-(1,C') witness for the game level-1 relaxation, and an exact
rational check (Galois average of the two conjugate witnesses at s+ and s-).
For a hypothetical set S of type (1,K) and size s: through O in S there are t1=(s-1)/(K-1)
K-lines, through O not in S there are t0=(s-q-1)/(K-1) K-lines; two distinct lines through O
are a uniformly random ordered pair of the pencil."""
import sys
from fractions import Fraction as F
from math import comb
import numpy as np, sympy as sp
from typealg import TypeAlgebra, transpose

def witness_m(A, q, K, s):
    """m vector (type -> value) as sympy expressions in s."""
    N = q * q + q + 1
    t1 = (s - 1) / (K - 1); t0 = (s - q - 1) / (K - 1)
    nK = s * (q + 1) / N  # expected... number of K-lines: from sum k w_k = s(q+1)/N
    # w_K, w_1 from: w_1 + w_K = 1, w_1 + K w_K = s (q+1)/N
    wK = (s * (q + 1) / N - 1) / (K - 1); w1 = 1 - wK
    w = {1: w1, K: wK}
    pin = s / N
    def pair(t):  # ordered pair of distinct pencil lines: probs of (K,K),(K,1),(1,K),(1,1)
        n = q + 1
        return {(K, K): t * (t - 1) / (n * (n - 1)), (K, 1): t * (n - t) / (n * (n - 1)),
                (1, K): (n - t) * t / (n * (n - 1)), (1, 1): (n - t) * (n - t - 1) / (n * (n - 1))}
    J1 = {k: pin * v for k, v in pair(t1).items()}
    J0 = {k: (1 - pin) * v for k, v in pair(t0).items()}
    m = {}
    for t in A.T:
        if t[0] == 's':
            _, ka, kc, ki = t
            m[t] = w.get(ka, 0) / comb(q + 1, ka) if (ka == kc == ki) else 0
        else:
            _, ka, kc, fa, fc = t
            if fa != fc: m[t] = 0
            elif fa == 1: m[t] = J1.get((ka, kc), 0) / (comb(q, ka - 1) * comb(q, kc - 1))
            else: m[t] = J0.get((ka, kc), 0) / (comb(q, ka) * comb(q, kc))
    return m, (w1, wK, t1, t0)

def exact_psd(Mrat):
    """exact PSD test of a symmetric rational matrix (list of lists of Fractions)."""
    M = [row[:] for row in Mrat]; n = len(M); alive = list(range(n))
    while alive:
        piv = max(alive, key=lambda i: M[i][i])
        if M[piv][piv] < 0: return False, 'negative diagonal'
        if M[piv][piv] == 0:
            ok = all(M[i][j] == 0 for i in alive for j in alive)
            return ok, ('zero block ok' if ok else 'zero diagonal with nonzero off-diagonal')
        d = M[piv][piv]; alive.remove(piv)
        r = {j: M[piv][j] for j in alive}
        for i in alive:
            if r[i] == 0: continue
            f = r[i] / d
            Mi = M[i]
            for j in alive:
                if r[j]: Mi[j] -= f * r[j]
    return True, 'full'

if __name__ == '__main__':
    q, K = int(sys.argv[1]), int(sys.argv[2])
    A = TypeAlgebra(q, K); A.structure()
    s = sp.symbols('s')
    disc = sp.Rational((K * q + K + 1) ** 2, 4) - K * (q * q + q + 1)
    roots = [sp.Rational(K * q + K + 1, 2) - sp.sqrt(disc), sp.Rational(K * q + K + 1, 2) + sp.sqrt(disc)]
    msym, aux = witness_m(A, q, K, s)
    R = len(A.T)
    mins = []
    for r0 in roots:
        mv = np.array([float(sp.sympify(msym[t]).subs(s, r0)) for t in A.T])
        S = A.sym_left(mv); S = (S + S.T) / 2
        ev = np.linalg.eigvalsh(S)
        # nonnegativity of J entries
        vals = [float(sp.sympify(x).subs(s, r0)) for x in aux]
        mins.append((float(r0), ev.min(), ev.max(), min(float(sp.sympify(msym[t]).subs(s, r0)) for t in A.T), vals))
    for x in mins: print('s=%.4f  min eig %.3e  max eig %.3e  min entry %.3e  (w1,wK,t1,t0)=%s' % (x[0], x[1], x[2], x[3], np.round(x[4], 4)))
    # exact rational Galois average
    mavg = []
    for t in A.T:
        e = sp.sympify(msym[t])
        v = sp.radsimp(sp.expand((e.subs(s, roots[0]) + e.subs(s, roots[1])) / 2))
        v = sp.Rational(v); mavg.append(F(int(v.p), int(v.q)))
    # L D^{-1}: entry (k,j) = sum_i m_i p[i,j,k] / D_j  (exact: p, D integers)
    P = A.p.astype(np.int64); D = [int(round(x)) for x in A.D]
    LD = [[sum((mavg[i] * int(P[i, j, k]) for i in range(R) if P[i, j, k]), F(0)) / D[j] for j in range(R)] for k in range(R)]
    sym = all(LD[a][b] == LD[b][a] for a in range(R) for b in range(R))
    # exact linear constraints and entrywise nonnegativity of the averaged witness
    mm = dict(zip(A.T, mavg))
    nonneg = all(v >= 0 for v in mavg)
    w = {k: mm[('s', k, k, k)] * comb(q + 1, k) for k in range(1, K + 1)}
    marg = sum(w.values()) == 1
    for ka in range(1, K + 1):
        s1 = sum(mm[('d', ka, kc, 1, 1)] * comb(q, ka - 1) * comb(q, kc - 1) for kc in range(1, K + 1))
        s0 = sum(mm[('d', ka, kc, 0, 0)] * comb(q, ka) * comb(q, kc) for kc in range(1, K + 1))
        marg = marg and s1 == w[ka] * F(ka, q + 1) and s0 == w[ka] * F(q + 1 - ka, q + 1)
    print('exact: entries >= 0: %s, normalisation+marginals: %s, |S| = %s' % (nonneg, marg, sum(k * w[k] for k in w) * F(q * q + q + 1, q + 1)))
    ok, how = exact_psd(LD)
    print('Galois-average witness (s=%s): exact symmetric %s, exact PSD %s (%s)' % (sp.Rational(K * q + K + 1, 2), sym, ok, how))
