"""Vectorised purity census (same definitions as census.py) for larger q.
Usage: python3 census_np.py q C file [--coords] [--dmax D]"""
import sys
import numpy as np
from plane import Plane
from census import load_set


def census(P, S, C, dmax):
    q = P.q
    loads = np.array(P.loads(S))
    assert loads.min() >= 1 and loads.max() <= C
    inS = np.zeros(P.N, bool)
    inS[S] = True
    pen = np.array(P.pt_lines)            # N x (q+1) line indices
    PL = loads[pen]                       # pencil loads
    outside = ~inS
    res = []
    keys = [('const',)] + [(d, r) for d in range(2, min(C, dmax + 1)) for r in range(d)]
    nl = len(P.lines)
    for k in keys:
        cnt = np.zeros(nl, int)
        if k == ('const',):
            for m in np.nonzero(outside)[0]:
                vals, c = np.unique(PL[m], return_counts=True)
                if len(vals) == 1:
                    cnt[pen[m]] += 1
                elif len(vals) == 2:
                    for v, cc in zip(vals, c):
                        if cc == 1:
                            cnt[pen[m][PL[m] == v][0]] += 1
        else:
            d, r = k
            bad = (PL % d != r)
            nb = bad.sum(axis=1)
            for m in np.nonzero(outside & (nb == 0))[0]:
                cnt[pen[m]] += 1
            for m in np.nonzero(outside & (nb == 1))[0]:
                cnt[pen[m][bad[m]][0]] += 1
        j = int(cnt.argmax())
        c = int(cnt[j])
        Naff = len(S) - int(loads[j])
        M = 0 if k == ('const',) else (Naff - k[1] * q) / k[0]
        res.append((k, c, Naff, M))
    return res, np.bincount(loads)


if __name__ == '__main__':
    q, C, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    coords = '--coords' in sys.argv
    dmax = int(sys.argv[sys.argv.index('--dmax') + 1]) if '--dmax' in sys.argv else C
    P = Plane(q)
    S = load_set(path, P, coords)
    res, prof = census(P, S, C, dmax)
    print(f"q={q} C={C} |S|={len(S)} profile={ {i: int(x) for i, x in enumerate(prof) if x} }"
          f"  ThmP-threshold q(1-1/C)-1={q*(1-1/C)-1:.1f}")
    for k, c, Naff, M in res:
        name = 'const' if k == ('const',) else f"d={k[0]} r={k[1]}"
        need = 'n/a' if c == 0 else f"{M + 2:.2f}"
        thrQ = q * (1 - 1 / C) + M * (1 + 1 / C) - 1 if c else float('nan')
        print(f"  {name:10s} max|D|={c:3d}  M+2={need:>7s}  ThmQ needs |D|>{thrQ:.1f}")
