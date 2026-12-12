"""Symmetric (PGL(3,q)-invariant) Nullstellensatz dual for the (1..C)-instance of PG(2,q).

Encoding (valid over every field):  variables x_P (P point), multilinear arithmetic (x^2 = x built in).
  A-axioms : x_T = 0           for T subset of a line, |T| = C+1          (degree C+1)
  B-axioms : sum_{J subset L, |J|<=C} (-1)^|J| x_J = 0   for each line L    (degree C)
  (B_L equals prod_{P in L}(1-x_P) modulo the A-axioms: 'line L is blocked'.)
Degree-D NS refutation: 1 = sum h_i f_i (multilinear), deg h_i + deg f_i <= D.
Dual: E on sets of size <= D, E[0]=1, E[W]=0 if W has C+1 collinear points,
      sum_J (-1)^|J| E[U u J] = 0 for all U (|U| <= D-C), lines L.
Over a field of characteristic 0 (or not dividing |PGL(3,q)|) a dual exists iff a PGL-invariant dual exists.
We decide feasibility modulo a large prime (= over Q for all but finitely many primes; run twice to be safe).
"""
import sys, itertools, time, json
from plane import Plane
import flint

def admissible(P, W, C):
    for S in P.lines_of_set(W):
        if len(S) > C: return False
    return True

def stabilizer(P, U):
    """list of 3x3 matrices stabilizing U, if U contains a quadrangle; else None"""
    U = sorted(U)
    big = P.lines_of_set(U)
    quads = [Q for Q in itertools.combinations(U, 4) if not any(len(S & set(Q)) >= 3 for S in big)]
    if not quads: return None
    Q0 = quads[0]
    g0 = P.frame_map(*Q0)            # Q0 -> frame
    # inverse of g0: frame -> Q0
    g0i = P._inv3(g0)
    F = P.F
    def mul(a, b):
        return [[F.add[F.add[F.mul[a[i][0]][b[0][j]]][F.mul[a[i][1]][b[1][j]]]][F.mul[a[i][2]][b[2][j]]] for j in range(3)] for i in range(3)]
    Uset = set(U); res = []
    for Q in quads:
        for perm in itertools.permutations(Q):
            g = mul(g0i, P.frame_map(*perm))   # perm -> Q0
            if all(P._apply(g, x) in Uset for x in U): res.append(g)
    return res

def line_apply(P, g, li):
    L = P.lines[li]
    a, b = P._apply(g, L[0]), P._apply(g, L[1])
    return P.join[(a, b)]

def build(q, C, D, verbose=True):
    P = Plane(q)
    t0 = time.time()
    canon_cache = {}
    def can(W):
        k = frozenset(W)
        if k not in canon_cache: canon_cache[k] = P.canon(W)
        return canon_cache[k]
    # orbit reps of admissible U, |U| <= D-C
    reps = {0: [()]}
    allU = [()]
    for k in range(1, D - C + 1):
        seen = {}
        for R in reps[k - 1]:
            for x in range(P.N):
                if x in R: continue
                W = tuple(sorted(R + (x,)))
                if not admissible(P, W, C): continue
                c = can(W)
                if c not in seen: seen[c] = W
        reps[k] = list(seen.values()); allU += reps[k]
    if verbose: print(f'q={q} C={C} D={D}: U-orbit reps by size', {k: len(v) for k, v in reps.items()}, f'{time.time()-t0:.1f}s', flush=True)
    col = {}           # canon type -> column index
    def colid(c):
        if c not in col: col[c] = len(col)
        return col[c]
    colid(('s', 0))
    rows = []
    for U in allU:
        stab = stabilizer(P, U) if len(U) >= 4 else None
        if stab is not None:
            seenL = set(); Ls = []
            for li in range(P.N):
                if li in seenL: continue
                orb = {line_apply(P, g, li) for g in stab}
                seenL |= orb; Ls.append(li)
        else:
            Ls = range(P.N)
        rowset = set()
        for li in Ls:
            L = P.lines[li]
            row = {}
            for j in range(C + 1):
                for J in itertools.combinations(L, j):
                    W = set(U) | set(J)
                    if not admissible(P, W, C): continue
                    c = can(W)
                    cid = colid(c)
                    row[cid] = row.get(cid, 0) + (-1) ** j
            row = tuple(sorted((k, v) for k, v in row.items() if v))
            if row and row not in rowset:
                rowset.add(row); rows.append(row)
    if verbose: print(f'  rows {len(rows)} cols {len(col)}  canon calls {len(canon_cache)}  {time.time()-t0:.1f}s', flush=True)
    return rows, col

def feasible(rows, ncols, mod):
    """is there E with E[col0]=1 and rows.E = 0 (mod mod)?  <=> e0 not in rowspace."""
    M = flint.nmod_mat(len(rows) + 1, ncols, mod)
    for i, r in enumerate(rows):
        for k, v in r: M[i, k] = v % mod
    r1 = M.rank() if False else None
    A = flint.nmod_mat(len(rows), ncols, mod)
    for i, r in enumerate(rows):
        for k, v in r: A[i, k] = v % mod
    rA = A.rank()
    M[len(rows), 0] = 1
    rM = M.rank()
    return rM == rA + 1, rA

if __name__ == '__main__':
    q, C, Dmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    mods = [int(m) for m in sys.argv[4].split(',')] if len(sys.argv) > 4 else [1000003, 998244353]
    out = []
    Dmin = int(sys.argv[5]) if len(sys.argv) > 5 else C
    for D in range(Dmin, Dmax + 1):
        rows, col = build(q, C, D)
        for m in mods:
            f, rk = feasible(rows, len(col), m)
            print(f'  D={D} mod {m}: dual {"EXISTS (no refutation)" if f else "NONE (refutation exists if char ok)"} rank {rk}', flush=True)
            out.append(dict(q=q, C=C, D=D, mod=m, dual=f, rows=len(rows), cols=len(col), rank=rk))
    print(json.dumps(out))
