"""PG(2,q) for q in {2,3,4,5,7,8,9}: points, lines, field arithmetic, PGL(3,q) helpers."""
import itertools

def field(q):
    """Return (elements 0..q-1, add table, mul table). Prime q: integers mod q.
    q=4: F2[x]/(x^2+x+1); q=8: F2[x]/(x^3+x+1); q=9: F3[x]/(x^2+1). Element = int code."""
    if q in (2, 3, 5, 7, 11, 13):
        A = [[(a + b) % q for b in range(q)] for a in range(q)]
        M = [[(a * b) % q for b in range(q)] for a in range(q)]
        return A, M
    if q in (4, 8):
        deg = {4: 2, 8: 3}[q]; mod = {4: 0b111, 8: 0b1011}[q]
        A = [[a ^ b for b in range(q)] for a in range(q)]
        def mul(a, b):
            r = 0
            while b:
                if b & 1: r ^= a
                b >>= 1; a <<= 1
                if a >> deg: a ^= mod
            return r
        M = [[mul(a, b) for b in range(q)] for a in range(q)]
        return A, M
    if q == 9:  # a + b i, i^2 = -1, code a + 3b
        def dec(x): return x % 3, x // 3
        def enc(a, b): return (a % 3) + 3 * (b % 3)
        A = [[enc(dec(x)[0] + dec(y)[0], dec(x)[1] + dec(y)[1]) for y in range(9)] for x in range(9)]
        def mul(x, y):
            a, b = dec(x); c, d = dec(y)
            return enc(a * c - b * d, a * d + b * c)
        M = [[mul(x, y) for y in range(9)] for x in range(9)]
        return A, M
    raise ValueError(q)

def points(q):
    P = []
    for x in range(q):
        for y in range(q):
            P.append((x, y, 1))
    for x in range(q):
        P.append((x, 1, 0))
    P.append((1, 0, 0))
    return P

def normalize(v, q, A, M):
    inv = {a: b for a in range(1, q) for b in range(1, q) if M[a][b] == 1}
    for i in (2, 1, 0):
        if v[i]:
            s = inv[v[i]]
            return tuple(M[s][c] for c in v)
    return None

def plane(q):
    A, M = field(q)
    P = points(q)
    idx = {p: i for i, p in enumerate(P)}
    lines = []
    for l in P:  # dual coordinates
        pts = [i for i, p in enumerate(P)
               if A[A[M[l[0]][p[0]]][M[l[1]][p[1]]]][M[l[2]][p[2]]] == 0]
        lines.append(pts)
    return P, lines, idx, A, M

def mat_apply(g, v, A, M):
    return tuple(A[A[M[g[r][0]][v[0]]][M[g[r][1]][v[1]]]][M[g[r][2]][v[2]]] for r in range(3))

def perm_of(g, q, P, idx, A, M):
    return [idx[normalize(mat_apply(g, p, A, M), q, A, M)] for p in P]

def gen_group(gens, n):
    """Closure of permutation generators (tuples)."""
    e = tuple(range(n))
    G = {e}; frontier = [e]
    gens = [tuple(g) for g in gens]
    while frontier:
        nf = []
        for h in frontier:
            for g in gens:
                c = tuple(g[h[i]] for i in range(n))
                if c not in G:
                    G.add(c); nf.append(c)
        frontier = nf
    return G

def orbits(G, n):
    seen = [False] * n; orbs = []
    for i in range(n):
        if not seen[i]:
            o = sorted({g[i] for g in G})
            for j in o: seen[j] = True
            orbs.append(o)
    return orbs

def all_pgl(q):
    """All elements of PGL(3,q) as point permutations (feasible for q<=5)."""
    P, lines, idx, A, M = plane(q)
    n = len(P)
    perms = set()
    for ent in itertools.product(range(q), repeat=9):
        g = (ent[0:3], ent[3:6], ent[6:9])
        # determinant nonzero check via images of the frame: cheap test
        try:
            im = [mat_apply(g, p, A, M) for p in P]
        except Exception:
            continue
        if any(v == (0, 0, 0) for v in im):
            continue
        pm = tuple(idx[normalize(v, q, A, M)] for v in im)
        if len(set(pm)) == n:
            perms.add(pm)
    return perms
