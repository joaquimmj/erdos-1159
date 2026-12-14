"""Evaluate the prime-only counting axioms on actual (1..C)-blocking sets.

For each set S (q, s, C = max load):
  - Blokhuis margin (s - 3(q+1)/2)/(q+1);
  - for every W strictly inside {1..C}: U_W = lines with load in W, its TRUE fold
    t_W = min_P #{L in U_W through P}, line-freeness (no point with all lines in U_W); when
    1 <= t_W < q/2 and line-free, Ball's margin kappa_W = |U_W|/(q+1) - t_W - 1/2 (Ball: >= 0 at primes);
    reported: the minimum margin over applicable W and the W attaining it;
  - tangent regularity: max and mean of b_1(Q) (tangents through Q) over Q not in S;
  - minimality (every point of S on a tangent).
The Ball inequality is a theorem only for q prime; the q = 9, 27, 243 rows test whether the char-3 sets
violate it (needed to escape the Tarski-Seidenberg barrier).
"""
import sys
import itertools
import numpy as np
from plane import GF, Plane, read_witness, two_graph, baer, hermitian

REPO = '../../../..'
SETS = [
    ('q9_baer', (3, 2), 'baer'),
    ('q9_hermitian', (3, 2), 'herm'),
    ('q27_twograph', (3, 3), 'twograph'),
    ('q243_twograph', (3, 5), 'twograph'),
    ('p7_cap4', (7, 1), REPO + '/results/q7_cap4.txt'),
    ('p11_cap4', (11, 1), REPO + '/results/q11_cap4.txt'),
    ('p13_cap5', (13, 1), REPO + '/results/q13_cap5.txt'),
    ('p17_cap5', (17, 1), REPO + '/results/q17_cap5.txt'),
    ('p19_cap5', (19, 1), REPO + '/results/q19_cap5.txt'),
    ('p41_K5', (41, 1), REPO + '/notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt'),
    ('p59_K7', (59, 1), REPO + '/notes/research/2026-12-11_sweep_p41_151/witnesses/p59_K7.txt'),
    ('p89_K7', (89, 1), REPO + '/notes/research/2026-12-11_sweep_p41_151/witnesses/p89_K7.txt'),
    ('p139_K7', (139, 1), REPO + '/notes/research/2026-12-11_sweep_p41_151/witnesses/p139_K7.txt'),
    ('p151_K8', (151, 1), REPO + '/notes/research/2026-12-12_wave24_kcensus/witnesses/p151_K8_kr_3.txt'),
]


def analyse(name, Pl, S):
    q = Pl.q
    ind = np.zeros(Pl.n, dtype=np.int64); ind[S] = 1
    x = Pl.loads(ind)
    C = int(x.max()); s = len(S)
    assert x.min() >= 1, name
    XL = x[Pl.LP]
    inS = ind.astype(bool)
    minimal = bool(((XL[inS] == 1).sum(1) >= 1).all())
    b1 = (XL[~inS] == 1).sum(1)
    best = None; napp = 0
    for r in range(1, C):
        for W in itertools.combinations(range(1, C + 1), r):
            m = np.isin(XL, W).sum(1)
            tW = int(m.min())
            if tW < 1 or 2 * tW >= q or int(m.max()) == q + 1:
                continue
            napp += 1
            size = int(np.isin(x, W).sum())
            kap = size / (q + 1) - tW - 0.5
            if best is None or kap < best[0]:
                best = (kap, W, tW, size)
    typ = [int((x == j).sum()) for j in range(1, C + 1)]
    print(f'{name}: q={q} s={s} ({s/q:.2f}q) C={C} minimal={minimal} type={typ}')
    print(f'   Blokhuis margin (s-3(q+1)/2)/(q+1) = {(s - 1.5*(q+1))/(q+1):+.3f}')
    if best:
        print(f'   Ball (true fold), {napp} applicable W; min margin kappa = {best[0]:+.3f} (q+1) '
              f'at W={best[1]} (t_W={best[2]}, |U_W|={best[3]}); in units of q: {best[0]*(q+1)/q:+.3f} q')
    else:
        print('   Ball: no applicable W')
    print(f'   tangents through off-points: mean {b1.mean():.2f}, max {b1.max()}, '
          f'max-mean {b1.max()-b1.mean():.2f}, sd {b1.std():.2f}, (max-mean)/sqrt(q) {(b1.max()-b1.mean())/q**0.5:.2f}')
    sys.stdout.flush()


def main():
    only = sys.argv[1:]
    for name, (pp, r), src in SETS:
        if only and name not in only:
            continue
        Pl = Plane(GF(pp, r))
        if src == 'baer':
            S = baer(Pl)
        elif src == 'herm':
            S = hermitian(Pl)
        elif src == 'twograph':
            S = two_graph(Pl)
        else:
            S = read_witness(src, Pl)
        analyse(name, Pl, S)


if __name__ == '__main__':
    main()
