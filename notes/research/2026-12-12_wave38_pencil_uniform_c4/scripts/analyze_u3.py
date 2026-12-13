"""Analyse a pencil-uniform set (O=(0:1:0), all lines through O of load 3):
per-slope profiles t_k(m), defects e(m), the per-direction identity R(m) = 4q - 2e(m),
the per-point identities, the dual weighted defect set, and the direction spectrum of
all 2^q graph pieces (splits of the 2 affine points per vertical).
usage: analyze_u3.py q setfile"""
import sys, itertools
from collections import Counter
from plane import Plane

q, f = int(sys.argv[1]), sys.argv[2]
P = Plane(q)
F = P.F
S = set()
for line in open(f):
    if line.startswith('#') or not line.strip():
        continue
    S.add(P.point(tuple(int(t) for t in line.split()[:3])))
loads = [sum(1 for i in on if i in S) for on in P.L]
O = P.point((0, 1, 0))
assert O in S and all(loads[j] == 3 for j in P.through[O])
s = len(S)
print('q=%d |S|=%d (2q+3=%d)  t=%s' % (q, s, 2 * q + 3, dict(sorted(Counter(loads).items()))))
pen = set(P.through[O])
D = [j for j in range(P.N) if j not in pen and loads[j] in (2, 3)]
print('off-pencil defect lines: %d (2q=%d)' % (len(D), 2 * q))
A = [P.pts[i] for i in S if P.pts[i][2] == 1]
cols = {}
for (x, y, z) in A:
    cols.setdefault(x, []).append(y)
assert all(len(v) == 2 for v in cols.values()) and len(cols) == q
inf = sorted(P.pts[i] for i in S if P.pts[i][2] == 0 and i != O)
mS = [pt[0] for pt in inf]            # (m,1,0)?  points at infinity are (x,1,0) and (1,0,0)
# slope of affine line y = m x + b has point at infinity (1:m:0) ~ normalised
def inf_pt_of_slope(m):
    return P.point((1, m, 0))
slopes_in_S = [m for m in range(q) if inf_pt_of_slope(m) in S]
print('slopes with point at infinity in S:', slopes_in_S)
mul, add = F.mul, F.add
ok_R = True
erow = []
for m in range(q):
    nb = Counter()
    for (x, y, z) in A:
        b = F.sub[y][mul[m][x]]
        nb[b] += 1
    inS = m in slopes_in_S
    tot = [nb.get(b, 0) + int(inS) for b in range(q)]
    prof = Counter(tot)
    e = prof.get(2, 0) + prof.get(3, 0)
    R = sum(v * (v - 1) for v in nb.values())
    ok_R &= (R == 4 * q - 2 * e)
    erow.append(e)
    print('  slope %2d %s total-load profile %s  e=%d  R=%d  4q-2e=%d' % (
        m, '(inf pt in S)' if inS else '             ', dict(sorted(prof.items())), e, R, 4 * q - 2 * e))
print('identity R(m)=4q-2e(m) holds for all slopes:', ok_R, ' sum e =', sum(erow))
# per-point identities
bad = 0
for i in range(P.N):
    if i == O:
        continue
    lo = [loads[j] for j in P.through[i] if j != P.line_of_points(i, O)] if hasattr(P, 'line_of_points') else None
    break
# direction spectrum of graph pieces
xs = sorted(cols)
best = (-1, None)
hist = Counter()
for bits in itertools.product((0, 1), repeat=q):
    G = [(x, cols[x][b]) for x, b in zip(xs, bits)]
    det = set()
    for (x1, y1), (x2, y2) in itertools.combinations(G, 2):
        det.add(mul[F.sub[y2][y1]][F.inv[F.sub[x2][x1]]])
    nu = q - len(det)      # undetermined non-vertical slopes (vertical is undetermined anyway)
    hist[len(det)] += 1
    if nu > best[0]:
        best = (nu, bits)
print('graph pieces: histogram of |D_f| (determined slopes) over 2^q splits:', dict(sorted(hist.items())))
print('max number of undetermined non-vertical slopes over splits:', best[0], '(Redei/LS needs >= (q-1)/2 to bite:', (q - 1) / 2, ')')
