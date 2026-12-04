"""Checks of Lemma Gamma and Lemma Delta_k (statements and proofs: EXTENSIONS.md) on a real set (file) or on random minimal blocking sets.
Lemma Gamma: l a line, w=|l cap S|>=1, 0<=e=s-w-p<=p-2, Q not on l: N_Q := #{lines through Q, not through a point
  of l cap S, meeting S in >=2 points} satisfies N_Q <= e or N_Q = p+1-w.  (Algebra: gamma_Q(Y) = G(y0-x0 Y, Y).)
Lemma Delta_k (k=1,2): psc_k := k-th principal subresultant coeff of (G, G_X) = +-sD_k(G) (check_sd2.py):
  deg psc_k <= (e-k)(e-k-1); psc_k != 0 if some row m in M has EX_m = k; if psc_k != 0 then
  ord_m psc_k >= ceil(min over keep-vectors ...) >= (EX_m-k)_+  (rows with all multiplicities <= 3 for k=2).
usage: python3 test_gamma.py file p   |   python3 test_gamma.py --random p n seed"""
import sys, random, itertools
from fractions import Fraction as Fr
from geom import *
from check_real import frame, apply
from explore_psc import psc
from test_random import random_minimal_blocking

def val_bound(mus, k):
    """ceil(min over keep vectors j_c<=mu_c, sum (mu_c-j_c)=k, of sum j_c(j_c-1)/mu_c)."""
    best = None
    for js in itertools.product(*[range(m + 1) for m in mus]):
        if sum(m - j for m, j in zip(mus, js)) != k: continue
        v = sum(Fr(j*(j-1), m) for m, j in zip(mus, js))
        best = v if best is None or v < best else best
    if best is None: return 0
    return -((-best.numerator)//best.denominator)

def line_data(S, p, L, pts):
    s = len(S); w = sum(1 for P in S if on(L, P, p)); e = s - w - p
    V = next(R for R in S if on(L, R, p)); U = next(R for R in pts if on(L, R, p) and R != V)
    O = next(R for R in pts if not on(L, R, p))
    M = frame([U, V, O], p); A = []; Sm = set()
    for B in S:
        b = apply(M, B, p); Sm.add(b)
        if b[2]: zi = pow(b[2], -1, p); A.append((b[0]*zi % p, b[1]*zi % p))
    R = [[1]]
    for a_, b_ in A:
        lin = trim([(-b_) % p, a_ % p]); new = [[] for _ in range(len(R)+1)]
        for i, c in enumerate(R): new[i+1] = padd(new[i+1], c, p); new[i] = padd(new[i], pmul(c, lin, p), p)
        R = new
    G = R[p:p+e+1]
    Mdir = [m for m in range(p) if norm((1, m, 0), p) not in Sm]
    return w, e, M, A, G, Mdir

def check_line(S, p, L, pts, stats, algebra_gamma):
    s = len(S); w, e, M, A, G, Mdir = line_data(S, p, L, pts)
    cnt = {m: [sum(1 for a, b in A if (b - m*a) % p == c) for c in range(p)] for m in Mdir}
    # ---- Lemma Gamma, combinatorial form, every Q not on L
    lS = [P for P in S if on(L, P, p)]
    for Q in pts:
        if on(L, Q, p): continue
        NQ = 0
        for L2 in pts:
            if not on(L2, Q, p) or any(on(L2, P, p) for P in lS): continue
            if sum(1 for P in S if on(L2, P, p)) >= 2: NQ += 1
        assert NQ <= e or NQ == p + 1 - w, ('Gamma fails', L, Q, NQ, e)
        stats['gamma'] += 1; stats['gamma_tight'] += (NQ == e)
        stats['gamma_gain'] += (Q not in S and NQ > e - 0 and False)
    if algebra_gamma:  # gamma_Q(Y) = G(y0 - x0 Y, Y): degree <= e, zero exactly at >=2-secant rows
        for x0 in range(p):
            for y0 in range(p):
                g = [[]]
                for j, c in enumerate(G):  # sum_j c_j(Y) X^j with X = y0 - x0 Y
                    g = padd(g, pmul(c, ppow([y0 % p, (-x0) % p], j, p), p), p) if g != [[]] else pmul(c, ppow([y0 % p, (-x0) % p], j, p), p)
                assert len(g) - 1 <= e
                for m in Mdir:
                    c = (y0 - m*x0) % p
                    assert (peval(g, m, p) == 0) == (cnt[m][c] >= 2)
                stats['gamma_alg'] += 1
    # ---- Lemma Delta_k
    if e < 2: return
    GX = [pmul([i], G[i], p) for i in range(1, e+1)]
    EX = {m: sum(max(c - 2, 0) for c in cnt[m]) for m in Mdir}
    for k in (0, 1, 2):
        if k > e - 1: continue
        P_ = psc(G, GX, k, p)
        if any(EX[m] == k for m in Mdir): assert P_, ('psc_k zero although a row has EX=k', k)
        if not P_: stats[f'psc{k}_zero'] += 1; continue
        assert len(P_) - 1 <= (e-k)*(e-k-1)
        for m in Mdir:
            mus = [c - 1 for c in cnt[m] if c >= 2]
            vb = val_bound(mus, k); o = ordat(P_, m, p)
            assert o >= vb, ('order bound fails', k, m, mus, o, vb)
            if max(mus, default=1) <= 3: assert vb >= max(EX[m] - k, 0)
        stats[f'psc{k}'] += 1

def ppow(a, j, p):
    r = [1]
    for _ in range(j): r = pmul(r, a, p)
    return r

def main():
    from collections import Counter
    stats = Counter()
    if sys.argv[1] == '--random':
        p, n, seed = map(int, sys.argv[2:5]); rng = random.Random(seed); pts = points(p)
        pts_on = {L: [P for P in pts if on(L, P, p)] for L in pts}; lt = {P: [L for L in pts if on(L, P, p)] for P in pts}
        for it in range(n):
            S = random_minimal_blocking(p, rng, pts, lt, pts_on); s = len(S)
            for L in rng.sample(pts, 5):
                w = sum(1 for P in pts_on[L] if P in S)
                if 0 <= s - w - p <= p - 2: check_line(S, p, L, pts, stats, False)
        print(f'random p={p} n={n} seed={seed}:', dict(stats), 'all assertions pass')
    else:
        p = int(sys.argv[2]); S = load(sys.argv[1], p); pts = points(p); s = len(S)
        for L in pts:
            w = sum(1 for P in S if on(L, P, p))
            if 0 <= s - w - p <= p - 2: check_line(S, p, L, pts, stats, True)
        print(f'{sys.argv[1]} p={p} s={s}:', dict(stats), 'all assertions pass')

if __name__ == '__main__':
    main()
