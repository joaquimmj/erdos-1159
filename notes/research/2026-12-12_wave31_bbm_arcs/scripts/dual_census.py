"""Purity census for derived DUAL sets of a (1..C)-set S: Lambda_{>=t} = lines of
load >= t, and Lambda_{0 mod r} = lines of load = 0 mod r.  The plane is
self-dual with point i <-> line i (plane.py builds line i from the coordinates
of point i), so a set of lines is a set of indices and its 'loads' are the
numbers of chosen lines through each point.
Usage: python3 dual_census.py q C file [--coords]"""
import sys
import numpy as np
from plane import Plane
from census import load_set


def purity(P, T, dmax):
    """max over l_inf of #pure directions, for loads of index set T (no cap)."""
    q = P.q
    loads = np.array(P.loads(T))
    inT = np.zeros(P.N, bool)
    inT[T] = True
    pen = np.array(P.pt_lines)
    PL = loads[pen]
    out = {}
    for d in range(2, dmax + 1):
        for r in range(d):
            cnt = np.zeros(len(P.lines), int)
            bad = (PL % d != r)
            nb = bad.sum(axis=1)
            for m in np.nonzero(~inT & (nb == 0))[0]:
                cnt[pen[m]] += 1
            for m in np.nonzero(~inT & (nb == 1))[0]:
                cnt[pen[m][bad[m]][0]] += 1
            out[(d, r)] = int(cnt.max())
    return out, (int(loads.min()), int(loads.max()))


if __name__ == '__main__':
    q, C, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    P = Plane(q)
    S = load_set(path, P, '--coords' in sys.argv)
    L = np.array(P.loads(S))
    fams = {f">={t}": list(np.nonzero(L >= t)[0]) for t in range(2, C + 1)}
    fams.update({f"=0 mod {r}": list(np.nonzero(L % r == 0)[0]) for r in (2, 3)})
    for name, T in fams.items():
        if not T:
            continue
        pur, rng = purity(P, T, 4)
        top = max(pur.items(), key=lambda kv: kv[1])
        print(f"q={q} C={C} dual set lines load {name}: |T|={len(T)} dual-load range={rng} "
              f"best purity {top[0]} -> {top[1]} directions; all={pur}")
