"""Facts for q = 13, (k, s, t4) = (7, 26, 36) (NOTE.md §1).  Exact integer / rational arithmetic, stdlib only.
usage: python3 compute/c726_t36/facts726.py [--verify]
Files (in compute/c726_t36/l2/, copied from the scratch runs of compute/l2box2526/item.py on 2026-12-06):
  p13_k7_s26_t36_T99.json  lemma-free level-1/level-2 certificate (TMAX = 99: Lemma T filter and root bound vacuous);
                           sha256 prefix 5222c7f2cee148de; item_T99.txt = the item.py output (VERIFIER-OK, 21 SURV lines)
  p13_k7_s26_t36_T4.json   TMAX = 4 (409bf1f6e8cde610, 15 survivors), p13_k7_s26_t36_T3.json TMAX = 3 (d6922cf726583bb3,
                           1 survivor): information only, no fact used below depends on them.
--verify re-runs compute/l2box2526/verify_l2bbC4.py (stdlib, exact) on the three files.
Tiers (what each fact needs):
 0  : the spectrum and the hand argument t2 = 1 => every point lies on <= 1 two-secant (two lines through a point are
      distinct lines), checked here by enumeration of the point types;
 A  : all level-1 integer vectors (double counting); A3: each has >= 18 outside points of type (10,0,0,4) (frame D).  Recomputed here INDEPENDENTLY (exact Gaussian elimination over
      the 13 types allowed by tier 0 + bounded enumeration of the free variables) and compared with the certificate's
      39 vectors (which l2bbC4.py found by an LP branch and bound and verify_l2bbC4.py certified complete);
 B0 : the 21 level-2 survivors of the lemma-free certificate (exactly verified level-2 certificates for the other 18
      vectors, verify_l2bbC4.py; no Lemma T, no Lemma P / Delta, no BB86)."""
import sys, os, json, itertools, hashlib, subprocess
from fractions import Fraction as F
p, k, s, t4 = 13, 7, 26, 36; N = p*p + p + 1
D = os.path.dirname(os.path.abspath(__file__)); L2 = os.path.join(D, 'l2')

# ---------------- tier 0: spectrum and point types
ts = []
for t3 in range(N + 1):
    r2 = s*(s-1) - 6*t3 - 12*t4
    if r2 < 0 or r2 % 2: continue
    t2 = r2 // 2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
    if t1 >= 0 and t1 + t2 + t3 + t4 == N: ts.append((t1, t2, t3, t4))
assert ts == [(110, 1, 36, 36)]; t = ts[0]
assert k*s - 4*t4 == 38                                                   # deficit sum_{P in S} (k - v4(P)) = 38
# all types (as l2bbC4.setup, lemma-free): S-point (v1 >= 1 by minimality, v4 <= k), outside point
T = [(1, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1 and v[3] <= k] \
  + [(0, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0]+2*v[1]+3*v[2]+4*v[3] == s]
assert len(T) == 41
T0 = [a for a in T if a[1][1] <= t[1]]                                     # v2 <= t2 = 1
S0 = [v for b, v in T0 if b]; O0 = [v for b, v in T0 if not b]
assert S0 == [(1,1,12,0), (2,0,11,1), (2,1,9,2), (3,0,8,3), (3,1,6,4), (4,0,5,5), (4,1,3,6), (5,0,2,7)]
assert O0 == [(8,0,6,0), (8,1,4,1), (9,0,3,2), (9,1,1,3), (10,0,0,4)]
assert [v for v in S0 if v[3] == k] == [(5,0,2,7)]                         # 0a: every S-point with v4 = 7 has type (5,0,2,7)
assert all((v[1] == 1) == (v[3] % 2 == 0) for v in S0)                     # 0b: on S, v2 = 1 <=> v4 even
assert all((v[1] == 1) == (v[3] % 2 == 1) for v in O0)                     # 0c: outside, v2 = 1 <=> v4 odd (1 or 3)
assert {v[3] for v in O0 if v[1] == 0} == {0, 2, 4}
print(f't = {t} (unique); deficit 38; tier 0 S-types {S0}; outside types {O0}')
print('  0a: v4 = 7 on S => type (5,0,2,7) (so P0 has 5 tangents, 0 2-secants, 2 3-secants, 7 4-secants)')
print('  0b/0c: the 2 points of S on the unique 2-secant are the S-points with even v4; the 12 outside points on it have')
print('         v4 in {1,3}; every other outside point has v4 in {0,2,4}')

# ---------------- level-1 rows (as l2bbC4.setup)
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
R = [row(*a) for a in T]
level1 = lambda x: all(sum(R[q][a]*x[q] for q in range(len(T))) == rhs[a] for a in range(len(rhs))) \
    and any(x[q] for q in range(len(T)) if T[q][0] == 1 and T[q][1][3] == k)
# rows force x = 0 on the types with v2 >= 2 (the row sum_P C(v2,2) = C(t2,2) = 0 has nonnegative coefficients)
iC = 2 + 8 + 4                                                            # index of the row C(v2, 2)  (i = j = 1)
assert rhs[iC] == 0 and all((R[q][iC] > 0) == (T[q][1][1] >= 2) for q in range(len(T)))

# ---------------- tier A: independent enumeration over the 13 tier-0 types
idx0 = [T.index(a) for a in T0]; n0 = len(idx0); m = len(rhs)
A = [[F(R[q][a]) for q in idx0] + [F(rhs[a])] for a in range(m)]
piv = []; r = 0
for c in range(n0):                                                        # reduced row echelon form, exact
    pr = next((i for i in range(r, m) if A[i][c] != 0), None)
    if pr is None: continue
    A[r], A[pr] = A[pr], A[r]; A[r] = [v / A[r][c] for v in A[r]]
    for i in range(m):
        if i != r and A[i][c] != 0: A[i] = [a - A[i][c]*b for a, b in zip(A[i], A[r])]
    piv.append(c); r += 1
assert all(all(v == 0 for v in A[i]) for i in range(r, m))                  # consistent
free = [c for c in range(n0) if c not in piv]
bound = lambda c: s if T0[c][0] else N - s
XA = []
last = free[-1]   # the last free variable: its range is cut out exactly by the pivot inequalities (pivot value >= 0)
for fv in itertools.product(*[range(bound(c) + 1) for c in free[:-1]]):
    lo, hi = F(0), F(bound(last))
    for i in range(r):
        a = A[i][n0] - sum(A[i][c]*v for c, v in zip(free, fv)); b = -A[i][last]   # pivot value = a + b*y >= 0
        if b > 0: lo = max(lo, -a / b)
        elif b < 0: hi = min(hi, a / -b)
        elif a < 0: hi = F(-1)
    for y in range(-((-lo.numerator) // lo.denominator), hi.numerator // hi.denominator + 1):
        x0 = [0]*n0
        for c, v in zip(free, fv + (y,)): x0[c] = v
        ok = True
        for i, c in enumerate(piv):
            v = A[i][n0] - sum(A[i][cc]*x0[cc] for cc in free)
            if v.denominator != 1 or v < 0: ok = False; break
            x0[c] = int(v)
        if not ok: continue
        x = [0]*len(T)
        for c, q in enumerate(idx0): x[q] = x0[c]
        if level1(x): XA.append(x)
print(f'A: rank {r} on {n0} types, {len(free)} free variables; {len(XA)} integer level-1 vectors (independent enumeration)')
Sty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 1}
Oty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 0}
nS = lambda x, f: sum(c for v, c in Sty(x).items() if f(v))
nO = lambda x, f: sum(c for v, c in Oty(x).items() if f(v))
rng = lambda X, f: (min(map(f, X)), max(map(f, X)))

# ---------------- certificate files
def load(name, sha):
    raw = open(os.path.join(L2, name), 'rb').read(); assert hashlib.sha256(raw).hexdigest()[:16] == sha, name
    d = json.loads(raw); assert (d['p'], d['k'], d['s'], tuple(d['t'])) == (p, k, s, t) and [(a, tuple(v)) for a, v in d['types']] == T
    assert all(('u' in e) != ('sol' in e) for e in d['xs'])               # every vector: certified (u) or survivor (sol)
    return d
def survlines(name, item='7-26-36'):
    L = [l.strip() for l in open(os.path.join(L2, name)) if l.startswith(f'SURV {item} ')]
    H = [l.split() for l in open(os.path.join(L2, name)) if l.startswith(f'SURVHASH {item} ')]
    assert H and H[0][2] == f'n={len(L)}' and H[0][4] == 'sha256=' + hashlib.sha256('\n'.join(L).encode()).hexdigest()[:16]
    X = []
    for i, l in enumerate(L):
        f = l.split(); assert f[2] == str(i); x = [0]*len(T)
        for qc in f[3].split(','): q, c = map(int, qc.split(':')); x[q] = c
        X.append(x)
    return X
d99 = load('p13_k7_s26_t36_T99.json', '5222c7f2cee148de'); assert d99['tmax'] == 99 and d99['cubebox'] == 891 >= N - s   # vacuous
assert 'VERIFIER-OK' in open(os.path.join(L2, 'item_T99.txt')).read()
X99 = [e['x'] for e in d99['xs']]
assert sorted(map(tuple, X99)) == sorted(map(tuple, XA)), 'certificate level-1 list != independent enumeration'
SV = [e['x'] for e in d99['xs'] if 'sol' in e]; assert len(SV) == 21
assert sorted(map(tuple, SV)) == sorted(map(tuple, survlines('item_T99.txt')))
for x in XA:
    S, O = Sty(x), Oty(x)
    assert set(S) <= set(S0) and set(O) <= set(O0)
    assert sum(c*(k - v[3]) for v, c in S.items()) == 38 and sum(c for v, c in S.items() if v[1] == 1) == 2
    assert sum(c for v, c in O.items() if v[1] == 1) == 12
print('  A facts: S-types', sorted({v for x in XA for v in Sty(x)}), '; #(v4=7) in', rng(XA, lambda x: nS(x, lambda v: v[3] == 7)),
      '; min v4 on S', min(v[3] for x in XA for v in Sty(x)), '; min v1 on S', min(v[0] for x in XA for v in Sty(x)),
      '; #outside v4>=3 in', rng(XA, lambda x: nO(x, lambda v: v[3] >= 3)))
# ---------------- tier B0: lemma-free level-2 survivors
ST = [(2,1,9,2), (3,0,8,3), (3,1,6,4), (4,0,5,5), (4,1,3,6), (5,0,2,7)]
assert sorted({v for x in SV for v in Sty(x)}) == ST                         # B0a: S-types among these 6
assert min(v[3] for v in ST) == 2 and min(v[0] for v in ST) == 2            # B0b: v4 >= 2 and v1 >= 2 on S
assert rng(XA, lambda x: nS(x, lambda v: v[3] == 7)) == (6, 12)             # A1: 6..12 S-points with v4 = 7 (tier A)
assert rng(XA, lambda x: nO(x, lambda v: v[3] >= 3)) == (29, 33)            # A2: 29..33 outside points with v4 >= 3 (tier A)
assert rng(XA, lambda x: Oty(x).get((10, 0, 0, 4), 0)) == (18, 27)        # A3: >= 18 outside points of type (10,0,0,4) (tier A): D exists
assert rng(SV, lambda x: Oty(x).get((10, 0, 0, 4), 0)) == (21, 27)
assert rng(SV, lambda x: nS(x, lambda v: v[3] == 2)) == (0, 1)
print(f'B0 (21 lemma-free survivors, SURVHASH ok, = the uncertified entries): S-types {ST}')
print('  v4 >= 2 and v1 >= 2 on S (A: v4 >= 0, v1 >= 1); A1: #(v4 = 7) in 6..12; A2: #outside v4 >= 3 in 29..33;'
      ' A3: #outside of type (10,0,0,4) in 18..27 (B0: 21..27), so a point D of type (10,0,0,4) exists; outside types',
      sorted({v for x in SV for v in Oty(x)}))
# ---------------- information: TMAX = 4, 3 (not used)
for name, sha, item, n in (('p13_k7_s26_t36_T4.json', '409bf1f6e8cde610', 'item_T4.txt', 15), ('p13_k7_s26_t36_T3.json', 'd6922cf726583bb3', 'item_T3.txt', 1)):
    dd = load(name, sha); XX = [e['x'] for e in dd['xs']]; SS = [e['x'] for e in dd['xs'] if 'sol' in e]
    assert sorted(map(tuple, XX)) == sorted(map(tuple, XA)) and len(SS) == n and sorted(map(tuple, SS)) == sorted(map(tuple, survlines(item)))
    assert set(map(tuple, SS)) <= set(map(tuple, SV))
    print(f'  (info, not used) TMAX = {dd["tmax"]}: {n} survivors, a subset of the 21; S-types', sorted({v for x in SS for v in Sty(x)}))
if '--verify' in sys.argv:
    V = os.path.join(D, '../l2box2526/verify_l2bbC4.py')
    for name in ('p13_k7_s26_t36_T99.json', 'p13_k7_s26_t36_T4.json', 'p13_k7_s26_t36_T3.json'):
        o = subprocess.run([sys.executable, V, os.path.join(L2, name)], capture_output=True, text=True)
        assert o.returncode == 0, o.stderr[-500:]; print(f'  verify_l2bbC4.py {name}: ' + ' | '.join(o.stdout.split(chr(10))[:2]))
print('all assertions passed')
