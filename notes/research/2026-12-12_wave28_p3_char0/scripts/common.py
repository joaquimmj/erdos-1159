# Shared helpers: GF(q), PG(2,q), loading of stored cap-4 blocking sets.
# Paths are relative to the repository root (run scripts from there).
import json, os, itertools

IRRED = {4: [1, 1, 1], 8: [1, 1, 0, 1], 16: [1, 1, 0, 0, 1], 9: [2, 2, 1], 25: [2, 4, 1], 27: [1, 2, 0, 1]}

def factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h, r = 0, q
            while r % p == 0:
                r //= p; h += 1
            assert r == 1
            return p, h

class GF:
    """Elements are ints 0..q-1 = base-p coefficient vectors (same convention as the wave-19/21 code)."""
    def __init__(self, q):
        self.q = q; p, h = factor(q); self.p, self.h = p, h
        tv = lambda a: [(a // p ** i) % p for i in range(h)]
        ti = lambda v: sum(c * p ** i for i, c in enumerate(v))
        self.add = [[ti([(x + y) % p for x, y in zip(tv(a), tv(b))]) for b in range(q)] for a in range(q)]
        if h == 1:
            self.mul = [[a * b % p for b in range(q)] for a in range(q)]
        else:
            f = IRRED[q]
            def pm(a, b):
                A, B = tv(a), tv(b); C = [0] * (2 * h - 1)
                for i in range(h):
                    for j in range(h):
                        C[i + j] = (C[i + j] + A[i] * B[j]) % p
                for d in range(2 * h - 2, h - 1, -1):
                    c = C[d]
                    if c:
                        for i in range(h + 1):
                            C[d - h + i] = (C[d - h + i] - c * f[i]) % p
                return ti(C[:h])
            self.mul = [[pm(a, b) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        # discrete log w.r.t. a generator
        for g in range(2 if q > 2 else 1, q):
            x, seen = 1, []
            for k in range(q - 1):
                seen.append(x); x = self.mul[x][g]
            if len(set(seen)) == q - 1:
                self.gen = g; self.log = {v: k for k, v in enumerate(seen)}; break

def pg_points(q):
    P = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    return P

class PG:
    def __init__(self, q):
        F = self.F = GF(q); self.q = q
        self.P = pg_points(q); self.idx = {v: i for i, v in enumerate(self.P)}
        def dot(u, v):
            a = F.mul[u[0]][v[0]]; a = F.add[a][F.mul[u[1]][v[1]]]; return F.add[a][F.mul[u[2]][v[2]]]
        self.L = [[i for i, v in enumerate(self.P) if dot(u, v) == 0] for u in self.P]
    def norm(self, v):
        F = self.F
        for i in (2, 1, 0):
            if v[i]:
                iv = F.inv[v[i]]; return tuple(F.mul[iv][c] for c in v)

def read_coord_file(path):
    pts = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        pts.append(tuple(int(x) for x in line.split()))
    return pts

def load_sets():
    """Return list of (label, q, PG, list of point indices). Prime-field coordinate files and W19 index files."""
    out = []; cache = {}
    def G(q):
        if q not in cache: cache[q] = PG(q)
        return cache[q]
    coord = [('PG2_5_cap4_9pts', 5, 'drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt'),
             ('q7_cap4', 7, 'results/q7_cap4.txt'),
             ('q11_cap4', 11, 'results/q11_cap4.txt')]
    for f in sorted(os.listdir('results/test_sets')):
        if f.startswith('q7_cap4'):
            coord.append((f[:-4], 7, 'results/test_sets/' + f))
    for lab, q, path in coord:
        g = G(q)
        idx = [g.idx[g.norm(tuple(c % q for c in v))] for v in read_coord_file(path)]
        out.append((lab, q, g, idx))
    D = 'notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/'
    for q in (8, 9, 16, 27):
        sets = json.load(open(D + 'sets_q%d.json' % q))
        for k, idx in enumerate(sets):
            out.append(('W19_q%d_%d' % (q, k), q, G(q), list(idx)))
    return out

def profile(g, S):
    Ss = set(S); prof = {}; lines4 = []
    for L in g.L:
        m = [x for x in L if x in Ss]
        prof[len(m)] = prof.get(len(m), 0) + 1
    return prof

def sec_lines(g, S):
    """Lines meeting S in >= 2 points, as tuples of S-points."""
    Ss = set(S); res = []
    for L in g.L:
        m = tuple(x for x in L if x in Ss)
        if len(m) >= 2: res.append(m)
    return res
