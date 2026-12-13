"""Projective invariant at degree 0. For each point V of PG(2,q): is there one weight per point of S with
sum_{P in S cap L} w_P = 1 for every line L not through V? This is D_sep = 0 in the frame where V is the vertical
direction (D_sep depends only on the flag (V, line at infinity), and at degree 0 only on V).
Also G0: the same over all lines (no exception).
usage: python3 vscan.py WHICH OUT"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from sets import collect
from weights import gelim, matvec


def incidence(F, S):
    q = F.q
    aff, ide = S
    pts = [("a", x, y) for (x, y) in aff] + [("i", m) for m in ide]
    nL = q * (q + 1) + 1
    N = np.zeros((nL, len(pts)), dtype=np.int64)
    for j, P in enumerate(pts):
        if P[0] == "a":
            x, y = P[1], P[2]
            for m in range(q):
                N[m * q + F.sub(y, int(F.mul[m, x])), j] = 1
            N[q * q + x, j] = 1
        else:
            N[P[1] * q:(P[1] + 1) * q, j] = 1
            N[nL - 1, j] = 1
    return N


def lines_through_all_points(F):
    """for each point of PG(2,q) (affine x*q+y, then ideal q*q+m), the set of line indices through it."""
    q = F.q
    nL = q * (q + 1) + 1
    out = []
    for x in range(q):
        for y in range(q):
            out.append([m * q + F.sub(y, int(F.mul[m, x])) for m in range(q)] + [q * q + x])
    for m in range(q + 1):
        out.append([m * q + b for b in range(q)] + [nL - 1])
    return out


def main():
    which, outf = sys.argv[1], sys.argv[2]
    with open(outf, "w") as fo:
        for F, fam, name, S in collect(which):
            t0 = time.time()
            q = F.q
            N = incidence(F, S)
            Mfull = np.concatenate([N, np.ones((N.shape[0], 1), dtype=np.int64)], axis=1)
            g0, _, sol = gelim(F, Mfull)
            if g0:
                assert (matvec(F, Mfull, sol) == 1).all()
            good = []
            thr = lines_through_all_points(F)
            for v, Ls in enumerate(thr):
                keep = np.ones(N.shape[0], dtype=bool)
                keep[Ls] = False
                M = Mfull[keep]
                ok, _, sol = gelim(F, M)
                if ok:
                    assert (matvec(F, M, sol) == 1).all()
                    good.append(v)
            onS = set([x * q + y for (x, y) in S[0]] + [q * q + m for m in S[1]])
            rec = dict(q=q, family=fam, name=name, size=len(S[0]) + len(S[1]), G0=bool(g0),
                       n_V_D0=len(good), n_V_D0_onS=sum(1 for v in good if v in onS), sec=round(time.time() - t0, 1))
            fo.write(json.dumps(rec) + "\n"); fo.flush()
            print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
