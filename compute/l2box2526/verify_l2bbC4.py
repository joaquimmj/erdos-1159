"""Copy of compute/c724_l2box/verify_l2bbT4.py generalised to s = 24, 25, 26 (compute/l2box2526/README.md); checks
files written by l2bbC4.py (and by l2bbT4.py / l2bbT.py at s = 24).
Independent exact checker (stdlib only, Fraction) for certificate files written by l2bb.py.
Setting: S a minimal cap-4 blocking set of PG(2,p), |S| = s, spectrum t, case k (every S-point on <= k 4-secants,
some S-point on exactly k).  x_a = #points of type a = (in S?, v1..v4).
Level 1 (double counting, rows exactly as verify_l2.py): M x = r, g.x >= 1, x >= 0 integer, and x_a <= s (S-types),
x_a <= N-s (outside types) since the rows 'in S' and 'not in S' sum to s and N-s.
 (P) presolve bound [q,'U',y,z], z <= 0:  x_q = w.x + y.r + z g.x with w = e_q - M^T y - z g, so
     x_q <= max_{box} w.x + y.r + z  (g.x >= 1, z <= 0), floor taken since x_q is an integer.
     [q,'L',y,z], z >= 0: x_q >= min_{box} w.x + y.r + z, ceil taken.  Applied in order; each uses the current box.
 (T) binary tree over boxes: node {'v':q,'m':m} splits into x_q <= m and x_q >= m+1 (a partition of the integer box).
     leaf {'f':[y,z]}, z >= 0: for x in box with M x = r, g.x >= 1: y.r + z <= y.Mx + z g.x = (M^T y + z g).x
       <= max_box (M^T y + z g).x; so max_box < y.r + z proves the box has no solution.
     leaf {'e':1}: the box is empty. leaf {'p':x}: box = {x} and x violates level 1. leaf {'x':i}: box = {xs[i]}
     and xs[i] satisfies level 1. Hence xs lists every integer level-1 solution.
 (L2) for each listed x: y_c = #lines with composition c = (line type i, multiset of point types on the line), only
     types a with x_a > 0 occur. Admissible: i S-points, p+1-i outside points, every point on it has v_i >= 1, and
     sum over its points of v_j = t_j + p[i=j] (every other line meets it in exactly one point).
     Equations: sum_{c of type i} y_c = t_i;  sum_{c of type j} n_a(c) y_c = v_j(a) x_a (flags (point, line of type j));
     a != b: sum_c n_a n_b y_c = x_a x_b, sum_c C(n_a,2) y_c = C(x_a,2) (two distinct points lie on exactly one line).
     Also 0 <= y_c <= t_{i(c)}.  Certificate u: w = A^T u; sum_c max(w_c,0) t_{i(c)} < u.b contradicts u.b = w.y.
Cube types (derived here from p and s only): at p = 13 and s in {24, 25, 26} let i be the line size with
|A| = s - i = 22 = p + 3*3 (i = 2, 3, 4); the cube type is c = (10,0,0,3) + e_i, i.e. (10,1,0,3), (10,0,1,3), (10,0,0,4).
An outside point R of type c lies on c_i (= 1, 1, 4) i-secants; for each such secant l the other 13 lines through R
are 10 tangents and 3 four-secants (at s = 26: the other three of its four 4-secants), so they meet A = S minus l
in 1 or 4 points: R is a cube direction of l (lemmaT.py). Lemma T statement used with TMAX: every i-secant carries at
most TMAX cube directions. Hence (filter) a line composition of type i with more than TMAX outside points of type c is
not admissible, and (root bound) counting pairs (R of type c, i-secant through R): c_i x_c <= TMAX t_i.
(B4) s = 24: files with "t4box" (env T4BOX=1) start from the box with x_(10,1,0,3) <= TMAX t2 (compute/c724_l2box).
(B5) s = 25: files with "cubebox": x_(10,0,1,3) <= TMAX t3.   (B6) s = 26: "cubebox": x_(10,0,0,4) <= floor(TMAX t4 / 4).
The bound is recomputed here from p, s, t and TMAX and only compared with the recorded value.
TMAX: the file's "tmax" (s = 25, 26); at s = 24 t4box / t2 (TMAX * t2 is what l2bbT4.py/l2bbC4.py record); a file with
neither (l2bbT.py at s = 24, no root bound) takes TMAX from the environment. If env TMAX is set it must agree.
Root split: several files for the same (p,k,s,t) may be given; each carries 'split': [q, m, 'a'|'b'] and its tree
covers only x_q <= m ('a') or x_q >= m+1 ('b') of its own presolved box (each file's presolve bounds are valid for
every solution on their own). The two sides of one (q, m) together cover all integers, so the files together list
every solution.
Files with "lemmas": 1 (all files of one case must agree) are CONDITIONAL on Lemma P and Lemma Delta
(results/counting/polynomial/NOTE.md sections 2-3), re-derived here from the statements: S-types must satisfy
 (P1) v2+v3+v4 <= e+1, (P2) v3+v4 <= e if p does not divide e, else v3+v4 <= e-1 or v2 = 0, (P3) v4 <= e-1 if p does
 not divide e(e-1), else v4 <= e-2 or v3 = 0 (e = s-p-1), and Delta_1: v1 >= beta_1 when Delta applies to w = 1
 (a tangent through the point exists by minimality); and an admissible composition of type w, where Delta applies
 (0 <= s-w-p <= p-2 and s < 3p+3-2w), must have sum over its S-points of v1 >= beta_w(s,t) =
 t3 + 2 t4 + (w-1)(w-2) - w(s-p-2) - e_w(e_w-1), e_w = s-w-p.
usage: python3 verify_l2bb.py cert.json [cert_b.json]"""
import sys, json, itertools, os
from fractions import Fraction as F
from math import comb, floor, ceil
sys.setrecursionlimit(100000)
FILES = [json.load(open(f)) for f in sys.argv[1:]]
D = FILES[0]; p, k, s, t = D['p'], D['k'], D['s'], tuple(D['t']); N = p*p+p+1
assert all((E['p'], E['k'], E['s'], tuple(E['t'])) == (p, k, s, t) for E in FILES)
def path(E):  # list of [q, m, side]; a single [q, m, side] is accepted too
    sp = E.get('split') or []
    return [sp] if sp and not isinstance(sp[0], list) else sp
def complete(paths):
    """the split paths must form a complete binary partition tree (every split has both sides)"""
    if all(len(x) == 0 for x in paths): return len(paths) == 1
    if any(len(x) == 0 for x in paths) or len({tuple(x[0][:2]) for x in paths}) != 1: return False
    A = [x[1:] for x in paths if x[0][2] == 'a']; B = [x[1:] for x in paths if x[0][2] == 'b']
    return len(A) + len(B) == len(paths) and A and B and complete(A) and complete(B)
assert complete([path(E) for E in FILES]), 'bad split'
LEM = bool(D.get('lemmas')); assert all(bool(E.get('lemmas')) == LEM for E in FILES)
def app(w): e = s - w - p; return 0 <= e <= p - 2 and s < 3*p + 3 - 2*w
def beta(w): e = s - w - p; return t[2] + 2*t[3] + (w-1)*(w-2) - w*(s-p-2) - e*(e-1)
def lemP(v):
    v1, v2, v3, v4 = v; e = s - p - 1
    if not v2 + v3 + v4 <= e + 1: return False
    if e % p != 0 and not v3 + v4 <= e: return False
    if e % p == 0 and not (v3 + v4 <= e - 1 or v2 == 0): return False
    if (e*(e-1)) % p != 0 and not v4 <= e - 1: return False
    if (e*(e-1)) % p == 0 and not (v4 <= e - 2 or v3 == 0): return False
    return not (app(1) and v1 < beta(1))
assert sum(t) == N and sum((i+1)*t[i] for i in range(4)) == (p+1)*s and sum((i+1)*i*t[i] for i in range(4)) == s*(s-1)
T = [(1, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1 and v[3] <= k and (not LEM or lemP(v))] \
  + [(0, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0]+2*v[1]+3*v[2]+4*v[3] == s]
assert all([(a, tuple(v)) for a, v in E['types']] == T for E in FILES), 'type list differs'
n = len(T)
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
R = [row(*a) for a in T]; m = len(rhs)
g = [int(a[0] == 1 and a[1][3] == k) for a in T]
def W(y, z): return [sum(y[a]*R[q][a] for a in range(m) if R[q][a]) + z*g[q] for q in range(n)]
def bmax(w, lo, hi): return sum(c*(hi[q] if c > 0 else lo[q]) for q, c in enumerate(w) if c)
def level1(x): return all(sum(R[q][a]*x[q] for q in range(n)) == rhs[a] for a in range(m)) and any(g[q]*x[q] for q in range(n))
def propagate(lo, hi):
    """Bound propagation (integer x >= 0): row a gives c_q x_q = r_a - sum_{other} c x, so
    x_q <= floor((r_a - sum_{other} c lo)/c_q) and x_q >= ceil((r_a - sum_{other} c hi)/c_q); g.x >= 1 needs some
    g_q = 1 with hi_q >= 1.  Repeated until nothing changes; returns None if the box becomes empty."""
    lo, hi = list(lo), list(hi)
    while True:
        old = (lo[:], hi[:])
        for a in range(m):
            rowlo, rowhi = lo[:], hi[:]  # values the totals were computed from (stale totals stay valid bounds)
            tl = sum(R[j][a]*lo[j] for j in range(n)); th = sum(R[j][a]*hi[j] for j in range(n))  # totals at row start
            for q in range(n):
                c = R[q][a]
                if c == 0: continue
                rest_lo = tl - c*rowlo[q]
                rest_hi = th - c*rowhi[q]
                hi[q] = min(hi[q], (rhs[a] - rest_lo)//c)
                lo[q] = max(lo[q], -((rest_hi - rhs[a])//c))
                if lo[q] > hi[q]: return None
        if not any(g[q] and hi[q] >= 1 for q in range(n)): return None
        if (lo, hi) == old: return lo, hi
CUBE = {}  # line size i -> cube type, from p and s only (docstring)
if p == 13 and s in (24, 25, 26):
    for i in range(1, 5):
        if s - i - p == 9: c = [10, 0, 0, 3]; c[i-1] += 1; CUBE[i] = (0, tuple(c))
assert len(CUBE) <= 1
TM = {E.get('tmax') for E in FILES}; assert len(TM) == 1, 'files disagree on tmax'
TB = FILES[0].get('t4box'); assert all(E.get('t4box') == TB for E in FILES)
CB = FILES[0].get('cubebox'); assert all(E.get('cubebox') == CB for E in FILES)
assert TB is None or s == 24, 't4box only at s = 24'; assert CB is None or s in (25, 26), 'cubebox only at s = 25, 26'
TMAX, = TM; ENVT = os.environ.get('TMAX')
if TMAX is None and TB is not None:
    assert t[1] > 0 and TB % t[1] == 0; TMAX = TB // t[1]
if TMAX is None:
    assert ENVT is not None or not CUBE, 'TMAX: not in the file, set env TMAX'; TMAX = int(ENVT) if ENVT is not None else 99
assert isinstance(TMAX, int) and TMAX >= 0
if ENVT is not None: assert int(ENVT) == TMAX, f'env TMAX={ENVT} differs from the certificate TMAX={TMAX}'
assert CUBE or (TB is None and CB is None and 'tmax' not in FILES[0]), 'cube data in a file without a cube frame'
if CUBE and s != 24: assert FILES[0].get('tmax') is not None, 'l2bbC4.py records tmax at s = 25, 26'
BOX = None
if TB is not None or CB is not None:
    (ib, cb), = CUBE.items(); BOX = (TMAX * t[ib-1]) // cb[1][ib-1]  # c_i x_c <= TMAX t_i
    assert BOX == (TB if s == 24 else CB), f'recorded root bound {TB if s == 24 else CB} != TMAX t_i / c_i = {BOX}'
def presolved(D):
    lo = [0]*n; hi = [s if a[0] else N-s for a in T]
    if BOX is not None:  # (B4)/(B5)/(B6) root bound c_i x_c <= TMAX t_i, recomputed above
        qT = T.index(cb); hi[qT] = min(hi[qT], BOX)
    for q, kind, y, z in D['presolve']:
        y = [F(v) for v in y]; z = F(z); yr = sum(a*b for a, b in zip(y, rhs))
        w = [-v for v in W(y, z)]; w[q] += 1
        if kind == 'U': assert z <= 0; hi[q] = min(hi[q], floor(bmax(w, lo, hi) + yr + z))
        else: assert kind == 'L' and z >= 0; lo[q] = max(lo[q], ceil(-bmax([-v for v in w], lo, hi) + yr + z))
    return lo, hi
cnt = {'f': 0, 'e': 0, 'p': 0, 'x': 0, 'i': 0}
def walk(nd, lo, hi):
    if any(a > b for a, b in zip(lo, hi)): cnt['e'] += 1; return
    pr = propagate(lo, hi)
    if pr is None: cnt['i'] += 1; return
    lo, hi = pr
    if 'v' in nd:
        q, mm = nd['v'], nd['m']
        h2 = hi[:]; h2[q] = min(hi[q], mm); l2 = lo[:]; l2[q] = max(lo[q], mm+1)
        walk(nd['a'], lo, h2); walk(nd['b'], l2, hi); return
    assert 'e' not in nd and 'i' not in nd, 'claimed empty box is not empty'
    if 'f' in nd:
        y = [F(v) for v in nd['f'][0]]; z = F(nd['f'][1]); assert z >= 0
        assert bmax(W(y, z), lo, hi) < sum(a*b for a, b in zip(y, rhs)) + z; cnt['f'] += 1; return
    if 'p' in nd: assert lo == hi == nd['p'] and not level1(lo); cnt['p'] += 1; return
    i = nd['x']; assert lo == hi == xs[i]['x'] and level1(lo); seen[i] += 1; cnt['x'] += 1
ALLX = []
for D in FILES:
    lo, hi = presolved(D)
    for q, mm, side in path(D):
        if side == 'a': hi[q] = min(hi[q], mm)
        else: lo[q] = max(lo[q], mm+1)
    xs = D['xs']; seen = [0]*len(xs)
    walk(D['tree'], lo, hi)
    assert all(v == 1 for v in seen), 'every listed x must appear exactly once in the tree'
    ALLX += xs
xs = ALLX

def comps(sup):
    """admissible compositions, enumerated by choosing a count for each present type in turn"""
    out = []
    for i in range(1, 5):
        if t[i-1] == 0: continue
        tg = [t[j] + (p if j == i-1 else 0) for j in range(4)]
        ty = [a for a in sup if a[1][i-1] >= 1]
        def rec(j, nS, nO, sm, acc):
            if nS > i or nO > p+1-i or any(a > b for a, b in zip(sm, tg)): return
            if j == len(ty):
                if i in CUBE and sum(1 for a in acc if a == CUBE[i]) > TMAX: return   # Lemma T filter (docstring)
                if nS == i and nO == p+1-i and sm == tg and not (LEM and app(i) and sum(a[1][0] for a in acc if a[0] == 1) < beta(i)):
                    out.append((i, tuple(acc)))
                return
            a = ty[j]; c = 0
            while True:
                rec(j+1, nS + c*a[0], nO + c*(1-a[0]), [u + c*v for u, v in zip(sm, a[1])], acc + [a]*c)
                c += 1
                if nS + c*a[0] > i or nO + c*(1-a[0]) > p+1-i or any(u + c*v > b for u, v, b in zip(sm, a[1], tg)): break
        rec(0, 0, 0, [0, 0, 0, 0], [])
    return out

nu = nsol = 0; surv = []; CC = {}
for e in xs:
    x = e['x']
    if 'u' not in e: surv.append(e); continue
    sup = sorted(T[q] for q in range(n) if x[q]); xd = {T[q]: x[q] for q in range(n) if x[q]}
    if tuple(sup) not in CC: CC[tuple(sup)] = comps(sup)
    C = CC[tuple(sup)]
    rows, b = [], []
    for i in range(1, 5): rows.append([int(c[0] == i) for c in C]); b.append(t[i-1])
    for a in sup:
        for j in range(1, 5): rows.append([c[1].count(a) if c[0] == j else 0 for c in C]); b.append(a[1][j-1]*xd[a])
    for a, bb in itertools.combinations_with_replacement(sup, 2):
        rows.append([comb(c[1].count(a), 2) if a == bb else c[1].count(a)*c[1].count(bb) for c in C]); b.append(comb(xd[a], 2) if a == bb else xd[a]*xd[bb])
    u = [F(v) for v in e['u']]; assert len(u) == len(rows)
    w = [sum(u[r]*rows[r][c] for r in range(len(rows)) if rows[r][c]) for c in range(len(C))]
    assert sum(max(wc, 0)*t[C[c][0]-1] for c, wc in enumerate(w)) < sum(a*bb for a, bb in zip(u, b)), 'level-2 certificate fails'
    nu += 1
print(f'p={p} k={k} s={s} t={t}: {n} types, {[len(E["presolve"]) for E in FILES]} presolve bounds, {len(FILES)} file(s), tree leaves {cnt}; '
      f'{len(xs)} integer level-1 type vectors, {nu} level-2 certificates verified exactly, {len(surv)} not certified')
print('CONDITIONAL ON LEMMA P AND LEMMA DELTA' if LEM else 'unconditional (no lemma filters)')
if CUBE:
    (ib, cb), = CUBE.items()
    st = ('proved (Lemma T + T4, results/counting/lemmaT/README.md)' if s == 24 and TMAX >= 3 else
          'Lemma T hand bound (TMAX = 6, s = 25, 26; not yet reviewed by hand)' if TMAX >= 6 else
          f'CONDITIONAL ON TMAX = {TMAX} AT s = {s} (not proved in the repository)')
    print(f'Lemma T: at most TMAX = {TMAX} outside points of type {cb[1]} on a {ib}-secant: {st}')
    print((f'root bound ({"B4" if s == 24 else "B5" if s == 25 else "B6"}): {cb[1][ib-1]}*x_{cb[1]} <= TMAX*t{ib} -> x <= {BOX}'
           if BOX is not None else 'no root bound'))
else: print('no cube frame (no Lemma T filter, no root bound)')
print('CASE IMPOSSIBLE (k,s,t4) =', (k, s, t[3]) if not surv else 'NO: survivors remain')
