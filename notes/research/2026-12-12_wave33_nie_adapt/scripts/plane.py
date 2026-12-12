#!/usr/bin/env python3
"""PG(2,q) incidence for q prime (own arithmetic, homogeneous coordinates) and, for q = 9, 27,
the wave-25 plane builder (read-only import, relative path), plus witness loaders.

Plane object: N, q, lines (list of tuples of point ids), pts_on (point -> list of line ids),
inc (N x N uint8 numpy incidence, rows = lines)."""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))
W25 = os.path.join(REPO, 'notes', 'research', '2026-12-12_wave25_nondesarguesian')


def _norm(v, p):
    for i in (2, 1, 0):
        if v[i] % p:
            inv = pow(v[i], p - 2, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError


class Plane:
    def __init__(self, q, lines, coords=None):
        self.q = q
        self.lines = [tuple(L) for L in lines]
        self.N = N = len(lines)
        assert N == q * q + q + 1
        self.pts_on = [[] for _ in range(N)]
        for j, L in enumerate(self.lines):
            for x in L:
                self.pts_on[x].append(j)
        self.inc = np.zeros((N, N), dtype=np.uint8)
        for j, L in enumerate(self.lines):
            self.inc[j, list(L)] = 1
        self.coords = coords
        if coords is not None:
            self.idx = {c: i for i, c in enumerate(coords)}

    def loads(self, S):
        v = np.zeros(self.N, dtype=np.int64)
        v[list(S)] = 1
        return self.inc.astype(np.int64) @ v


def prime_plane(p):
    pts = []
    for a in range(p):
        for b in range(p):
            pts.append((a, b, 1))
    for a in range(p):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    lines = []
    for L in pts:
        lines.append(tuple(i for i, P in enumerate(pts)
                           if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % p == 0))
    return Plane(p, lines, pts)


def w25_plane(name):
    sys.path.insert(0, W25)
    import planes  # wave-25 builder, read only
    lines = planes.build(name)
    q = len(lines[0]) - 1
    return Plane(q, lines)


def get_plane(q):
    if q in (9, 25, 27, 16, 49):
        return w25_plane('PG%d' % q)
    return prime_plane(q)


def load_coord_set(P, path):
    S = set()
    for ln in open(path):
        if ln.startswith('#') or not ln.strip():
            continue
        v = tuple(int(x) for x in ln.split())
        S.add(P.idx[_norm(v, P.q)])
    return S


def load_index_set(path):
    S = set()
    for ln in open(path):
        if ln.startswith('#') or not ln.strip():
            continue
        S |= set(map(int, ln.split()))
    return S


WITNESS = {  # (q, C) -> (kind, relative path from repo root)
    (7, 4): ('coord', 'results/q7_cap4.txt'),
    (11, 4): ('coord', 'results/q11_cap4.txt'),
    (13, 5): ('coord', 'results/q13_cap5.txt'),
    (17, 5): ('coord', 'results/q17_cap5.txt'),
    (9, 4): ('index', 'notes/research/2026-12-12_wave25_nondesarguesian/witnesses/PG9_c4.txt'),
    (27, 4): ('index', 'notes/research/2026-12-12_wave25_nondesarguesian/witnesses/PG27_c4.txt'),
}


def witness(P, q, C):
    kind, rel = WITNESS[(q, C)]
    path = os.path.join(REPO, rel)
    S = load_coord_set(P, path) if kind == 'coord' else load_index_set(path)
    ld = P.loads(S)
    assert ld.min() >= 1 and ld.max() <= C, (q, C, ld.min(), ld.max())
    return S


if __name__ == '__main__':
    for (q, C) in sorted(WITNESS):
        P = get_plane(q)
        S = witness(P, q, C)
        ld = P.loads(S)
        print(q, C, len(S), 'loads', np.bincount(ld).tolist())
