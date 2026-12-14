"""Load-definable derived configurations of a (1..C)-set S and their line-richness.

For every point P the pencil profile is nu(P) = (nu_0(P), ..., nu_C(P)), nu_j(P) = #{lines L through P
with x_L = j}.  Point classes X (outside S, or inside S) are level sets of nu (fine) or of one
coordinate nu_j (coarse).  For each class X of size m we record
  kmax  = max_L |X cap L|            (line richness)
  T3    = sum_L C(|X cap L|, 3)      (collinear triples)
and compare them with the same statistics for uniformly random m-subsets of the same ambient set
(outside points, resp. S).  Lemma G of the memo: a configuration can violate the Stevens-de Zeeuw
bound only if its lines carry >~ m^{3/7} of its points, so we also report kmax / m^{3/7}.
Dually, line classes Y (level sets of (x_L, sum_{Q in S cap L} tau(Q))) are treated by the same code
applied to the dual incidence (lines through a point = points on a line).

Usage: python3 classes.py <label> <q-spec> <witness-path|baer|herm|twograph> [--fine]
  q-spec: p (prime) or 3^r written as 9, 27, 81, 243.
"""
import sys
import numpy as np
from plane import GF, Plane, read_witness, two_graph, baer, hermitian

rng = np.random.default_rng(20261212)


def mkplane(q):
    for r in range(1, 6):
        if 3 ** r == q and r > 1:
            return Plane(GF(3, r))
    return Plane(GF(q, 1))


def stats(Pl, X):
    """kmax, collinear triples, and the rich part: lines with >= k0 = max(3, ceil(m^(3/7))) points."""
    c = np.bincount(Pl.LP[X].ravel(), minlength=Pl.n)
    k0 = max(3, int(np.ceil(len(X) ** (3 / 7))))
    rich = c >= k0
    return int(c.max()), int((c * (c - 1) * (c - 2) // 6).sum()), int(rich.sum()), int(c[rich].sum())


def baseline(Pl, amb, m, reps=4):
    ks, ts, ns = [], [], []
    for _ in range(reps):
        X = rng.choice(amb, m, replace=False)
        k, t, nr, ir = stats(Pl, X)
        ks.append(k); ts.append(t); ns.append(nr)
    return float(np.mean(ks)), float(np.mean(ts)), float(np.mean(ns))


def analyse(label, Pl, S, fine=False, mmin=8, out=sys.stdout):
    q, n = Pl.q, Pl.n
    ind = np.zeros(n, dtype=np.int64); ind[S] = 1
    x = Pl.loads(ind)
    C = int(x.max())
    assert x.min() >= 1, 'not blocking'
    s = len(S)
    nu = np.zeros((n, C + 1), dtype=np.int64)
    XL = x[Pl.LP]                       # loads of lines through each point
    for j in range(C + 1):
        nu[:, j] = (XL == j).sum(axis=1)
    out_pts = np.where(ind == 0)[0]
    in_pts = np.where(ind == 1)[0]
    tau = nu[:, 1]
    mmax = int(q ** (15 / 11))          # SdZ range for balanced configurations
    print(f'## {label}: q={q} s={s} C={C} t_j={np.bincount(x, minlength=C+1)[1:].tolist()} '
          f'SdZ-range m<={mmax}', file=out)
    rows = []

    def do(kind, X, amb):
        m = len(X)
        if m < mmin or m > mmax or m > len(amb) - 1:
            return
        k, t, nr, ir = stats(Pl, X)
        kb, tb, nb = baseline(Pl, amb, m)
        # two-sided test of Lemma G: rich lines must number > m^(7/8) and carry I_rich >= (m n)^(11/15)
        sdz = round(ir / (m * max(nr, 1)) ** (11 / 15), 3) if nr else 0.0
        rows.append((kind, m, k, round(k / m ** (3 / 7), 2), round(k / kb, 2), t, round(t / max(tb, 1), 2),
                     nr, round(nr / m ** (7 / 8), 3), nb, sdz))

    # coarse classes nu_j = v for outside and inside points
    for amb, nm in [(out_pts, 'out'), (in_pts, 'in')]:
        for j in range(C + 1):
            vals, cnt = np.unique(nu[amb, j], return_counts=True)
            for v in vals:
                do(f'{nm}:nu{j}={v}', amb[nu[amb, j] == v], amb)
    if fine:
        for amb, nm in [(out_pts, 'out'), (in_pts, 'in')]:
            keys = {}
            for P in amb:
                keys.setdefault(tuple(nu[P]), []).append(P)
            for key, X in keys.items():
                do(f'{nm}:nu=' + ','.join(map(str, key)), np.array(X), amb)
    # dual: line classes (x_L, sum of tau over S cap L); "points on a line" = LP, so same code works
    tsum = (tau * ind)[Pl.LP].sum(axis=1)
    allL = np.arange(n)
    keyL = x * (10 * q * q) + tsum
    for key in np.unique(keyL):
        Y = allL[keyL == key]
        j, w = divmod(int(key), 10 * q * q)
        do(f'lines:x={j},sumtau={w}', Y, allL)
    for j in range(1, C + 1):
        do(f'lines:x={j}', allL[x == j], allL)
    rows.sort(key=lambda r: -r[4])
    hdr = 'kind m kmax kmax/m^(3/7) kmax/rand T3 T3/rand n_rich n_rich/m^(7/8) n_rich_rand I_rich/(m n_rich)^(11/15)'
    print(hdr + '   [top 8 by kmax/rand]', file=out)
    for r in rows[:8]:
        print(*r, file=out)
    rows2 = sorted(rows, key=lambda r: -r[8])
    print('[top 5 by n_rich/m^(7/8)]', file=out)
    for r in rows2[:5]:
        print(*r, file=out)
    if rows:
        best = max(rows, key=lambda r: r[3])
        print('max kmax/m^(3/7):', best, file=out)
        print('n_classes', len(rows), 'median kmax/rand', float(np.median([r[4] for r in rows])),
              'max kmax/rand', max(r[4] for r in rows), file=out)
        inr = [r for r in rows if m_range(r)]
        print(f'SUMMARY {label} q={q} C={C} classes={len(rows)} max n_rich/m^(7/8)={max(r[8] for r in rows)} '
              f'classes in SdZ balanced range (m^(7/8)<n_rich<m^(8/7))={len(inr)} '
              f'max SdZ ratio there={max([r[10] for r in inr], default=0)} '
              f'(random baseline n_rich for those: {[r[9] for r in inr][:6]})', file=out)
    return rows


def m_range(r):
    m, nr = r[1], r[7]
    return nr > m ** (7 / 8) and nr < m ** (8 / 7)


if __name__ == '__main__':
    label, qs, src = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    fine = '--fine' in sys.argv
    Pl = mkplane(qs)
    if src == 'twograph':
        S = two_graph(Pl)
    elif src == 'baer':
        S = baer(Pl)
    elif src == 'herm':
        S = hermitian(Pl)
    else:
        S = read_witness(src, Pl)
    analyse(label, Pl, S, fine=fine)
