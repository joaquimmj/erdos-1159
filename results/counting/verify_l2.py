"""Independent exact check (stdlib only, Fraction) of a level-2 certificate file from cert_l2.py.
Setting: S minimal cap-4 blocking set of PG(2,p), |S|=s, spectrum t, case k (every S-point on <= k 4-secants, one on k).
x_a = #points of type a = (in S?, v1..v4). Level 1 (all double counts): rows of verify_certs.py, M x = r, g x >= 1.
 A. For each type q, (yU,zU): sum_a yU_a M_a + ... certifies x_q <= U_q; (yL,zL) certifies x_q >= L_q (else 0).
    [x_q = e_q.x <= (M^T y - z g).x = y.r - z g.x <= y.r - z, since x >= 0, z >= 0, g.x >= 1; similarly for L.]
 B. All integer x in the box with M x = r and g x >= 1 are listed (re-enumerated here by a pruned DFS; all row
    coefficients are >= 0, so pruning on partial sums is exhaustive).
 C. Level 2: y_c = #lines with composition c = (line type i, multiset of point types on it). Then
    sum_{c of type i} y_c = t_i;  sum_{c of type j} n_a(c) y_c = v_j(a) x_a;  for types a != b: sum_c n_a n_b y_c = x_a x_b,
    sum_c C(n_a,2) y_c = C(x_a,2)  (two distinct points lie on exactly one line). A line of type i carries i S-points,
    p+1-i outside points, and sum_{Q on it} v_j(Q) = t_j + p[i=j] (every other line meets it once). A Farkas vector u
    (A^T u <= 0, b.u > 0) shows no y >= 0 exists. Hence the case (k,s,t) is impossible.
usage: python3 verify_l2.py cert.json"""
import sys, json, itertools
from fractions import Fraction as F
from math import comb, floor, ceil, prod
D = json.load(open(sys.argv[1])); p, k, s, t = D['p'], D['k'], D['s'], tuple(D['t']); N = p*p+p+1
assert sum(t) == N and sum((i+1)*t[i] for i in range(4)) == (p+1)*s and sum((i+1)*i*t[i] for i in range(4)) == s*(s-1)
T = [(1, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1 and v[3] <= k] \
  + [(0, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0]+2*v[1]+3*v[2]+4*v[3] == s]
def row(b, v):
    R = [b, 1-b]
    for i in range(4): R += [v[i], v[i]*b]
    for i in range(4):
        for j in range(i, 4): R.append(v[i]*(v[i]-1)//2 if i == j else v[i]*v[j])
    return R
rhs = [s, N-s]
for i in range(4): rhs += [(p+1)*t[i], (i+1)*t[i]]
for i in range(4):
    for j in range(i, 4): rhs.append(t[i]*(t[i]-1)//2 if i == j else t[i]*t[j])
g = lambda b, v: int(b == 1 and v[3] == k)
R = {a: row(*a) for a in T}

def solutions(cols, rhs, lo, hi):
    """All integer x with lo<=x<=hi and sum_q x_q cols[q] == rhs, by DFS (every coefficient is >= 0, so a partial sum
    above rhs, or a reachable range missing rhs, prunes soundly)."""
    n, m = len(cols), len(rhs)
    assert all(c >= 0 for col in cols for c in col)
    mx = [[0]*m for _ in range(n+1)]; mn = [[0]*m for _ in range(n+1)]
    for i in range(n-1, -1, -1):
        mx[i] = [a + c*hi[i] for a, c in zip(mx[i+1], cols[i])]; mn[i] = [a + c*lo[i] for a, c in zip(mn[i+1], cols[i])]
    out, x = [], [0]*n
    def rec(i, ps):
        if any(p + a > r or p + b < r for p, a, b, r in zip(ps, mn[i], mx[i], rhs)): return
        if i == n: out.append(list(x)); return
        for v in range(lo[i], hi[i]+1):
            x[i] = v; rec(i+1, [p + c*v for p, c in zip(ps, cols[i])])
    rec(0, [0]*m)
    return out
bd = {(int(e['type'][0]), tuple(e['type'][1])): e for e in D['bounds']}
assert set(bd) == set(T), 'bounds must cover every type'
U, L = {}, {}
for q in T:
    e = bd[q]; y = [F(a) for a in e['yU']]; z = y[-1]; y = y[:-1]
    assert z >= 0 and all(sum(a*b for a, b in zip(y, R[j])) - z*g(*j) >= (j == q) for j in T)
    U[q] = floor(sum(a*b for a, b in zip(y, rhs)) - z); L[q] = 0
    if e['yL']:
        y = [F(a) for a in e['yL']]; z = y[-1]; y = y[:-1]
        assert z >= 0 and all(sum(a*b for a, b in zip(y, R[j])) + z*g(*j) <= (j == q) for j in T)
        L[q] = max(0, ceil(sum(a*b for a, b in zip(y, rhs)) + z))
    assert U[q] == e['U'] and L[q] == e['L']
sup = [(b, tuple(w)) for b, w in D['sup']]  # generator's order (fixes the row order of u)
assert sorted(sup) == sorted(q for q in T if U[q] >= 1)
xs = []
for vals in solutions([R[q] for q in sup], rhs, [L[q] for q in sup], [U[q] for q in sup]):
    x = dict(zip(sup, vals))
    if all(sum(R[q][a]*x[q] for q in sup) == rhs[a] for a in range(len(rhs))) and any(g(*q) and x[q] for q in sup): xs.append(x)
assert len(xs) == D['n_x'] == len(D['farkas'])
tg = lambda i: [t[j] + (p if j == i-1 else 0) for j in range(4)]
C = [(i, ms+mo) for i in range(1, 5) if t[i-1] for ms in itertools.combinations_with_replacement([q for q in sup if q[0]], i)
     for mo in itertools.combinations_with_replacement([q for q in sup if not q[0]], p+1-i) if all(sum(q[1][j] for q in ms+mo) == tg(i)[j] for j in range(4))]
key = lambda x: tuple(x[q] for q in sup)
assert sorted(map(key, xs)) == sorted(tuple(fc['x']) for fc in D['farkas']), 'certificate x-list != re-enumerated x-list'
done = 0
for fc in D['farkas']:
    x = dict(zip(sup, fc['x']))
    rows, b = [], []
    for i in range(1, 5): rows.append([int(c[0] == i) for c in C]); b.append(t[i-1])
    for a in sup:
        for j in range(1, 5): rows.append([c[1].count(a) if c[0] == j else 0 for c in C]); b.append(a[1][j-1]*x[a])
    for a, bb in itertools.combinations_with_replacement(sup, 2):
        rows.append([comb(c[1].count(a), 2) if a == bb else c[1].count(a)*c[1].count(bb) for c in C]); b.append(comb(x[a], 2) if a == bb else x[a]*x[bb])
    u = [F(v) for v in fc['u']]; assert len(u) == len(rows)
    assert all(sum(u[a]*rows[a][c] for a in range(len(rows)) if rows[a][c]) <= 0 for c in range(len(C)))
    assert sum(ua*ba for ua, ba in zip(u, b)) > 0
    done += 1
print(f'p={p} k={k} s={s} t={t}: {len(T)} types, box over {len(sup)} types, {len(xs)} integer type vectors, {len(C)} compositions; '
      f'{done} level-2 Farkas certificates verified exactly => case impossible')
