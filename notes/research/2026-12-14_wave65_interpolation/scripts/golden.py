"""The 'golden bound' is FALSE: outside the window k < p the squared-multiplicity inequality has no content.

W-multiset of a blocking set S of PG(2,p): weight y_L - 1 on every line L.  It covers every point off S exactly
T = s - p - 1 times and every point of S exactly T + p times; total weight T p + s - 1 on the affine lines when the line
at infinity is a tangent, so the excess is k = s - 1 >= p.  If Corollary G2 (sum of squared weights <= (2t+1)k - t) were
valid there, it would give  sum_L (y_L - 1)^2 <= (2T+1)(s-1) - T,  i.e.  s >= (p + 2 + sqrt(5p^2 - 4p))/2 ~ 1.618 p
for every blocking set without a tangent-free point.  The projective triangle (s = 3(p+1)/2) violates it for p >= 11
(with the multi-factor allowance (2T+m)(s-1), m <= 3: for p >= 31).
Usage: python3 -B golden.py > ../out/golden.txt"""
import numpy as np
from core import *

def triangle(p):
    sq = sorted(set(a * a % p for a in range(1, p)))
    return normalise([(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [(0, 1, (-s) % p) for s in sq] + [((-s) % p, 0, 1) for s in sq] + [(1, (-s) % p, 0) for s in sq], p)

for p in (7, 11, 13, 19, 31, 43, 61):
    S = triangle(p); lines = all_points(p)
    ld = loads(p, S, lines); s = len(S); T = s - p - 1
    assert ld.min() >= 1
    w = ld - 1
    a = pencil_counts(p, lines, lines, np.zeros(len(lines), dtype=np.int64), 1)       # sanity: p+1 lines per point
    assert (a == p + 1).all()
    inc_cover = np.zeros(len(lines), dtype=np.int64)
    for i in range(0, len(lines), 500):
        inc = ((lines[i:i + 500] @ lines.T) % p == 0)
        inc_cover[i:i + 500] = inc @ w
    inS = np.array([tuple(int(c) for c in P) in set(S) for P in lines])
    assert (inc_cover[~inS] == T).all() and (inc_cover[inS] == T + p).all()
    lhs = int((w * w).sum()); rhs1 = (2 * T + 1) * (s - 1) - T; rhs3 = (2 * T + 3) * (s - 1)
    print(f"p={p:3d} s={s:3d} T={T:3d}: exact T-fold off S: True; sum (y-1)^2 = {lhs}; (2T+1)(s-1)-T = {rhs1} "
          f"({'holds' if lhs <= rhs1 else 'VIOLATED'}); (2T+3)(s-1) = {rhs3} ({'holds' if lhs <= rhs3 else 'VIOLATED'}); "
          f"max load {int(ld.max())}; excess k = s-1 = {s-1} >= p")
