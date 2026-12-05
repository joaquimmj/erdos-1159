"""Helpers for tomo14 tests: point types, affine frames with three chosen points of L_inf, group normalisation."""
import itertools, random
from frame import norm, pts, dot, cross, frame
def lines(p): return pts(p)          # dual coordinates
def types(S, p):
    """type (inS, (v1..v4)) of every point; lines meeting S in 0 or > 4 points are rejected"""
    S = set(S); PT = pts(p); L = lines(p)
    size = {l: sum(1 for P in S if dot(l, P, p) == 0) for l in L}
    assert all(1 <= x <= 4 for x in size.values())
    ty = {}
    for P in PT:
        v = [0] * 4
        for l in L:
            if dot(l, P, p) == 0: v[size[l] - 1] += 1
        ty[P] = (int(P in S), tuple(v))
    return ty, size
def direction(Q, af, p, PT):
    """direction index of the point Q of L_inf in the affine frame af: slope m -> m, vertical -> p"""
    R = next(P for P in PT if af(P) is not None)
    l = cross(R, Q, p)
    a = [af(P) for P in PT if dot(l, P, p) == 0 and af(P) is not None]
    (a1, b1), (a2, b2) = a[0], a[1]
    if a1 == a2: return p
    return (b2 - b1) * pow(a2 - a1, -1, p) % p
def vec(A, p, d):
    if d == p: return tuple(sum(1 for b in range(p) if (c, b) in A) for c in range(p))
    return tuple(sum(1 for a in range(p) if (a, (d * a + c) % p) in A) for c in range(p))
def prof(v): return tuple(v.count(z) for z in range(5))
def gmap(A, p, be, g, h): return {((be * a + g) % p, (be * b + h) % p) for a, b in A}
def normalise(A, p, n1, n2):
    """image of A under the map (a,b) -> (be a + g, be b + h) minimising (vec n1, vec n2) lexicographically"""
    best = None
    for be in range(1, p):
        for g in range(p):
            for h in range(p):
                B = gmap(A, p, be, g, h); key = (vec(B, p, n1), vec(B, p, n2))
                if best is None or key < best[0]: best = (key, B)
    return best[1]
def is_lexmin_agl(v, p):
    return all(v <= tuple(v[(pow(be, -1, p) * (c - e)) % p] for c in range(p)) for be in range(1, p) for e in range(p))
def is_lexmin_tr(v, p): return all(v <= v[d:] + v[:d] for d in range(p))
def affine_model(S, p, L, Xv, X0, X1, O):
    """frame: L_inf = L, Xv -> vertical, X0 -> slope 0, X1 -> slope 1, O -> origin.
    returns A (affine part of S), dirs {Q: direction} for the points Q of L"""
    af = frame(X0, X1, Xv, O, p); PT = pts(p)
    A = {af(P) for P in S if af(P) is not None}
    dirs = {Q: direction(Q, af, p, PT) for Q in PT if dot(L, Q, p) == 0}
    assert dirs[Xv] == p and dirs[X0] == 0 and dirs[X1] == 1 and len(set(dirs.values())) == p + 1
    return A, dirs
def write_input(p, N, ntags, profs, mss, n1, n2):
    """profs[d] = list of (tag, counts0..4)"""
    s = f"{p} {N} {ntags}\n"
    for d in range(p + 1):
        s += f"{len(profs[d])}\n" + "".join(f"{t} {' '.join(map(str, c))}\n" for t, c in profs[d])
    s += f"{len(mss)}\n" + "".join(" ".join(map(str, m)) + "\n" for m in mss)
    return s + f"{n1} {n2}\n"
