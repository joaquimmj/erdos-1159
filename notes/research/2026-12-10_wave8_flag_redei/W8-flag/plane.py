"""PG(2,p), p prime: points, lines, incidence; statistics of a cap-4 blocking set."""
import itertools
from collections import Counter


def pg(p):
    pts = []
    for a in range(p):
        for b in range(p):
            pts.append((a, b, 1))
    for a in range(p):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    idx = {P: i for i, P in enumerate(pts)}
    lines = []
    for L in pts:  # dual coordinates
        lines.append(frozenset(i for i, P in enumerate(pts)
                               if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % p == 0))
    on = [[] for _ in pts]
    for li, L in enumerate(lines):
        for x in L:
            on[x].append(li)
    return pts, idx, lines, on


def read_set(path, idx, p):
    S = []
    for ln in open(path):
        if ln.startswith('#') or not ln.strip():
            continue
        v = tuple(int(t) % p for t in ln.split())
        # normalise
        for k in (2, 1, 0):
            if v[k]:
                inv = pow(v[k], p - 2, p)
                v = tuple(c * inv % p for c in v)
                break
        S.append(idx[v])
    return S


def stats(p, S, plane=None):
    """all counting data used by the MILP, from an actual set."""
    pts, idx, lines, on = plane or pg(p)
    q = p
    N = len(pts)
    Sset = set(S)
    ty = [len(L & Sset) for L in lines]
    assert min(ty) >= 1 and max(ty) <= 4, (min(ty), max(ty))
    t = Counter(ty)
    prof = []
    for x in range(N):
        a = [0] * 5
        for li in on[x]:
            a[ty[li]] += 1
        prof.append(tuple(a[1:]))
    xin = Counter(prof[x] for x in S)
    zout = Counter(prof[x] for x in range(N) if x not in Sset)
    # line profiles B[s][j] for type>=2
    ylines = Counter()
    for li, L in enumerate(lines):
        b = [0] * 4
        for x in L & Sset:
            for m in on[x]:
                if m != li:
                    b[ty[m] - 1] += 1
        ylines[(ty[li], tuple(b))] += 1
    # triangles: ordered triples of distinct non-concurrent lines, pattern (V12,V13,V23)
    inter = {}
    nl = len(lines)
    T = Counter()
    for l1 in range(nl):
        for l2 in range(nl):
            if l2 == l1:
                continue
            v12 = next(iter(lines[l1] & lines[l2]))
            for l3 in range(nl):
                if l3 == l1 or l3 == l2 or v12 in lines[l3]:
                    continue
                v13 = next(iter(lines[l1] & lines[l3]))
                v23 = next(iter(lines[l2] & lines[l3]))
                T[((ty[l1], ty[l2], ty[l3]), (int(v12 in Sset), int(v13 in Sset), int(v23 in Sset)))] += 1
    return dict(t=t, xin=xin, zout=zout, y=ylines, T=T, s=len(S))
