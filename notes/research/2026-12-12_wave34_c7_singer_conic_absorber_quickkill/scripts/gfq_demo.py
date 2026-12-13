"""Control at q = 9, 27, 81 (characteristic 3): lines of the subgeometry PG(2,3) (q = 9, 27) or PG(2,9) (q = 81)
against the conic x0 x2 = x1^2 (defined over F_3). Counts, by brute force over PG(2,q), how many of the subgeometry
lines are external / tangent / secant to the conic over F_q.
For q = 9 and 81 the subgeometry is a Baer subplane, i.e. an orbit of the Singer subgroup of order q + sqrt(q) + 1
(13 and 91), and its lines form one line orbit of that subgroup."""
import itertools

IRR = {2: [2, 2, 1], 3: [1, 2, 0, 1], 4: [2, 0, 0, 1, 1]}   # monic irreducible over F_3 (low -> high), x^2+2x+2 etc.


def make_field(k):
    q = 3 ** k; f = IRR[k]
    # elements as ints base 3; multiplication via polynomial arithmetic
    def tovec(a): return [(a // 3 ** i) % 3 for i in range(k)]
    def toint(v): return sum(c * 3 ** i for i, c in enumerate(v))
    def mul(a, b):
        u, v = tovec(a), tovec(b); r = [0] * (2 * k - 1)
        for i in range(k):
            for j in range(k): r[i + j] = (r[i + j] + u[i] * v[j]) % 3
        for t in range(2 * k - 2, k - 1, -1):
            c = r[t]
            if c:
                for i in range(k + 1): r[t - k + i] = (r[t - k + i] - c * f[i]) % 3
        return toint(r[:k])
    def add(a, b): return toint([(x + y) % 3 for x, y in zip(tovec(a), tovec(b))])
    M = [[mul(a, b) for b in range(q)] for a in range(q)]
    A = [[add(a, b) for b in range(q)] for a in range(q)]
    return q, M, A


def run(k, subk):
    q, M, A = make_field(k)
    sub = [a for a in range(q) if pow_(M, a, 3 ** subk) == a]          # subfield F_{3^subk}
    pts = [(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
    def dot(a, x):
        s = 0
        for i in range(3): s = A[s][M[a[i]][x[i]]]
        return s
    conic = [x for x in pts if A[M[x[0]][x[2]]][neg(A, M[x[1]][x[1]])] == 0]
    assert len(conic) == q + 1
    # subgeometry lines: normalised coordinate vectors with entries in the subfield
    s3 = len(sub)
    lines = [(1, y, z) for y in sub for z in sub] + [(0, 1, z) for z in sub] + [(0, 0, 1)]
    cnt = {0: 0, 1: 0, 2: 0}
    for a in lines:
        c = sum(1 for x in conic if dot(a, x) == 0); cnt[c] += 1
    return dict(q=q, subfield=s3, n_lines=len(lines), external=cnt[0], tangent=cnt[1], secant=cnt[2],
                phi=(cnt[1] + cnt[2]) / len(lines))


def pow_(M, a, e):
    r = 1
    for _ in range(e): r = M[r][a]
    return r


def neg(A, a):
    return next(b for b in range(len(A)) if A[a][b] == 0)


if __name__ == '__main__':
    for k, sk in ((2, 1), (3, 1), (4, 2), (4, 1)):
        print(run(k, sk))
