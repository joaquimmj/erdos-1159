"""Plugs the actual type counts of a real set into the extended system of verify_o.py, using verify_o.py's own column/row code:
every point type must be an admitted column, all equalities hold, and every Delta_w inequality holds.
usage: python3 check_known_o.py file p"""
import sys
f, p = sys.argv[1], int(sys.argv[2]); sys.argv = [sys.argv[0], str(p)]
import verify_o as V
from geom import load, structure
S = load(f, p); pts, size, v = structure(S, p); s = len(S)
t = tuple(sum(1 for L in pts if size[L] == i) for i in (1, 2, 3, 4))
k = max(v[P][3] for P in S)
cols = set(V.columns(s, t, k, True))
assert all(v[P][0] >= 1 for P in S), 'not minimal'
for P in pts: assert ((P in S)*1, v[P]) in cols, ('type not admitted', P, v[P])
lhs = [0]*len(V.eq_rhs(s, t))
for P in pts:
    for i, r in enumerate(V.eq_rows(int(P in S), v[P])): lhs[i] += r
assert lhs == V.eq_rhs(s, t)
used = []
for w in (2, 3, 4):
    if V.applies(s, w):
        val = sum(v[P][w-1]*v[P][0] for P in S); bound = t[w-1]*V.beta(s, t, w)
        assert val >= bound, (w, val, bound); used.append((w, val, bound))
print(f'{f}: s={s} t={t} k={k}: all {len(pts)} point types admitted (Lemma P, Delta_1), equalities hold; Delta_w (w, lhs, bound): {used}')
