"""Check of Proposition P (conic-polar Schreier sets) in PG(2,q), q odd, prime or not.

For T a set of k elements of PGL(2,q) (no involutions), S_T = { pole of the secant {x, g x} : g in T, x in P^1, gx != x }
  union { conic point x : gx = x for some g in T }.
Claims tested:
  (a) every line load of S_T is <= 2k;
  (b) S_T is blocking iff every involution iota has some g in T with g^{-1} iota non-elliptic;
  (c) E_k := #{iota : g^{-1} iota elliptic for all g in T} is about q^2 / 2^k (Weil), for prime q AND q = 9, 27, 81.
  (d) min k for which some T (greedy set cover over random candidates) gives a blocking S_T, q = 7..61 and 9, 27, 81.
usage: python3 polar_check.py
"""
import random, itertools, sys

class GF:
    def __init__(self, q):
        self.q = q
        p = 2
        while q % p: p += 1
        r = 0; t = q
        while t > 1: t //= p; r += 1
        self.p, self.r = p, r
        if r == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            def digits(a): return [(a // p ** i) % p for i in range(r)]
            def num(d): return sum(c * p ** i for i, c in enumerate(d))
            for coeffs in itertools.product(range(p), repeat=r):
                poly = list(coeffs)  # x^r = -sum poly_i x^i  (monic x^r + sum poly_i x^i)
                def pm(a, b):
                    da, db = digits(a), digits(b)
                    prod = [0] * (2 * r - 1)
                    for i in range(r):
                        for j in range(r): prod[i + j] = (prod[i + j] + da[i] * db[j]) % p
                    for d in range(2 * r - 2, r - 1, -1):
                        c = prod[d]; prod[d] = 0
                        if c:
                            for i in range(r): prod[d - r + i] = (prod[d - r + i] - c * poly[i]) % p
                    return num(prod[:r])
                mul = [[pm(a, b) for b in range(q)] for a in range(q)]
                if all(any(mul[a][b] == 1 for b in range(q)) for a in range(1, q)):
                    break
            self.mul = mul
            self.add = [[num([(x + y) % p for x, y in zip(digits(a), digits(b))]) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        sq = set(self.mul[a][a] for a in range(1, q))
        self.issq = [a in sq for a in range(q)]
    def sub(self, a, b): return self.add[a][self.neg[b]]

def run(q, ks, trials, rng, cover_cands=60):
    F = GF(q); A, M, S = F.add, F.mul, F.sub
    two = A[1][1]
    INF = q
    def mob(g, x):
        a, b, c, d = g
        if x == INF: return INF if c == 0 else M[a][F.inv[c]]
        num, den = A[M[a][x]][b], A[M[c][x]][d]
        return INF if den == 0 else M[num][F.inv[den]]
    def det(g): return S(M[g[0]][g[3]], M[g[1]][g[2]])
    def rand_g():
        while True:
            g = tuple(rng.randrange(q) for _ in range(4))
            if det(g) and A[g[0]][g[3]]: return g
    # involutions: trace-zero [[u,v],[w,-u]] up to scalar, det = -u^2 - v w != 0
    invs = []
    for (u, v, w) in [(1, v, w) for v in range(q) for w in range(q)] + [(0, 1, w) for w in range(q)] + [(0, 0, 1)]:
        if S(F.neg[M[u][u]], M[v][w]): invs.append((u, v, w))
    assert len(invs) == q * q
    def nonelliptic(g, io):
        a, b, c, d = g; u, v, w = io
        # g^{-1} ~ [[d,-b],[-c,a]]
        m11 = S(M[d][u], M[b][w]); m12 = A[M[d][v]][M[b][u]]
        m21 = S(M[a][w], M[c][u]); m22 = F.neg[A[M[c][v]][M[a][u]]]
        tr = A[m11][m22]; dt = S(M[m11][m22], M[m12][m21])
        disc = S(M[tr][tr], M[A[two][two]][dt])
        return disc == 0 or F.issq[disc]
    # geometry for direct load computation
    def norm(v):
        for i in (2, 0, 1):
            if v[i]:
                t = F.inv[v[i]]; return tuple(M[x][t] for x in v)
    pts = sorted(set(norm((x, y, z)) for x in range(q) for y in range(q) for z in range(q) if (x, y, z) != (0, 0, 0)))
    def conic_pt(t): return (0, 0, 1) if t == INF else (1, t, M[t][t])
    def pole(a, b):
        if a == INF: a, b = b, a
        if b == INF: return norm((0, 1, M[two][a]))
        return norm((two, A[a][b], M[two][M[a][b]]))
    def S_T(T):
        out = set()
        for g in T:
            for x in list(range(q)) + [INF]:
                y = mob(g, x)
                out.add(norm(conic_pt(x)) if y == x else pole(x, y))
        return out
    def loads(Sset):
        L = []
        for l in pts:
            c = 0
            for P in Sset:
                if A[A[M[l[0]][P[0]]][M[l[1]][P[1]]]][M[l[2]][P[2]]] == 0: c += 1
            L.append(c)
        return L
    res = {'q': q}
    for k in ks:
        Es, caps, agree = [], [], 0
        for t in range(trials):
            T = [rand_g() for _ in range(k)]
            E = sum(1 for io in invs if not any(nonelliptic(g, io) for g in T))
            Es.append(E)
            if q <= 31:
                L = loads(S_T(T)); caps.append(max(L))
                agree += ((min(L) > 0) == (E == 0))
        res[k] = (sum(Es) / trials, q * q / 2 ** k, max(caps) if caps else None, agree if q <= 31 else None)
    # greedy cover: smallest k found
    unc = set(range(len(invs))); T = []
    while unc and len(T) < 40:
        best = None
        for _ in range(cover_cands):
            g = rand_g(); cov = {i for i in unc if nonelliptic(g, invs[i])}
            if best is None or len(cov) > len(best[1]): best = (g, cov)
        T.append(best[0]); unc -= best[1]
    res['kcover'] = len(T)
    if q <= 31:
        L = loads(S_T(T)); res['cover_cap'] = max(L); res['cover_min'] = min(L)
    return res

if __name__ == '__main__':
    rng = random.Random(7)
    for q in [7, 9, 11, 13, 25, 27, 29, 31, 61, 81, 83]:
        r = run(q, [1, 2, 3, 4, 5, 6], 3 if q > 31 else 4, rng, cover_cands=30)
        line = 'q=%d ' % q + ' '.join('k=%d:E=%.1f(pred %.1f),cap=%s,agree=%s' % (k, *r[k]) for k in range(1, 7))
        line += ' | greedy cover k=%d' % r['kcover']
        if 'cover_cap' in r: line += ' cap=%d minload=%d' % (r['cover_cap'], r['cover_min'])
        print(line); sys.stdout.flush()
