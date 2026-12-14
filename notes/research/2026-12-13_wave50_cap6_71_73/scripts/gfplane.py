#!/usr/bin/env python3
"""GF(q) arithmetic (q = p prime, or q = 9, 27 via explicit tables) and an orbit-incidence instance builder for a
group G <= PGL(3,q) given by generator matrices.  Written for this note; shares no code with compute/lsinv/orbinc.c
(used as an independent cross-check of the orbit counts).

Instance format = compute/lsinv format:  header "nP nR", nP lines "x y z size", nR rows "k o1 w1 ... ok wk"
(row = one representative line per line orbit, w = number of points of point orbit o on that line).
"""


class GF:
    def __init__(self, q):
        self.q = q
        if q in (9, 27):
            p, n = (3, 2) if q == 9 else (3, 3)
            mod = [1, 0, 1] if q == 9 else [1, 2, 0, 1]  # x^2+1 ; x^3+2x+1  (coeffs low->high, monic)
            # elements = integer base-p digits (low first)
            def dig(a): return [(a // p ** i) % p for i in range(n)]
            def und(v): return sum(c * p ** i for i, c in enumerate(v))
            self.add = [[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
            def pm(a, b):
                A, B = dig(a), dig(b); r = [0] * (2 * n - 1)
                for i in range(n):
                    for j in range(n): r[i + j] = (r[i + j] + A[i] * B[j]) % p
                for k in range(2 * n - 2, n - 1, -1):
                    c = r[k]
                    if c:
                        for i in range(n + 1): r[k - n + i] = (r[k - n + i] - c * mod[i]) % p
                return und(r[:n])
            self.mul = [[pm(a, b) for b in range(q)] for a in range(q)]
            self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
            self.char = p
        else:
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
            self.neg = [(-a) % q for a in range(q)]
            self.char = q
        self.inv = [0] + [next(b for b in range(1, q) if self.mul[a][b] == 1) for a in range(1, q)]
        # primitive element
        for g in range(2, q):
            x, k = g, 1
            while x != 1: x = self.mul[x][g]; k += 1
            if k == q - 1: self.prim = g; break
        else:
            self.prim = 2 if q == 3 else 1

    def pw(self, a, e):
        r = 1
        e %= (self.q - 1) if a else 1
        for _ in range(e): r = self.mul[r][a]
        return r

    def root(self, m):
        assert (self.q - 1) % m == 0
        return self.pw(self.prim, (self.q - 1) // m)

    def dot(self, u, v):
        s = 0
        for a, b in zip(u, v): s = self.add[s][self.mul[a][b]]
        return s

    def norm(self, v):
        for x in v:
            if x:
                i = self.inv[x]; return tuple(self.mul[i][y] for y in v)
        raise ValueError('zero')

    def apply(self, M, v):
        return self.norm([self.dot(M[i], v) for i in range(3)])

    def sub(self, a, b): return self.add[a][self.neg[b]]

    def cross(self, u, v):
        m = self.mul
        return self.norm([self.sub(m[u[1]][v[2]], m[u[2]][v[1]]), self.sub(m[u[2]][v[0]], m[u[0]][v[2]]),
                          self.sub(m[u[0]][v[1]], m[u[1]][v[0]])])


def plane(F):
    q = F.q
    pts = [(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
    idx = {P: i for i, P in enumerate(pts)}
    return pts, idx


def line_points(F, L, idx):
    """indices of the q+1 points on the line with dual coordinates L."""
    E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cands = []
    for e in E:
        try: cands.append(F.cross(L, e))
        except ValueError: pass
    u = cands[0]
    v = next(c for c in cands[1:] if c != u)
    out = [idx[v]]
    for t in range(F.q):
        out.append(idx[F.norm([F.add[a][F.mul[t][b]] for a, b in zip(u, v)])])
    assert len(set(out)) == F.q + 1
    return out


def build(F, gens):
    """returns reps (x,y,z,size), rows, orbit id per point, pts."""
    pts, idx = plane(F)
    N = len(pts)
    par = list(range(N))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for g in gens:
        for i, P in enumerate(pts):
            j = idx[F.apply(g, P)]
            a, b = find(i), find(j)
            if a != b: par[a] = b
    roots = {}
    oid = [0] * N
    for i in range(N):
        r = find(i)
        if r not in roots: roots[r] = len(roots)
        oid[i] = roots[r]
    nP = len(roots)
    size = [0] * nP
    rep = [None] * nP
    for i in range(N):
        size[oid[i]] += 1
        if rep[oid[i]] is None: rep[oid[i]] = pts[i]
    # lines: dual coordinates = same normalised triples; line L contains P iff dot = 0
    lines = pts
    lpar = list(range(N))
    def lfind(a):
        while lpar[a] != a: lpar[a] = lpar[lpar[a]]; a = lpar[a]
        return a
    lpts = [line_points(F, L, idx) for L in lines]
    for g in gens:
        for j, L in enumerate(lines):
            a, b = lpts[j][0], lpts[j][1]
            img = F.cross(F.apply(g, pts[a]), F.apply(g, pts[b]))
            k = idx[img]
            x, y = lfind(j), lfind(k)
            if x != y: lpar[x] = y
    seen = set(); rows = []
    for j in range(N):
        r = lfind(j)
        if r in seen: continue
        seen.add(r)
        cnt = {}
        for i in lpts[j]: cnt[oid[i]] = cnt.get(oid[i], 0) + 1
        rows.append(sorted(cnt.items()))
    reps = [rep[o] + (size[o],) for o in range(nP)]
    return reps, rows, oid, pts


def write_inst(fn, reps, rows, comment=''):
    with open(fn, 'w') as f:
        if comment: f.write('c ' + comment + '\n')
        f.write(f'{len(reps)} {len(rows)}\n')
        for r in reps: f.write('%d %d %d %d\n' % r)
        for row in rows: f.write(str(len(row)) + ' ' + ' '.join(f'{o} {w}' for o, w in row) + '\n')
