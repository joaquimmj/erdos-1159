"""Copy of compute/c724_l2box/l2bbT4.py (= compute/l2T24/l2bbT.py + root bound (B4)), generalised from s = 24 to
s = 24, 25, 26 at p = 13 by cube_line(s) (compute/l2box2526/README.md):
  * Lemma T filter in the level-2 compositions: an i-secant composition with more than TMAX outside points of the cube
    type CUBE[i] is dropped (s = 24: i = 2, (10,1,0,3), exactly as before; s = 25: i = 3, (10,0,1,3); s = 26: i = 4,
    (10,0,0,4));
  * env T4BOX=1: root bound  c_i * x_(0,CUBE[i]) <= TMAX * t_i  (c_i = CUBE[i][i-1] = number of i-secants through a
    cube-type point: 1 at s = 24, 25, 4 at s = 26), i.e. x <= floor(TMAX t_i / c_i).
At s = 24 the certificate is byte-identical to the one of l2bbT4.py (key "t4box", no other new key). At s = 25, 26 the
file also records "tmax" (TMAX used by the filter) and, with T4BOX=1, "cubebox" (the root bound value).
Generator: level-1 branch-and-bound enumeration of integer type vectors + level-2 Farkas certificates.
Setting/rows exactly as verify_l2.py.  Output JSON is checked by verify_l2bb.py (stdlib, Fraction).
Certificate pieces (all checked exactly by the verifier; floats here only *propose* multipliers):
  presolve: list of [q, 'U'|'L', y(list), z]  -- bound x_q <= U or x_q >= L valid on the current box;
  tree: {'f': [y, z]} (level-1 infeasible on box) | {'v': q, 'm': m, 'a': tree(x_q<=m), 'b': tree(x_q>=m+1)} | {'x': i}
  xs[i]: integer x (on sup) with M x = r, g x >= 1, plus level-2 certificate {'u': [...]} or {'sol': ...} (survivor).
usage: P=13 python3 l2bb.py k s t4 out.json [maxx]"""
import sys, os, json, itertools, time
import numpy as np
from fractions import Fraction as F
from math import comb, floor, ceil
from scipy.optimize import linprog

p = int(os.environ.get('P', 13)); N = p*p+p+1
SCREEN = bool(os.environ.get('SCREEN')); CACHE = {}; COMPS = {}
# LEMMAS=1: S-types restricted by Lemma P and Delta_1, line compositions of type w (where Lemma Delta applies) must have
# sum of v1 over their S-points >= beta_w (results/counting/polynomial/NOTE.md sections 2-3; same code in verify_l2bb.py)
LEMMAS = bool(os.environ.get('LEMMAS')); S_SIZE = None; CUBE = {}
TMAX = int(os.environ.get('TMAX', 99))
CUBE_S = (24, 25, 26)  # sizes s (at p = 13) where the frame |A| = |S minus l| = 22 = p + 3*3 has a cube type and TMAX is studied
def cube_line(s, p=p):
    """Lemma T frame: l an i-secant with |A| = s - i = p + 3f, f >= 1, 3f <= p-2. The cube directions on l are the outside
    points R on l whose other p lines meet A in 1 or 4 points; an outside point of type (p-f,0,0,f) + e_i is a cube
    direction on each of its i-secants. Returns {i: cube type}, restricted to f = 3 and p = 13, s in CUBE_S (the only
    frames with a TMAX statement): s=24 -> {2: (10,1,0,3)}, s=25 -> {3: (10,0,1,3)}, s=26 -> {4: (10,0,0,4)}; else {}."""
    out = {}
    if p != 13 or s not in CUBE_S: return out
    for i in range(1, 5):
        e = s - i - p
        if e > 0 and e % 3 == 0 and e <= p - 2 and e // 3 == 3:
            f = e // 3; v = [p - f, 0, 0, f]; v[i-1] += 1; out[i] = tuple(v)
    return out
def _applies(s, w): e = s - w - p; return 0 <= e <= p - 2 and s + 2*w < 3*p + 3
def _beta(s, t, w): e = s - w - p; return t[2] + 2*t[3] + (w-1)*(w-2) - w*(s-p-2) - e*(e-1)
def _point_ok(s, t, v):
    v1, v2, v3, v4 = v; e = s - p - 1
    if v2 + v3 + v4 > e + 1: return False
    if (v3 + v4 > e) if e % p else not (v3 + v4 <= e - 1 or v2 == 0): return False
    if (v4 > e - 1) if (e*(e-1)) % p else not (v4 <= e - 2 or v3 == 0): return False
    return not (_applies(s, 1) and v1 < _beta(s, t, 1))

def setup(k, s, t4):
    ts = []
    for t3 in range(N+1):
        r2 = s*(s-1) - 6*t3 - 12*t4
        if r2 < 0 or r2 % 2: continue
        t2 = r2//2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
        if t1 >= 0 and t1+t2+t3+t4 == N: ts.append((t1, t2, t3, t4))
    assert len(ts) == 1, ts
    t = ts[0]; global S_SIZE, CUBE; S_SIZE = s; CUBE = cube_line(s)
    T = [(1, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1 and v[3] <= k and (not LEMMAS or _point_ok(s, t, v))] \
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
    R = [row(*a) for a in T]
    g = [int(a[0] == 1 and a[1][3] == k) for a in T]
    return t, T, R, rhs, g

def boxmax(w, lo, hi):
    return sum(c*(hi[q] if c > 0 else lo[q]) for q, c in enumerate(w) if c)

class L1:
    def __init__(s, T, R, rhs, g):
        s.T, s.R, s.r, s.g = T, R, rhs, g
        s.n, s.m = len(T), len(rhs)
        s.M = np.array(R, float).T  # m x n
        s.Mi = [[R[q][a] for q in range(s.n)] for a in range(s.m)]

    def lp(s, lo, hi, obj=None):
        """phase-1 LP: min sum slacks (obj None) or min obj.x over feasible set. Returns (res, lam(m+1))."""
        n, m = s.n, s.m
        A = np.zeros((m+1, n + 2*m + 2))
        A[:m, :n] = s.M; A[:m, n:n+m] = np.eye(m); A[:m, n+m:n+2*m] = -np.eye(m)
        A[m, :n] = s.g; A[m, n+2*m] = -1; A[m, n+2*m+1] = 1
        b = np.array(list(s.r) + [1], float)
        c = np.zeros(n + 2*m + 2)
        if obj is None: c[n:] = 1; c[n+2*m] = 0
        bnds = [(lo[q], hi[q]) for q in range(n)] + [(0, None)]*(2*m+2)
        if obj is not None:
            c[:n] = obj; bnds = [(lo[q], hi[q]) for q in range(n)] + [(0, 0)]*(2*m) + [(0, None), (0, 0)]
        res = linprog(c, A_eq=A, b_eq=b, bounds=bnds, method='highs')
        return res

    def w_of(s, y, z):
        return [sum(y[a]*s.R[q][a] for a in range(s.m) if s.R[q][a]) + z*s.g[q] for q in range(s.n)]

    def farkas(s, lo, hi, res):
        lam = res.eqlin.marginals
        for sg in (1, -1):
            for D in (10**6, 10**9, 10**12):  # integer multipliers Y/D: exact integer check, stored as fractions
                Y = [round(sg*v*D) for v in lam[:s.m]]
                Z = max(0, round(sg*lam[s.m]*D))
                if boxmax(s.w_of(Y, Z), lo, hi) < sum(a*b for a, b in zip(Y, s.r)) + Z:
                    return [[str(F(v, D)) for v in Y], str(F(Z, D))]
        return None

    def prop(s, lo, hi):
        """interval propagation to the fixpoint on the rows M x = r (all coefficients >= 0) and g.x >= 1."""
        lo, hi = lo[:], hi[:]
        ch = True
        while ch:
            ch = False
            for a in range(s.m):
                mn = sum(s.Mi[a][q]*lo[q] for q in range(s.n)); mx = sum(s.Mi[a][q]*hi[q] for q in range(s.n))
                if mn > s.r[a] or mx < s.r[a]: return None
                for q in range(s.n):
                    c = s.Mi[a][q]
                    if not c: continue
                    h = lo[q] + (s.r[a] - mn)//c; l = hi[q] - (mx - s.r[a])//c
                    if h < hi[q]: mx -= c*(hi[q]-h); hi[q] = h; ch = True
                    if l > lo[q]: mn += c*(l-lo[q]); lo[q] = l; ch = True
                    if lo[q] > hi[q]: return None
            if not any(s.g[q] and hi[q] >= 1 for q in range(s.n)): return None
        return lo, hi

    def bound(s, q, lo, hi, kind):
        """kind 'U': max x_q; 'L': min x_q. Returns (value, cert) with exact check, or None."""
        c = np.zeros(s.n); c[q] = -1 if kind == 'U' else 1
        res = s.lp(lo, hi, c)
        if res.status != 0: return None
        lam = res.eqlin.marginals
        best = None
        for sg in (1, -1):
            for D in (10**6, 10**9):
                y = [F(sg*v).limit_denominator(D) for v in lam[:s.m]]
                z = F(sg*lam[s.m]).limit_denominator(D)
                val = bound_value(s, q, y, z, lo, hi, kind)
                if val is None: continue
                if best is None or (kind == 'U' and val < best[0]) or (kind == 'L' and val > best[0]):
                    best = (val, [q, kind, [str(v) for v in y], str(z)])
        return best

def bound_value(s, q, y, z, lo, hi, kind):
    """x_q = (e_q - M^T y - z g).x + y.r + z g.x.  'U' needs z<=0 (g.x>=1), 'L' needs z>=0."""
    if (kind == 'U' and z > 0) or (kind == 'L' and z < 0): return None
    w = [-v for v in s.w_of(y, z)]; w[q] += 1
    yr = sum(a*b for a, b in zip(y, s.r))
    if kind == 'U': return floor(boxmax(w, lo, hi) + yr + z)
    return ceil(-boxmax([-v for v in w], lo, hi) + yr + z)

def presolve(L, lo, hi, rounds=3):
    cert = []
    for _ in range(rounds):
        ch = False
        for q in range(L.n):
            if lo[q] == hi[q]: continue
            for kind in ('U', 'L'):
                b = L.bound(q, lo, hi, kind)
                if b is None: continue
                if kind == 'U' and b[0] < hi[q]: hi[q] = max(b[0], lo[q] - 1); cert.append(b[1]); ch = True
                if kind == 'L' and b[0] > lo[q]: lo[q] = min(b[0], hi[q] + 1); cert.append(b[1]); ch = True
                if lo[q] > hi[q]: return cert, False
        if not ch: break
    return cert, True

def combined_system(L, t, lo, hi):
    """S-part fixed (lo=hi on S-types). Variables: y_c (compositions over present types) then x_b (outside types with
    hi>0, in [lo,hi]). Rows (in this order): level-1 rows with S-part moved right; line-type counts; flags for every
    present type (sorted); S-S pairs (combinations_with_replacement of sorted present S-types); S-outside pairs (a S, b
    outside, both sorted). Outside-outside pairs are dropped (quadratic)."""
    T = L.T
    PS = sorted(T[q] for q in range(L.n) if T[q][0] == 1 and lo[q] > 0)
    PO = sorted(T[q] for q in range(L.n) if T[q][0] == 0 and hi[q] > 0)
    qi = {T[q]: q for q in range(L.n)}
    xa = {a: lo[qi[a]] for a in PS}
    C = compositions(p, t, PS + PO)
    nC, nO = len(C), len(PO)
    rows, b = [], []
    for a in range(L.m):
        rows.append([0]*nC + [L.R[qi[o]][a] for o in PO]); b.append(L.r[a] - sum(L.R[qi[c]][a]*xa[c] for c in PS))
    for i in range(1, 5): rows.append([int(c[0] == i) for c in C] + [0]*nO); b.append(t[i-1])
    for a in sorted(PS + PO):
        for j in range(1, 5):
            r = [c[1].count(a) if c[0] == j else 0 for c in C] + [0]*nO
            if a[0]: b.append(a[1][j-1]*xa[a])
            else: r[nC + PO.index(a)] = -a[1][j-1]; b.append(0)
            rows.append(r)
    for a, a2 in itertools.combinations_with_replacement(PS, 2):
        rows.append([comb(c[1].count(a), 2) if a == a2 else c[1].count(a)*c[1].count(a2) for c in C] + [0]*nO)
        b.append(comb(xa[a], 2) if a == a2 else xa[a]*xa[a2])
    for a in PS:
        for o in PO:
            r = [c[1].count(a)*c[1].count(o) for c in C] + [0]*nO; r[nC + PO.index(o)] = -xa[a]; rows.append(r); b.append(0)
    vlo = [0]*nC + [lo[qi[o]] for o in PO]; vhi = [t[c[0]-1] for c in C] + [hi[qi[o]] for o in PO]
    return rows, b, vlo, vhi

def bounded_farkas(rows, b, vlo, vhi):
    """A v = b, vlo <= v <= vhi. Returns integer-scaled u (as fraction strings) with max_box (A^T u).v < u.b, else None
    ('feasible' if the phase-1 LP is feasible)."""
    if not rows[0]: return None
    A = np.array(rows, float); m, n = A.shape
    Aeq = np.hstack([A, np.eye(m), -np.eye(m)])
    res = linprog(np.r_[np.zeros(n), np.ones(2*m)], A_eq=Aeq, b_eq=np.array(b, float),
                  bounds=[(l, h) for l, h in zip(vlo, vhi)] + [(0, None)]*(2*m), method='highs')
    if res.status != 0: return None
    if res.fun < 1e-7: return 'feasible'
    lam = res.eqlin.marginals
    cols = [[(a, rows[a][c]) for a in range(m) if rows[a][c]] for c in range(n)]
    for sg in (1, -1):
        for D in (10**6, 10**9, 10**12):
            u = [round(sg*v*D) for v in lam]
            w = [sum(u[a]*v for a, v in col) for col in cols]
            if sum(wc*(vhi[c] if wc > 0 else vlo[c]) for c, wc in enumerate(w) if wc) < sum(x*y for x, y in zip(u, b)):
                return [str(F(v, D)) for v in u]
    return None

class HP:
    """phase-1 LP with highspy, built once; per node only the column bounds change (warm start)."""
    def __init__(s, L, lo, hi):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pylib'))
        import highspy
        s.L = L; n, m = L.n, L.m; s.h = h = highspy.Highs(); h.setOptionValue('output_flag', False)
        inf = highspy.kHighsInf
        nc = n + 2*m + 2
        cost = [0.0]*n + [1.0]*(2*m) + [0.0, 1.0]
        clo = [float(v) for v in lo] + [0.0]*(2*m+2); chi = [float(v) for v in hi] + [inf]*(2*m+2)
        h.addVars(nc, np.array(clo), np.array(chi))
        h.changeColsCost(nc, np.arange(nc, dtype=np.int32), np.array(cost))
        for a in range(m):
            idx = [q for q in range(n) if L.Mi[a][q]] + [n+a, n+m+a]
            val = [float(L.Mi[a][q]) for q in range(n) if L.Mi[a][q]] + [1.0, -1.0]
            h.addRow(float(L.r[a]), float(L.r[a]), len(idx), np.array(idx, dtype=np.int32), np.array(val))
        idx = [q for q in range(n) if L.g[q]] + [n+2*m, n+2*m+1]; val = [1.0]*(len(idx)-2) + [-1.0, 1.0]
        h.addRow(1.0, 1.0, len(idx), np.array(idx, dtype=np.int32), np.array(val))
        s.n = n
    def lp(s, lo, hi):
        h = s.h
        h.changeColsBounds(s.n, np.arange(s.n, dtype=np.int32), np.array(lo, float), np.array(hi, float))
        h.run()
        sol = h.getSolution(); info = h.getInfo()
        class R: pass
        r = R(); r.status = 0; r.fun = info.objective_function_value
        r.x = np.array(sol.col_value); r.eqlin = R(); r.eqlin.marginals = np.array(sol.row_dual)
        return r

def enumerate_x(L, lo, hi, maxx, stats, t=None):
    xs = []
    hp = HP(L, lo, hi) if not os.environ.get('NOHP') else L
    def rec(lo, hi):
        stats['nodes'] += 1
        if stats["nodes"] % int(os.environ.get("PROG", 2000)) == 0: print(f"   ... {stats['nodes']} nodes, {len(xs)} x, surv {stats.get('surv',0)}, comb {stats.get('cok',0)}/{stats.get('comb',0)}", flush=True)
        if any(l > h for l, h in zip(lo, hi)): return {'e': 1}
        pr = L.prop(lo, hi)
        if pr is None: return {'i': 1}
        lo, hi = pr
        if all(l == h for l, h in zip(lo, hi)): return point(lo)
        if t is not None and all(lo[q] == hi[q] for q in range(L.n) if L.T[q][0] == 1):
            stats['comb'] = stats.get('comb', 0) + 1
            cf = bounded_farkas(*combined_system(L, t, lo, hi))
            if isinstance(cf, list): stats['cok'] = stats.get('cok', 0) + 1; return {'c': cf}
        res = hp.lp(lo, hi)
        infeas = res.status != 0 or res.fun > 1e-7
        if infeas:
            f = L.farkas(lo, hi, res)
            if f is not None: return {'f': f}
            if all(l == h for l, h in zip(lo, hi)): return point(lo)
        if all(l == h for l, h in zip(lo, hi)): return point(lo)
        x = res.x[:L.n]
        open_s = [q for q in range(L.n) if lo[q] < hi[q] and L.T[q][0] == 1]
        cand = open_s if (t is not None and open_s) else [q for q in range(L.n) if lo[q] < hi[q]]
        fr = [(abs(x[q] - round(x[q])), q) for q in cand]
        d, q = max(fr)
        if d > 1e-6: m = floor(x[q])
        else:
            q = max((hi[q]-lo[q], q) for q in cand)[1]
            m = min(round(x[q]), hi[q]-1)
        h2 = hi[:]; h2[q] = m; l2 = lo[:]; l2[q] = m+1
        return {'v': q, 'm': m, 'a': rec(lo, h2), 'b': rec(l2, hi)}
    def point(x):
        if all(sum(L.R[q][a]*x[q] for q in range(L.n)) == L.r[a] for a in range(L.m)) and any(L.g[q] and x[q] for q in range(L.n)):
            xs.append(list(x))
            if len(xs) > maxx: raise OverflowError
            if SCREEN:  # screening: level 2 during enumeration, give up after FIRSTSURV LP-feasible x
                r = level2(L.t, {L.T[q]: x[q] for q in range(L.n) if x[q]}); CACHE[tuple(x)] = r
                if r[0] == 'sol':
                    stats['surv'] = stats.get('surv', 0) + 1
                    if stats['surv'] >= int(os.environ.get('FIRSTSURV', 10**9)): raise OverflowError('screen')
            return {'x': len(xs)-1}
        return {'p': list(x)}  # integer point violating level 1 (verifier re-checks)
    tree = rec(lo, hi)
    return tree, xs

def compositions(p, t, types_present):
    """All (i, ms, mo): line of type i, multiset of S-types ms (size i), outside multiset mo (size p+1-i), with
    sum_{Q on line} v_j(Q) = t_j + p[i=j] and every point on the line has v_i >= 1."""
    out = []
    for i in range(1, 5):
        if t[i-1] == 0: continue
        tg = tuple(t[j] + (p if j == i-1 else 0) for j in range(4))
        SA = [a for a in types_present if a[0] == 1 and a[1][i-1] >= 1]
        SB = [a for a in types_present if a[0] == 0 and a[1][i-1] >= 1]
        for ms in itertools.combinations_with_replacement(SA, i):
            rem = tuple(tg[j] - sum(a[1][j] for a in ms) for j in range(4))
            if min(rem) < 0: continue
            if LEMMAS and _applies(S_SIZE, i) and sum(a[1][0] for a in ms) < _beta(S_SIZE, t, i): continue
            for mo in multisets(SB, p+1-i, rem):
                if i in CUBE and sum(1 for a in mo if a[1] == CUBE[i]) > TMAX: continue  # Lemma T (lemmaT.py), README.md
                out.append((i, ms + mo))
    return out

def multisets(types, n, rem):
    res = []
    def rec(st, n, rem, acc):
        if n == 0:
            if all(r == 0 for r in rem): res.append(tuple(acc))
            return
        for j in range(st, len(types)):
            v = types[j][1]
            r2 = tuple(a - b for a, b in zip(rem, v))
            if min(r2) < 0: continue
            acc.append(types[j]); rec(j, n-1, r2, acc); acc.pop()
    rec(0, n, rem, [])
    return res

def level2_system(t, sup, x, C):
    rows, b = [], []
    for i in range(1, 5): rows.append([int(c[0] == i) for c in C]); b.append(t[i-1])
    for a in sup:
        for j in range(1, 5): rows.append([c[1].count(a) if c[0] == j else 0 for c in C]); b.append(a[1][j-1]*x[a])
    for a, bb in itertools.combinations_with_replacement(sup, 2):
        rows.append([comb(c[1].count(a), 2) if a == bb else c[1].count(a)*c[1].count(bb) for c in C]); b.append(comb(x[a], 2) if a == bb else x[a]*x[bb])
    return rows, b

def level2(t, x):
    """x: dict type->count (>0 only). Returns ('u', cert) or ('sol', y) ."""
    sup = sorted(x)
    key = (t, tuple(sup))
    if key not in COMPS: COMPS[key] = compositions(p, t, sup)
    C = COMPS[key]
    rows, b = level2_system(t, sup, x, C)
    if not C:  # no composition: infeasible iff some t_i>0 (always), u = e_i for a line type with t_i>0
        i = next(i for i in range(4) if t[i]); u = [0]*len(rows); u[i] = 1
        return 'u', [str(v) for v in u], 0
    A = np.array(rows, float); bb = np.array(b, float)
    ub = np.array([t[c[0]-1] for c in C], float)
    # phase 1: min sum slack, A y + s+ - s- = b, 0<=y<=ub
    m, n = A.shape
    Aeq = np.hstack([A, np.eye(m), -np.eye(m)])
    cst = np.r_[np.zeros(n), np.ones(2*m)]
    res = linprog(cst, A_eq=Aeq, b_eq=bb, bounds=[(0, u) for u in ub] + [(0, None)]*(2*m), method='highs')
    if res.fun < 1e-7:
        return 'sol', [[C[c][0], [[a[0], list(a[1])] for a in C[c][1]], round(float(res.x[c]), 6)] for c in range(n) if res.x[c] > 1e-9], len(C)
    lam = res.eqlin.marginals
    for sg in (1, -1):
        for D in (10**6, 10**9, 10**12):
            u = [round(sg*v*D) for v in lam]  # integer multipliers u/D, exact integer check
            w = [sum(u[a]*rows[a][c] for a in range(m) if rows[a][c]) for c in range(n)]
            if sum(max(wc, 0)*t[C[c][0]-1] for c, wc in enumerate(w)) < sum(ua*ba for ua, ba in zip(u, b)):
                return 'u', [str(F(v, D)) for v in u], len(C)
    return 'fail', None, len(C)

if __name__ == '__main__':
    k, s, t4, outf = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    maxx = int(sys.argv[5]) if len(sys.argv) > 5 else 20000
    t0 = time.time()
    t, T, R, rhs, g = setup(k, s, t4)
    L = L1(T, R, rhs, g); L.t = t
    lo = [0]*L.n; hi = [s if a[0] else N-s for a in T]
    assert len(CUBE) <= 1 and TMAX >= 0  # TMAX unset = 99: the filter and the root bound are vacuous
    BOX = None
    if os.environ.get('T4BOX'):  # README.md (B4)/(B5)/(B6): c_i x_(0,CUBE[i]) <= TMAX t_i (each cube-type point is a cube
        assert CUBE, 'root bound only for p = 13, s = 24, 25, 26'  # direction on each of its c_i i-secants, each
        (ib, cb), = CUBE.items(); BOX = (TMAX * t[ib-1]) // cb[ib-1]  # i-secant carries <= TMAX cube directions)
        qT = T.index((0, cb)); hi[qT] = min(hi[qT], BOX)
    pre, ok = presolve(L, lo, hi)
    out = {'p': p, 'k': k, 's': s, 't': list(t), 'types': [[a[0], list(a[1])] for a in T], 'presolve': pre}
    if LEMMAS: out['lemmas'] = 1
    if CUBE and s != 24: out['tmax'] = TMAX  # s = 24: no new key (byte-identical to l2bbT4.py)
    if BOX is not None: out['t4box' if s == 24 else 'cubebox'] = BOX
    if os.environ.get('SPLIT'):  # SPLIT="j:m:a,j2:m2:b,..." : a -> x_{type j} <= m, b -> >= m+1 (j = index in T)
        out['split'] = []
        for part in os.environ['SPLIT'].split(','):
            jq, jm, side = part.split(':'); jq, jm = int(jq), int(jm); out['split'].append([jq, jm, side])
            if side == 'a': hi[jq] = min(hi[jq], jm)
            else: lo[jq] = max(lo[jq], jm+1)
            ok = ok and lo[jq] <= hi[jq]
    stats = {'nodes': 0}
    if not ok:
        tree, xs = {'e': 1}, []
    else:
        try: tree, xs = enumerate_x(L, lo, hi, maxx, stats, t if os.environ.get('COMB') else None)
        except OverflowError as ex:
            if str(ex) == 'screen':
                print(f'k={k} s={s} t={t}: SCREEN: {stats["surv"]} level-2 LP-feasible x found during enumeration, stop')
                print(f'  level 2: 0 certified infeasible, {stats["surv"]} LP-feasible (survivors), 0 rounding failures [screen, enumeration incomplete]'); sys.exit(3)
            print(f'k={k} s={s} t={t}: more than {maxx} integer type vectors, abort'); sys.exit(2)
    print(f'k={k} s={s} t={t}: {L.n} types, presolve {len(pre)} bounds, box {[ (T[q], lo[q], hi[q]) for q in range(L.n) if hi[q] > 0 ][:0]} '
          f'nodes {stats["nodes"]}, combined-LP leaves {stats.get("cok",0)}/{stats.get("comb",0)}, {len(xs)} integer x  ({time.time()-t0:.0f}s)', flush=True)
    out['tree'] = tree
    X = []; nsurv = 0; nfail = 0
    stop = int(os.environ.get('FIRSTSURV', 10**9))  # screening: stop level 2 after this many survivors
    for x in xs:
        if nsurv >= stop: X.append({'x': x, 'unchecked': 1}); continue
        xd = {T[q]: x[q] for q in range(L.n) if x[q]}
        kind, cert, nc = CACHE.get(tuple(x)) or level2(t, xd)
        X.append({'x': x, kind: cert})
        if kind == 'sol': nsurv += 1
        if kind == 'fail': nfail += 1
    out['xs'] = X
    json.dump(out, open(outf, 'w'))
    nun = sum('unchecked' in e for e in X)
    print(f'  level 2: {len(xs)-nsurv-nfail-nun} certified infeasible, {nun} unchecked (FIRSTSURV={stop}), {nsurv} LP-feasible (survivors), {nfail} rounding failures  ({time.time()-t0:.0f}s)')
