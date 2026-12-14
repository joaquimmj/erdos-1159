"""Purity census for (1..C)-sets.
For a set S, a line l_inf and a point m in l_inf \\ S, call m (d,r)-pure w.r.t.
l_inf if every line through m other than l_inf has load = r mod d; m is
constant-load if all those loads are equal.  BBM formal-root identities need a
set D of (d,r)-pure directions on ONE line l_inf with |D| >= M+2, where
M = (N_aff - r q)/d, N_aff = |S \\ l_inf|.  Theorem P (memo) bounds the number of
constant-load directions by q-1-q/C unless every direction is constant-load.
Usage: python3 census.py q C file [--coords]"""
import sys
from collections import Counter
from plane import Plane, read_witness


def load_set(path, P, coords):
    if coords:
        return read_witness(path, P)
    w = open(path).read().split()
    return sorted(int(x) for x in w)


def census(P, S, C):
    q = P.q
    Sset = set(S)
    loads = P.loads(S)
    assert min(loads) >= 1 and max(loads) <= C, (min(loads), max(loads))
    res = {}
    # keys: ('const',) or (d, r)
    keys = [('const',)] + [(d, r) for d in range(2, C) for r in range(d)]
    best = {k: (0, None) for k in keys}
    for k in keys:
        cnt = Counter()
        for m in range(P.N):
            if m in Sset:
                continue
            pen = P.pt_lines[m]
            if k == ('const',):
                vals = Counter(loads[j] for j in pen)
                if len(vals) == 1:
                    for j in pen:
                        cnt[j] += 1
                elif len(vals) == 2:
                    # one value occurring once -> excluding that line works
                    for v, c in vals.items():
                        if c == 1:
                            j = [j for j in pen if loads[j] == v][0]
                            cnt[j] += 1
            else:
                d, r = k
                bad = [j for j in pen if loads[j] % d != r]
                if not bad:
                    for j in pen:
                        cnt[j] += 1
                elif len(bad) == 1:
                    cnt[bad[0]] += 1
        if cnt:
            j, c = cnt.most_common(1)[0]
            best[k] = (c, j)
    out = []
    for k in keys:
        c, j = best[k]
        if j is None:
            out.append((k, 0, None, None))
            continue
        Naff = len(S) - loads[j]
        if k == ('const',):
            M = 0
        else:
            d, r = k
            M = (Naff - r * q) / d
        out.append((k, c, Naff, M))
    return out, Counter(loads)


if __name__ == '__main__':
    q, C, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    coords = '--coords' in sys.argv
    P = Plane(q)
    S = load_set(path, P, coords)
    out, prof = census(P, S, C)
    print(f"q={q} C={C} |S|={len(S)} load profile={dict(sorted(prof.items()))}")
    print(f"  Theorem P bound on #constant-load directions: q-1-q/C = {q-1-q/C:.2f}")
    for k, c, Naff, M in out:
        if k == ('const',):
            print(f"  constant-load: max #pure directions on one line = {c}")
        else:
            thr = None if M is None else M + 2
            print(f"  d={k[0]} r={k[1]}: max |D| = {c}   (BBM needs |D| >= M+2 = {thr})")
