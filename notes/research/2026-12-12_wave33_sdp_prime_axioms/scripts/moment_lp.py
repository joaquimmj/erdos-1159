"""Moment LP for a minimal (1..C)-blocking set S of size s in PG(2,p), augmented by the prime-only
counting axioms that can be written in the line-type variables t_1..t_C.

Variables: t_j >= 0 (number of lines of load j), j = 1..C.
Equalities (exact, every plane):  sum t_j = N,  sum j t_j = s(p+1),  sum j(j-1) t_j = s(s-1).
Prime-only axioms (p prime):
  (B)  Blokhuis 1994: a blocking set of PG(2,p) containing no line has >= 3(p+1)/2 points.
  (Ball_W) for every W subset of {1..C}: U_W = {L : x_L in W} is a t_W-fold blocking set of the dual plane,
       t_W = a certified lower bound for min_P |{L in U_W : P in L}| (computed below from the pencil
       identities, minimality of S used: every point of S is on a tangent).  If U_W contains no dual line
       (no point all of whose lines have load in W; certified below) and 1 <= t_W < p/2, Ball 1996 gives
       sum_{k in W} t_k >= (t_W + 1/2)(p+1).
Exact rational LP (exactlp.py): 'infeasible' is a certificate.

Usage: python3 moment_lp.py C p [stride]
"""
import sys
import itertools
from fractions import Fraction as Fr
from math import gcd, ceil, isqrt
from exactlp import solve


def fold_lb(W, C, n, total, extra=0):
    """LP lower bound for min sum_{k in W} g_k s.t. sum g = n, sum k g = total, g >= 0 (g_k, k=1..C)."""
    best = None
    for k1 in range(1, C + 1):
        for k2 in range(k1, C + 1):
            if k1 == k2:
                if k1 * n != total:
                    continue
                cand = Fr(n) if k1 in W else Fr(0)
            else:
                g2 = Fr(total - k1 * n, k2 - k1); g1 = n - g2
                if g1 < 0 or g2 < 0:
                    continue
                cand = (g1 if k1 in W else 0) + (g2 if k2 in W else 0)
            if best is None or cand < best:
                best = cand
    return None if best is None else best + extra


def full_possible(W, n, total):
    """Can n loads, all in W, sum to total?  Conservative (ignores Frobenius gaps -> says yes more often)."""
    W = sorted(W); w0 = W[0]
    D = [w - w0 for w in W[1:]]
    ex = total - n * w0
    if ex < 0:
        return False
    if not D:
        return ex == 0
    g = 0
    for d in D:
        g = gcd(g, d)
    return ex % g == 0 and ex <= n * max(D)


def axioms(C, p, s):
    rows = []
    for r in range(1, C + 1):
        for W in itertools.combinations(range(1, C + 1), r):
            W = set(W)
            if len(W) == C:
                continue
            off = fold_lb(W, C, p + 1, s)                       # Q not in S: sum_L x_L = s
            on = fold_lb(W, C, p, s + p - 1, extra=1 if 1 in W else 0)   # P in S, one tangent removed
            cands = [v for v in (off, on) if v is not None]
            if not cands:
                continue
            tW = ceil(min(cands))
            if tW < 1 or 2 * tW >= p:
                continue
            fo = full_possible(W, p + 1, s)
            fi = (1 in W) and full_possible(W, p + 1, s + p)
            if fo or fi:
                continue
            rows.append((tuple(sorted(W)), tW))
    return rows


def lp(C, p, s, use_ball=True, objective=None, sense=1):
    N = p * p + p + 1
    A = [[1] * C, [j for j in range(1, C + 1)], [j * (j - 1) for j in range(1, C + 1)]]
    b = [N, s * (p + 1), s * (s - 1)]
    rows = axioms(C, p, s) if use_ball else []
    ncol = C + len(rows)
    A = [r + [0] * len(rows) for r in A]
    for i, (W, tW) in enumerate(rows):
        r = [1 if j in W else 0 for j in range(1, C + 1)] + [0] * len(rows)
        r[C + i] = -1
        A.append(r); b.append(Fr(2 * tW + 1, 2) * (p + 1))
    c = [0] * ncol
    if objective is not None:
        for j, v in objective.items():
            c[j - 1] = sense * v
    st, val, x = solve(c, A, b)
    return st, (None if val is None else sense * val), x, rows


def window(C, p):
    N = p * p + p + 1
    F = lambda s: -s * s + s + C * s * (p + 1) - C * N      # sum (x-1)(C-x) t_x
    return [s for s in range(1, C * (p + 1)) if F(s) >= 0]


def main():
    C, p = int(sys.argv[1]), int(sys.argv[2])
    stride = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    win = window(C, p)
    lo, hi = win[0], win[-1]
    blok = Fr(3 * (p + 1), 2)
    sizes = list(range(lo, hi + 1, stride))
    if sizes[-1] != hi:
        sizes.append(hi)
    cut_B, cut_ball, alive = [], [], []
    for s in sizes:
        if s < blok:
            cut_B.append(s); continue
        st, _, _, rows = lp(C, p, s)
        (cut_ball if st == 'infeasible' else alive).append(s)
    def ranges(L):
        out, st = [], None
        for i, v in enumerate(L):
            if st is None:
                st = v
            if i == len(L) - 1 or L[i + 1] != v + stride:
                out.append((st, v)); st = None
        return out
    print(f'C={C} p={p}: moment window s in [{lo},{hi}] = [{lo/p:.4f}p, {hi/p:.4f}p], stride {stride}, '
          f'{len(sizes)} sizes tested')
    print(f'  cut by Blokhuis (s < 3(p+1)/2): {len(cut_B)} {ranges(cut_B)}')
    print(f'  cut by Ball rows (exact LP infeasible): {len(cut_ball)} {ranges(cut_ball)}')
    print(f'  surviving: {len(alive)}; first {alive[:1]} last {alive[-1:]}')
    # centre statistics: excess of U = {x >= 2} over its fold, min over all moment-feasible t
    sc = (lo + hi) // 2
    if sc < blok:
        sc = int(blok) + 1
    rows = dict(axioms(C, p, sc))
    W2 = tuple(range(2, C + 1))
    off = fold_lb(set(W2), C, p + 1, sc)
    t2 = ceil(off)
    st, mn, x, _ = lp(C, p, sc, use_ball=False, objective={j: 1 for j in W2}, sense=1)
    st2, mx, _, _ = lp(C, p, sc, use_ball=False, objective={j: 1 for j in W2}, sense=-1)
    print(f'  centre s={sc} ({sc/p:.3f}p): applicable Ball rows {sorted(rows.items())}')
    print(f'    U={{x>=2}}: fold lower bound {t2} (= {t2/p:.4f}p); |U| in [{mn}, {mx}] over moment-feasible t; '
          f'min excess E_U = {float(mn - t2*(p+1)):.1f} = {float(mn - t2*(p+1))/p:.3f} p = '
          f'{float(mn - t2*(p+1))/p**2:.4f} p^2; Ball needs only (p+1)/2')
    sys.stdout.flush()


if __name__ == '__main__':
    main()
