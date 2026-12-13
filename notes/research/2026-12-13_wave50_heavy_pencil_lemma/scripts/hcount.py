"""Checker A' (scales to p ~ 600): loads by dot products, then h_t(V) = #lines through V of load >= t
by enumerating the points of every line of load >= 2 (intersections with the q+1 lines through a
coordinate point off the line).  Returns cnt[t] arrays for t = 2..tmax."""
import numpy as np
from hpl import loads_A


def pencil_lines_through_coord(PL, i):
    """the q+1 lines through the coordinate point e_i (lines with i-th coordinate 0)."""
    q = PL.q
    j, k = [x for x in range(3) if x != i]
    rows = []
    v = [0, 0, 0]; v[k] = 1; rows.append(v[:])
    for z in range(q):
        v = [0, 0, 0]; v[j] = 1; v[k] = z; rows.append(v[:])
    return np.array(rows, dtype=np.int64)


def h_counts(PL, S, tmax):
    ld = loads_A(PL, S)
    q = PL.q
    cnt = {t: np.zeros(PL.N, dtype=np.int64) for t in range(2, tmax + 1)}
    heavy = np.where(ld >= 2)[0]
    Ls = PL.pts[heavy]
    # choose for each line the first i with L_i != 0
    first = np.where(Ls[:, 0] != 0, 0, np.where(Ls[:, 1] != 0, 1, 2))
    for i in range(3):
        rows = np.where(first == i)[0]
        if len(rows) == 0:
            continue
        M = pencil_lines_through_coord(PL, i)
        for a in range(0, len(rows), 500):
            rr = rows[a:a + 500]
            L = Ls[rr]
            LL = np.repeat(L, q + 1, axis=0)
            MM = np.tile(M, (len(rr), 1))
            P = PL.norm_first(PL.cross(LL, MM)).reshape(len(rr), q + 1)
            lo = ld[heavy[rr]]
            for t in range(2, tmax + 1):
                sel = lo >= t
                if sel.any():
                    np.add.at(cnt[t], P[sel].ravel(), 1)
    return ld, cnt
