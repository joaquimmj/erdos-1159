"""Check of the classical interpolation fact used in Lemma CB (memo section 5) over F_q, q = p or p^r:
a set T of k <= 2d+1 distinct points of PG(2,q) imposes independent conditions on degree-d forms
(rank of the k x N_d evaluation matrix = k) unless d+2 points of T are collinear
(Eisenbud-Green-Harris / Cayley-Bacharach type statement). Consequence (exact counting):
  sum over nonzero degree-d forms F (up to scalar) of C(m_F, k) = sum_{T} (q^{N_d - rank T} - 1)/(q - 1),
with m_F = |S cap V(F)|; for k <= 2d+1 this depends only on s and the line-load histogram of S.
The script tests 'rank T < k  <=>  some line contains >= d+2 points of T' on random k-subsets, with
a bias towards near-collinear subsets. usage: python3 ehg_rank_check.py q trials seed"""
import sys, itertools, random


def field(q):
    p = next(x for x in range(2, q + 1) if q % x == 0); r = 0; t = q
    while t > 1: t //= p; r += 1
    irr = {1: [0, 1], 2: {3: [1, 0, 1], 5: [2, 0, 1], 2: [1, 1, 1]}, 3: {3: [1, 2, 0, 1], 2: [1, 1, 0, 1]}}
    if r == 1:
        add = lambda a, b: (a + b) % p; mul = lambda a, b: a * b % p
        return p, q, [[add(a, b) for b in range(q)] for a in range(q)], [[mul(a, b) for b in range(q)] for a in range(q)]
    m = irr[r][p]
    def dig(a): return [(a // p ** i) % p for i in range(r)]
    def und(v): return sum(c * p ** i for i, c in enumerate(v))
    A = [[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
    M = [[0] * q for _ in range(q)]
    for a in range(q):
        for b in range(q):
            u, v = dig(a), dig(b); prod = [0] * (2 * r - 1)
            for i in range(r):
                for j in range(r): prod[i + j] = (prod[i + j] + u[i] * v[j]) % p
            for k in range(2 * r - 2, r - 1, -1):
                c = prod[k]
                if c:
                    for i in range(r + 1): prod[k - r + i] = (prod[k - r + i] - c * m[i]) % p
            M[a][b] = und(prod[:r])
    return p, q, A, M


def main():
    q, trials, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    p, q, A, M = field(q)
    inv = [0] * q
    for a in range(1, q):
        inv[a] = next(b for b in range(1, q) if M[a][b] == 1)
    neg = [next(b for b in range(q) if A[a][b] == 0) for a in range(q)]
    pts = [(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
    def pw(a, e):
        r = 1
        for _ in range(e): r = M[r][a]
        return r
    def mon(d): return [(i, j, d - i - j) for i in range(d + 1) for j in range(d + 1 - i)]
    def rank(rows):
        rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0])
        for c in range(ncol):
            piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
            if piv is None: continue
            rows[rk], rows[piv] = rows[piv], rows[rk]
            iv = inv[rows[rk][c]]; rows[rk] = [M[iv][x] for x in rows[rk]]
            for i in range(len(rows)):
                if i != rk and rows[i][c]:
                    f = neg[rows[i][c]]; rows[i] = [A[x][M[f][y]] for x, y in zip(rows[i], rows[rk])]
            rk += 1
        return rk
    def collinear(a, b, c):
        det = 0
        for (i, j, k), sg in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
            t = M[M[a[i]][b[j]]][c[k]]
            det = A[det][t if sg == 1 else neg[t]]
        return det == 0
    rnd = random.Random(seed); bad = 0; tested = 0; defect = 0
    for d in (2, 3):
        mons = mon(d)
        for k in range(d + 2, 2 * d + 2):
            for t in range(trials):
                if t % 2:  # bias: put d+1 or d+2 points on one line
                    a, b = rnd.sample(pts, 2)
                    line = [x for x in pts if collinear(a, b, x)]
                    T = rnd.sample(line, min(len(line), rnd.choice([d + 1, d + 2]))); rest = [x for x in pts if x not in T]
                    T = T + rnd.sample(rest, k - len(T))
                else:
                    T = rnd.sample(pts, k)
                rows = [[M[M[pw(x[0], e0)][pw(x[1], e1)]][pw(x[2], e2)] for (e0, e1, e2) in mons] for x in T]
                full = rank(rows) == k
                many = any(sum(collinear(T[i], T[j], x) for x in T) >= d + 2
                           for i, j in itertools.combinations(range(k), 2))
                tested += 1; defect += (not full)
                if full == many: bad += 1
    print('q=%d tested=%d defective=%d mismatches=%d' % (q, tested, defect, bad))


if __name__ == '__main__':
    main()
