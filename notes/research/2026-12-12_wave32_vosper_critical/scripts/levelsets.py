"""Level sets of pencil loads in affine coordinates, and their Cauchy-Davenport / Vosper / Kneser excess.

For a point Q, a line M not through Q and a 'removed' line L0 through Q, lines through Q other than L0
are parametrised by t in F_q via P(t) = A + t*B on M (B = M meet L0).  This coordinate is canonical up
to AGL(1,q), so |U+U| for U = {t : load = j} (or load >= j) is well defined.
excess(U) = |U+U| - min(q, 2|U|-1): < 0 only if q is not prime (Kneser, subgroups);
= 0 with 3 <= |U| and 2|U|-1 <= q-2 means U is an arithmetic progression (Vosper)."""
import numpy as np


def pencil_coords(Pl, Q):
    F = Pl.F
    q = F.q
    Qv = Pl.pts[Q]
    M = next(j for j in range(Pl.n) if not Pl.inc[Q, j])
    ptsM = np.where(Pl.inc[:, M])[0]
    res = []
    for B in ptsM:                       # B = M meet L0; one parametrisation per removed line
        A = next(a for a in ptsM if a != B)
        Av, Bv = Pl.pts[A], Pl.pts[B]
        lines = []
        for t in range(q):
            P = tuple(int(F.add[Av[i], F.mul[t, Bv[i]]]) for i in range(3))
            lines.append(Pl.idx[Pl.normalise(Pl.cross(Qv, P))])
        res.append(np.array(lines))
    return res


def sumset_size(add, U):
    return len(np.unique(add[np.ix_(U, U)]))


def analyse(Pl, S, points, rng=None):
    F = Pl.F
    q = F.q
    loads = Pl.loads(S)
    recs = []
    for Q in points:
        for lines in pencil_coords(Pl, Q):
            ld = loads[lines]
            for j in np.unique(ld):
                for U in (np.where(ld == j)[0], np.where(ld >= j)[0]):
                    k = len(U)
                    if 2 <= k <= q - 2:
                        s = sumset_size(F.add, U)
                        recs.append((k, s, s - min(q, 2 * k - 1)))
    return np.array(recs)


def summarise(recs, q):
    k, s, ex = recs[:, 0], recs[:, 1], recs[:, 2]
    vos = (ex == 0) & (k >= 3) & (2 * k - 1 <= q - 2)
    small = (s <= 2.4 * k - 3) & (k >= 3)
    rel = ex / k
    mid = (k >= 3) & (2 * k - 1 <= q - 2)
    crit = (ex <= 0) & (k >= 3) & (2 * k - 1 <= q - 2)
    big = crit & (k >= 5)
    return dict(kmax_crit=int(k[crit].max()) if crit.any() else 0, n_crit_k5=int(big.sum()),
                kmax_frei24=int(k[small].max()) if small.any() else 0,
                n=int(len(recs)), kneser_below_CD=int((ex < 0).sum()), vosper_AP=int(vos.sum()),
                frei24=int(small.sum()), min_rel_excess_mid=float(rel[mid].min()) if mid.any() else None,
                frac_rel_excess_le_half=float((rel[mid] <= 0.5).mean()) if mid.any() else None)
