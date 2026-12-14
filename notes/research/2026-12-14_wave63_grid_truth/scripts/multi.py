"""Grid statistics for the system of ALL collinear triples of a point set (lines may carry
4 or 5 points, so the third-point operation is multi-valued).

opm[x,y,:] = list of the other points on line xy (padded with -1), length k = cap-2.
2-row partial grid: x,y,a | z,w,b with a in opm[x,y], b in opm[z,w], c in opm[x,z],
d in opm[y,w], 8 distinct entries, opm[a,b] and opm[c,d] both non-empty.
closed: (opm[a,b] & opm[c,d]) minus the 8 entries is non-empty.
G = sum over partial grids of |(opm[a,b] & opm[c,d]) minus entries| (ordered closed grids).
"""
import numpy as np


def opm_from_lines(n, lines):
    k = max(2, max(len(v) for v in lines) - 2)
    opm = -np.ones((n, n, k), dtype=np.int64)
    for v in lines:
        if len(v) < 3:
            continue
        for x in v:
            for y in v:
                if x == y:
                    continue
                rest = [z for z in v if z != x and z != y]
                opm[x, y, :len(rest)] = rest
    return opm


def grid_stats_multi(opm):
    n, _, k = opm.shape
    tot = closed = G = 0
    ar = np.arange(n)
    # shapes: z (n), ci (k), w (n), bi (k), di (k)
    for x in range(n):
        for y in range(n):
            for ai in range(k):
                a = opm[x, y, ai]
                if a < 0:
                    continue
                c = opm[x][:, :, None, None, None]                      # (n,k,1,1,1)  [z,ci]
                zz = ar[:, None, None, None, None]
                ww = ar[None, None, :, None, None]
                b = opm[:, :, :].transpose(0, 1, 2)[:, None, :, :, None]  # (n,1,n,k,1) [z,w,bi]
                d = opm[y][None, None, :, None, :]                      # (1,1,n,1,k)  [w,di]
                shape = (n, k, n, k, k)
                C = np.broadcast_to(c, shape); B = np.broadcast_to(b, shape)
                D = np.broadcast_to(d, shape); Z = np.broadcast_to(zz, shape)
                W = np.broadcast_to(ww, shape)
                m = (C >= 0) & (B >= 0) & (D >= 0)
                ent = [x, y, a, Z, W, B, C, D]
                for i in range(8):
                    for j in range(i + 1, 8):
                        if j < 3:
                            continue
                        m = m & (np.not_equal(ent[i], ent[j]))
                if not m.any():
                    continue
                idx = np.nonzero(m)
                Cv = C[idx]; Bv = B[idx]; Dv = D[idx]
                Zv = Z[idx]; Wv = W[idx]
                E1 = opm[a][Bv]           # (M,k)
                E2 = opm[Cv, Dv]          # (M,k)
                ne = (E1 >= 0).any(1) & (E2 >= 0).any(1)
                tot += int(ne.sum())
                # common elements not among entries
                eq = (E1[:, :, None] == E2[:, None, :]) & (E1[:, :, None] >= 0)
                common = eq.any(2)        # (M,k) over E1 slots
                used = np.stack([np.full_like(Zv, x), np.full_like(Zv, y), np.full_like(Zv, a),
                                 Zv, Wv, Bv, Cv, Dv], 1)
                notused = ~(E1[:, :, None] == used[:, None, :]).any(2)
                good = common & notused
                g = good.sum(1)
                G += int(g.sum())
                closed += int((g > 0).sum())
    return closed, tot, G
