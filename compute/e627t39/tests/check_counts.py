"""Exact (integer) checks of the counting steps in NOTE.md, stdlib only.
Part 1: case 6-27 of PG(2,13). The t-vectors with t4 in {39,40} (the only ones D's certificates leave), and:
  t4=39: brute-force enumeration of ALL nonnegative integer type counts compatible with (E0),(E1) for v4 and the
         (E2) equation sum_P C(v4,2) = C(t4,2) -> unique: one S-point of type (1,0,13,0), 26 of type (4,0,4,6),
         39 outside points with v4=1 and 117 with v4=3.
  t4=40: sum_{P in S} v4 = 160 with v4 <= 6 on 27 points -> v4 >= 4 on S.
Part 2: soundness of (E0)-(E3) as literal identities on Klein's 21-set of PG(2,11), the PG(2,7) test sets, and random sets.
"""
import itertools, random, glob
from math import comb
from gen_cube import plane, norm, t_solutions
p, s, k = 13, 27, 6
T = {t[3]: t for t in t_solutions(p, s)}
assert T[39] == (105, 0, 39, 39) and T[40] == (104, 3, 36, 40)
# ---- t4 = 39 ----
t = T[39]
# S-point types (v1..v4): sum=14, v2+2v3+3v4=26, v1>=1, v4<=6; with t2=0 => v2=0
Stypes = [v for v in itertools.product(range(15), repeat=4) if sum(v) == 14 and v[1] + 2*v[2] + 3*v[3] == 26 and v[0] >= 1 and v[3] <= k and v[1] == 0]
Otypes = [v for v in itertools.product(range(15), repeat=4) if sum(v) == 14 and v[0] + 2*v[1] + 3*v[2] + 4*v[3] == 27 and v[1] == 0]
assert sorted(Stypes) == [(1, 0, 13, 0), (2, 0, 10, 2), (3, 0, 7, 4), (4, 0, 4, 6)], Stypes
assert sorted(Otypes) == [(8, 0, 5, 1), (9, 0, 2, 3)], Otypes
sols = []
for a in itertools.product(range(28), repeat=4):          # counts of S-types with v4 = 0,2,4,6
    if sum(a) != 27 or 2*a[1] + 4*a[2] + 6*a[3] != 4*t[3]: continue
    for u in range(157):                                   # outside: u with v4=1, w with v4=3
        w = 156 - u
        if u + 3*w + 4*t[3] != 14*t[3]: continue          # (E1) over all points
        if a[1]*1 + a[2]*6 + a[3]*15 + w*3 != comb(t[3], 2): continue   # (E2)
        sols.append((a, u, w))
assert sols == [((1, 0, 0, 26), 39, 117)], sols
print('6-27, t=(105,0,39,39): unique count solution', sols[0])
# (E3) for j=4 on each line type: sum_{Q in l} v4(Q) = 39 + 13[l is a 4-secant]; S-points on l: P0 (v4=0), A (v4=6);
# outside points have v4 in {1,3}: #u + 3 #w = rest, #u + #w = 14 - |l cap S|  ->  #u per line type
for name, i, sv4, ucount in [('L0', 1, 0, 0), ('line through P0, not L0', 3, 12, 3), ('4-secant', 4, 24, 1),
                             ('3-secant not through P0', 3, 18, 6), ('tangent at a point of A', 1, 6, 3)]:
    rest, n = 39 + 13*(i == 4) - sv4, 14 - i
    sol = [(uu, n - uu) for uu in range(n + 1) if uu + 3*(n - uu) == rest]
    assert sol == [(ucount, n - ucount)], (name, sol)
print('6-27, t4=39: per-line numbers of u-points (v4=1 outside points) as used by gen627a.py --u: OK')
# ---- t4 = 40 ----
t = T[40]
assert 4*t[3] == 160 and s*k - 160 == 2
print('6-27, t=(104,3,36,40): sum_S (6 - v4) = 2, so v4 >= 4 on S')
# ---- general vlo used by gen_t: v4 >= max(s-1-2p, k - (k s - 4 t4)) ----
# ---- Part 2: identities on actual sets ----
def check_set(S, p, need_minimal):
    pts, idx, lines = plane(p); N = len(pts)
    cnt = [sum(pts[i] in S for i in L) for L in lines]
    t = [cnt.count(i) for i in range(p + 2)]
    v = {P: [sum(1 for li, L in enumerate(lines) if idx[P] in L and cnt[li] == i) for i in range(p + 2)] for P in pts}
    for P in pts:
        assert sum(v[P]) == p + 1
        if P in S: assert sum((i - 1)*v[P][i] for i in range(p + 2)) == len(S) - 1
        else: assert sum(i*v[P][i] for i in range(p + 2)) == len(S)
        if need_minimal and P in S: assert v[P][1] >= 1
    for i in range(p + 2):
        assert sum(v[P][i] for P in pts) == (p + 1)*t[i]                         # (E1)
        assert sum(v[P][i] for P in S) == i*t[i]
        for j in range(p + 2):
            lhs = sum(v[P][i]*v[P][j] for P in pts) if i != j else sum(comb(v[P][i], 2) for P in pts)
            assert lhs == (t[i]*t[j] if i != j else comb(t[i], 2))               # (E2)
            for li, L in enumerate(lines):                                       # (E3)
                if cnt[li] == i: assert sum(v[pts[q]][j] for q in L) == t[j] + p*(i == j)
    return t
def load(f, p): return {norm(list(map(int, l.split())), p) for l in open(f) if l.strip() and not l.startswith('#')}
print('Klein q=11:', check_set(load('/home/user/erdos-1159/results/q11_cap4.txt', 11), 11, True)[:5])
for f in sorted(glob.glob('/home/user/erdos-1159/results/test_sets/q7_*.txt')):
    print(f.split('/')[-1], check_set(load(f, 7), 7, False)[:5])
random.seed(0)
for q in (5, 7):
    pts = plane(q)[0]
    for _ in range(5): check_set(set(random.sample(pts, random.randint(3, len(pts) - 3))), q, False)
print('(E0)-(E3) hold on all test sets; all checks passed')
