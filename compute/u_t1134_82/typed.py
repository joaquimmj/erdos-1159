"""Typed CNF: every point of PG(2,p) has one of a given list of types.
A type of a point P is (in S?, v1, v2, v3, v4), v_i = number of lines through P meeting S in exactly i points.
Encodes: every line meets S in 1..4 points; for every point P: x_P -> its type is in Stypes, not x_P -> in Otypes
(per-point overrides allowed); optional |S| = s and exact numbers t_j of j-secants; unit clauses (frame).
Variables 1..N = points in the sorted order of gen_cube.plane (same as src/verify.py).
Soundness test: test_typed.py (real sets with their own types are models)."""
from gen_cube import CNF, plane, norm

def build(p, Stypes, Otypes, units=(), s=None, t=None, override=None, fixsize=None, typecount=None):
    """typecount: {(inS, type) or tuple of such: (lo, hi)} bounds the number of points of those types."""
    pts, idx, lines = plane(p)
    N = len(pts); cnf = CNF(N); X = lambda i: i + 1
    e = {}                                    # e[li][z] <-> |L cap S| == z, z = 1..4
    for li, L in enumerate(lines):
        g = cnf.counter([X(i) for i in L], 5)
        cnf.add([g[0]]); cnf.add([-g[4]])
        e[li] = {1: -g[1], 4: g[3]}
        for z in (2, 3):
            v = cnf.new(); cnf.add([-v, g[z-1]]); cnf.add([-v, -g[z]]); cnf.add([v, -g[z-1], g[z]]); e[li][z] = v
    through = [[] for _ in range(N)]
    for li, L in enumerate(lines):
        for i in L: through[i].append(li)
    override = override or {}
    selby = {}
    for i in range(N):
        St, Ot = override.get(i, (Stypes, Otypes))
        allt = [(True, ty) for ty in St] + [(False, ty) for ty in Ot]
        if not allt: raise ValueError('no type for point %d' % i)
        cnt = {}
        for j in (2, 3, 4):
            K = max(ty[j-1] for _, ty in allt) + 1
            cnt[j] = cnf.counter([e[li][j] for li in through[i]], K)   # cnt[j][m-1] <-> v_j >= m
        sel = []
        for inS, ty in allt:
            tv = cnf.new(); sel.append((inS, tv)); selby.setdefault((inS, ty), []).append(tv)
            cnf.add([-tv, X(i) if inS else -X(i)])
            for j in (2, 3, 4):
                m = ty[j-1]
                if m >= 1: cnf.add([-tv, cnt[j][m-1]])
                cnf.add([-tv, -cnt[j][m]])
        cnf.add([-X(i)] + [tv for inS, tv in sel if inS])
        cnf.add([X(i)] + [tv for inS, tv in sel if not inS])
    if s is not None:
        g = cnf.counter([X(i) for i in range(N)], s + 1); cnf.add([g[s-1]]); cnf.add([-g[s]])
    if t is not None:
        for j in (2, 3, 4):
            if t[j-1] is None: continue
            g = cnf.counter([e[li][j] for li in range(len(lines))], t[j-1] + 1)
            if t[j-1]: cnf.add([g[t[j-1]-1]])
            cnf.add([-g[t[j-1]]])
    for key, (lo, hi) in (typecount or {}).items():
        keys = key if isinstance(key[0], tuple) else (key,)
        lits = [l for k2 in keys for l in selby.get(k2, [])]
        g = cnf.counter(lits, hi + 1)
        if lo: cnf.add([g[lo-1]])
        cnf.add([-g[hi]])
    for li, z in (fixsize or {}).items(): cnf.add([e[li][z]] if z > 0 else [-e[li][-z]])   # z < 0: size != -z
    for u in units: cnf.add([u])
    return cnf, pts, idx, lines

def dimacs(cnf, f, comments=()):
    for c in comments: f.write('c %s\n' % c)
    f.write('p cnf %d %d\n' % (cnf.n, len(cnf.cl)))
    for c in cnf.cl: f.write(' '.join(map(str, c)) + ' 0\n')

def types_of(p, S):
    """actual types of all points for a point set S (list of normalised tuples)"""
    pts, idx, lines = plane(p)
    Si = {idx[norm(P, p)] for P in S}
    size = [len(Si.intersection(L)) for L in lines]
    v = [[0]*4 for _ in pts]
    for li, L in enumerate(lines):
        for i in L:
            if 1 <= size[li] <= 4: v[i][size[li]-1] += 1
    return Si, [tuple(x) for x in v], size
