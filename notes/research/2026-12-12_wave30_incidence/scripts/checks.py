"""Numerical checks of the solid statements of the memo, on prime witnesses and on q = 9, 27 (243).

(1) Line-sum identity (Lemma 2): for every line L and every j,
        sum_{P in L} nu_j(P) = t_j + q*[x_L = j].
(2) Pencil identity (Lemma 1): for P outside S, sum_j (j-1) nu_j(P) = s - q - 1; for P in S, = s - 1.
(3) Expander mixing / Vinh (Prop 4, field-agnostic): for random pairs (X, Y) of load-definable
    classes, |I(X,Y) - |X||Y|(q+1)/N| <= sqrt(q |X||Y|).
(4) Lemma G ingredients: for X subset of S, every line has <= C points of X; Cauchy-Schwarz
    n_k(X) <= m(m-1)/(k(k-1)) for every k >= 2.
(5) Dense pencils: for the parallel classes of the chart z = 0, A_j(m) = {c : x(y = m x + c) = j} in
    F_q; doubling ratio |A+A| / (2|A|-1) (Cauchy-Davenport: >= 1 when |A+A| < q, q prime).
"""
import sys
import numpy as np
from plane import GF, Plane, read_witness, two_graph, baer, hermitian
from classes import mkplane

rng = np.random.default_rng(7)


def run(label, Pl, S):
    q, n = Pl.q, Pl.n
    ind = np.zeros(n, dtype=np.int64); ind[S] = 1
    x = Pl.loads(ind); C = int(x.max()); s = len(S)
    XL = x[Pl.LP]
    nu = np.stack([(XL == j).sum(axis=1) for j in range(C + 1)], axis=1)
    t = np.bincount(x, minlength=C + 1)
    # (1)
    ok1 = True
    for j in range(C + 1):
        lhs = nu[:, j][Pl.LP].sum(axis=1)
        rhs = t[j] + q * (x == j)
        ok1 &= bool((lhs == rhs).all())
    # (2)
    exc = (nu * (np.arange(C + 1) - 1)).sum(axis=1)
    ok2 = bool((exc[ind == 0] == s - q - 1).all() and (exc[ind == 1] == s - 1).all())
    # (3) classes: outside-point classes nu_j = v, line classes x_L = j
    pcl = []
    out = np.where(ind == 0)[0]
    for j in range(C + 1):
        for v in np.unique(nu[out, j]):
            X = out[nu[out, j] == v]
            if len(X) >= 3:
                pcl.append(X)
    lcl = [np.where(x == j)[0] for j in range(1, C + 1) if (x == j).sum() >= 3]
    worst = 0.0
    N = n
    for _ in range(300):
        X = pcl[rng.integers(len(pcl))]; Y = lcl[rng.integers(len(lcl))]
        inY = np.zeros(n, bool); inY[Y] = True
        I = int(inY[Pl.LP[X]].sum())
        dev = abs(I - len(X) * len(Y) * (q + 1) / N) / np.sqrt(q * len(X) * len(Y))
        worst = max(worst, dev)
    # (4)
    Ssub = np.array(S)[rng.random(s) < 0.5]
    c = np.bincount(Pl.LP[Ssub].ravel(), minlength=n)
    m = len(Ssub)
    ok4 = bool(c.max() <= C) and all(((c >= k).sum() <= m * (m - 1) / (k * (k - 1))) for k in range(2, C + 1))
    # (5) dense pencils at ideal points (1:m:0) and (0:1:0), chart z = 0
    F = Pl.F
    mind = 9.9; arg = None
    for L in range(n):
        pass
    # lines y = m x + c  <->  line coords (m, -1, c) normalised; use explicit point lists instead
    xs = np.arange(q)
    for mslope in range(q):
        loads_c = np.zeros(q, dtype=np.int64)
        for cc in range(q):
            ys = F.add[F.mul[mslope, xs], cc]
            pts = xs * q + ys
            ideal = q * q + (int(F.inv[mslope]) if mslope else q)  # (1,m,0) normalised
            if mslope == 0:
                ideal = q * q + q
            loads_c[cc] = ind[pts].sum() + ind[ideal]
        for j in range(1, C + 1):
            A = np.where(loads_c == j)[0]
            if 2 <= len(A) <= (q - 1) // 2:
                AA = np.unique(F.add[A[:, None], A[None, :]])
                r = len(AA) / (2 * len(A) - 1)
                if r < mind:
                    mind, arg = r, (mslope, j, len(A), len(AA))
    print(f'{label}: q={q} s={s} C={C} | line-sum identity {ok1} | pencil identity {ok2} | '
          f'max Vinh ratio {worst:.3f} (<=1) | Lemma G/CS on half of S {ok4} | '
          f'min doubling |A+A|/(2|A|-1) over affine pencils {mind:.3f} at (m,j,|A|,|A+A|)={arg}')


if __name__ == '__main__':
    R = sys.argv[1] if len(sys.argv) > 1 else '../../../..'
    cases = [('baer9', 9, 'baer'), ('herm9', 9, 'herm'), ('tg27', 27, 'twograph'),
             ('p37singer', 37, 'notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p37_K5_singer_7_1.txt'),
             ('p79singer', 79, 'notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p79_K6_singer_43_1.txt'),
             ('p23', 23, 'notes/research/2026-12-10_wave9_construct_triangle/W9-construct/wit/p23_K5_draft.txt'),
             ('p29', 29, 'notes/research/2026-12-10_wave9_construct_triangle/W9-construct/wit/p29_K5_draft.txt'),
             ('p41', 41, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt'),
             ('p43klein', 43, 'notes/research/2026-12-10_wave15_growth_squareorder/W15-growth/wit/p43_K5_klein.txt')]
    import os
    for label, q, src in cases:
        Pl = mkplane(q)
        if src in ('baer', 'herm', 'twograph'):
            S = {'baer': baer, 'herm': hermitian, 'twograph': two_graph}[src](Pl)
        else:
            path = os.path.join(R, src)
            if not os.path.exists(path):
                print(label, 'missing', path); continue
            S = read_witness(path, Pl)
        run(label, Pl, S)


def lemma_g_test(Pl, sets, trials=400):
    """Lemma G: if I >= 2n, I >= 2m and K := I/(mn)^(11/15), then
    k = I/n >= 2^(-8/7) K^(15/7) m^(3/7) and r = I/m >= 2^(-8/7) K^(15/7) n^(3/7)."""
    n = Pl.n
    bad = 0; tested = 0; tight = 0.0
    for _ in range(trials):
        X = sets[rng.integers(len(sets))]
        m = len(X)
        c = np.bincount(Pl.LP[X].ravel(), minlength=n)
        kk = int(rng.integers(2, 5))
        Y = np.where(c >= kk)[0]
        if len(Y) == 0:
            continue
        I = int(c[Y].sum()); nn = len(Y)
        if I < 2 * nn or I < 2 * m:
            continue
        K = I / (m * nn) ** (11 / 15)
        lb_k = 2 ** (-8 / 7) * K ** (15 / 7) * m ** (3 / 7)
        lb_r = 2 ** (-8 / 7) * K ** (15 / 7) * nn ** (3 / 7)
        tested += 1
        tight = max(tight, lb_k / (I / nn), lb_r / (I / m))
        if I / nn < lb_k - 1e-9 or I / m < lb_r - 1e-9:
            bad += 1
    return tested, bad, tight


if __name__ == '__main__':
    for q, kind in [(9, 'baer'), (27, 'twograph'), (31, 'rand'), (37, 'rand')]:
        Pl = mkplane(q)
        sets = []
        if kind != 'rand':
            S = {'baer': baer, 'twograph': two_graph}[kind](Pl)
            sets.append(np.array(S))
        for _ in range(40):
            m = int(rng.integers(5, min(Pl.n, 3 * q)))
            sets.append(rng.choice(Pl.n, m, replace=False))
        # a subplane-like rich set where available (Baer subplane at q = 9)
        t, b, ti = lemma_g_test(Pl, sets)
        print(f'Lemma G test q={q} ({kind}+random sets): configurations tested {t}, violations {b}, '
              f'max (lower bound / actual) {ti:.3f}')
