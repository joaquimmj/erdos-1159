#!/usr/bin/env python3
"""Affine 'tomography' CNF (NOTE.md section 2). Affine point (a,b) of AG(2,p) <-> projective (1,a,b); the line at
infinity is x=0, the vertical direction is (0,0,1). Variable a*p+b+1 is true iff (a,b) in A.
Non-vertical line (m,c) = {(a, m a + c)}; column a = {(a,b)}.

build(p, cols, sizes, slope_prof, prof_in, prof_out, cfg=None, units=(), forbid=())
  cols[a]      : exact |column a cap A|
  sizes        : allowed |l cap A| for non-vertical l
  slope_prof   : None or list over m of dict size -> exact number of slope-m lines with that size
  prof_in/out  : None or list of allowed profiles for points in A / not in A; a profile is a dict size -> exact
                 number of non-vertical lines through the point with |l cap A| = size
  cfg          : dict m -> list over c of the exact size of line (m,c)
  units        : affine points forced into A
  forbid       : list of (m, cfgvector): slope m must not have exactly this size vector
"""
from gen_cube import CNF

def build(p, cols, sizes, slope_prof, prof_in, prof_out, cfg=None, units=(), forbid=(), powers=0, uline=False, selv=None, rank=None):
    X = lambda a, b: (a % p) * p + (b % p) + 1
    cnf = CNF(p * p)
    smax = max(sizes)
    for a in (range(p) if cols else []):        # cols=None: no column constraint (negative test of the powers only)
        g = cnf.counter([X(a, b) for b in range(p)], cols[a] + 1)
        if cols[a] > 0: cnf.add([g[cols[a] - 1]])
        cnf.add([-g[cols[a]]])
    E = {}                                  # E[(m,c,k)] <-> |line cap A| == k
    for m in range(p):
        for c in range(p):
            g = cnf.counter([X(a, m * a + c) for a in range(p)], smax + 1)
            ge = lambda j: None if j == 0 else g[j - 1]        # >= j (j=0: true)
            cnf.add([-g[smax]])
            for k in range(smax + 1):
                lo, hi = ge(k), g[k]
                if k not in sizes:
                    cnf.add(([-lo] if lo else []) + [hi])
                    continue
                e = cnf.new(); E[(m, c, k)] = e
                if lo: cnf.add([-e, lo])
                cnf.add([-e, -hi]); cnf.add(([-lo] if lo else []) + [hi, e])
    def exact(lits, n):                     # sum lits == n, returns nothing (hard constraint)
        g = cnf.counter(lits, n + 1)
        if n > 0: cnf.add([g[n - 1]])
        cnf.add([-g[n]])
    def exact_if(lits, n, cond):            # cond (literal) -> sum lits == n
        g = cnf.counter(lits, n + 1)
        if n > 0: cnf.add([-cond, g[n - 1]])
        cnf.add([-cond, -g[n]])
    if slope_prof:
        for m in range(p):
            for k, n in slope_prof[m].items():
                exact([E[(m, c, k)] for c in range(p)], n)
    for a in range(p):
        for b in range(p):
            through = {k: [E[(m, (b - m * a) % p, k)] for m in range(p)] for k in sizes}
            for profs, sign in ((prof_in, 1), (prof_out, -1)):
                if profs is None: continue
                x = sign * X(a, b)                         # literal "point is in A" (sign 1) / "not in A" (-1)
                if len(profs) == 1:
                    for k, n in profs[0].items(): exact_if(through[k], n, x)
                    continue
                sel = [cnf.new() for _ in profs]
                cnf.add([-x] + sel)
                for sv, pr in zip(sel, profs):
                    for k, n in pr.items(): exact_if(through[k], n, sv)
    if cfg:
        for m, vec in cfg.items():
            for c, k in enumerate(vec): cnf.add([E[(m, c, k)]])
    for (a, b) in units: cnf.add([X(a, b)])
    for m, vec in forbid: cnf.add([-E[(m, c, k)] for c, k in enumerate(vec)])
    if uline:                               # NOTE.md 4.2, only for the P13 parameters
        add_uline(cnf, p, X, E, exact_if, exact)
    if powers:
        assert (cols is None or len(set(cols)) == 1) and powers <= p - 2     # lemma of NOTE.md 4 needs equal columns
        PS = add_powers(cnf, p, sizes, E, powers)
    if selv:
        add_sel(cnf, p, E, selv, PS if powers else {}, powers, rank)
    return cnf

def add_sel(cnf, p, E, sel, PS, K, rank=None):
    """NOTE.md 6.2. sel[m] = list of size vectors (configs) allowed on slope m. Variable s(m,v) <-> slope m has
    exactly the vector v; clause OR_v s(m,v) (implied when sel[m] contains every vector the other constraints allow);
    s(m,v) -> P_k(m) = P_k(v) (implied through the power chains). Returns nothing; cnf.sel[(m,v)] = variable."""
    cnf.sel = {}
    for m, vs in sel.items():
        big = []
        for v in vs:
            x = cnf.sel[(m, v)] = cnf.new(); big.append(x)
            for c, k in enumerate(v): cnf.add([-x, E[(m, c, k)]])
            cnf.add([x] + [-E[(m, c, k)] for c, k in enumerate(v)])
            for k in range(1, K + 1):
                cnf.add([-x, PS[(k, m)][sum(n * pow(c, k, p) for c, n in enumerate(v)) % p]])
        cnf.add(big)
    if rank:      # NOTE.md 6.3: rank(config of slope m) >= rank(config of slope 1) for m >= 2 (order encoding)
        N = max(rank.values()) + 1
        g = {}
        for m in sel:
            g[m] = [None] + [cnf.new() for _ in range(1, N)]        # g[m][t] <-> rank(slope m) >= t
            for t in range(1, N - 1): cnf.add([-g[m][t + 1], g[m][t]])
            for v in sel[m]:
                x, r = cnf.sel[(m, v)], rank[v]
                if r >= 1: cnf.add([-x, g[m][r]])
                if r + 1 < N: cnf.add([-x, -g[m][r + 1]])
        for m in sel:
            if m >= 2:
                for t in range(1, N): cnf.add([-g[1][t], g[m][t]])

def add_uline(cnf, p, X, E, exact_if, exact):
    """u_P <-> P not in A and exactly one non-vertical 4-line through P (profile u of NOTE.md 2.1).
    Number of u-points on a non-vertical line of size 4/3/1: 1/6/3; on a column: 3 (NOTE.md 4.2)."""
    U = {}
    for a in range(p):
        for b in range(p):
            g = cnf.counter([E[(m, (b - m * a) % p, 4)] for m in range(p)], 2)
            u = U[(a, b)] = cnf.new()
            cnf.add([-u, -X(a, b)]); cnf.add([-u, g[0]]); cnf.add([-u, -g[1]])
            cnf.add([u, X(a, b), -g[0], g[1]])
    for m in range(p):
        for c in range(p):
            lits = [U[(a, (m * a + c) % p)] for a in range(p)]
            for k, n in ((4, 1), (3, 6), (1, 3)): exact_if(lits, n, E[(m, c, k)])
    for a in range(p): exact([U[(a, b)] for b in range(p)], 3)

def onehot(cnf, p):
    v = [cnf.new() for _ in range(p)]
    for i in range(p):
        for j in range(i): cnf.add([-v[i], -v[j]])
    return v

def add_powers(cnf, p, sizes, E, K):
    """NOTE.md 4: P_k(m) = sum_c n_m(c) c^k mod p has degree <= k-1 in m (k = 1..K), i.e. the k-th cyclic
    difference sum_j (-1)^(k-j) C(k,j) P_k(m+j) vanishes for every m. All new variables are defined by forward
    implications from the size indicators E plus at-most-one, so every model of the rest extends uniquely."""
    from math import comb
    PS = {}
    for k in range(1, K + 1):
        P = {}
        for m in range(p):
            st = None                                   # one-hot prefix sum; None = the constant 0
            for c in range(p):
                nx = onehot(cnf, p)
                for i in (range(p) if st else [0]):
                    for s in sizes:
                        cnf.add(([-st[i]] if st else []) + [-E[(m, c, s)], nx[(i + s * pow(c, k, p)) % p]])
                st = nx
            P[m] = st; PS[(k, m)] = st
        for m in range(p):
            co = [(-1) ** (k - j) * comb(k, j) % p for j in range(k + 1)]
            W = None
            for j in range(k + 1):
                nx = onehot(cnf, p)
                for w in (range(p) if W else [0]):
                    for v in range(p):
                        cnf.add(([-W[w]] if W else []) + [-P[(m + j) % p][v], nx[(w + co[j] * v) % p]])
                W = nx
            for w in range(1, p): cnf.add([-W[w]])
    return PS

def dump(cnf, f, comment=""):
    f.write(f"c {comment}\np cnf {cnf.n} {len(cnf.cl)}\n")
    for c in cnf.cl: f.write(" ".join(map(str, c)) + " 0\n")

def model_of(A, p):
    """unit literals of the point variables for an affine set A"""
    return [(a * p + b + 1) if (a, b) in A else -(a * p + b + 1) for a in range(p) for b in range(p)]

# ---- case 6-27, t4 = 39 of PG(2,13) (NOTE.md section 2) ----
P13 = dict(p=13, cols=[2] * 13, sizes={1, 3, 4}, slope_prof=[{3: 2, 4: 3}] * 13,
           prof_in=[{3: 3, 4: 6}], prof_out=[{3: 4, 4: 1}, {3: 1, 4: 3}])
