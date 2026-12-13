# Small finite fields GF(q), q = p or p^r (r <= 3), elements encoded 0..q-1 (base-p digits of the
# coefficient vector, low digit = constant term).  Tables: add, mul, neg, inv, frob.
IRRED = {4: [1, 1, 1], 8: [1, 1, 0, 1], 9: [1, 0, 1], 25: [2, 1, 1], 27: [1, 2, 0, 1], 49: [3, 1, 1]}
# coefficient lists low->high of a monic irreducible: 9: x^2+1, 27: x^3+2x+1 (= x^3 - x + 1), 25: x^2+x+2, 49: x^2+x+3
def _factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, t = 0, q
            while t % p == 0: t //= p; r += 1
            assert t == 1; return p, r
class GF:
    def __init__(self, q):
        self.q = q; p, r = _factor(q); self.p, self.r = p, r
        if r == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            f = IRRED[q]
            dig = lambda a: [(a // p**i) % p for i in range(r)]
            enc = lambda v: sum(c * p**i for i, c in enumerate(v))
            def pm(a, b):
                A, B = dig(a), dig(b); c = [0] * (2 * r - 1)
                for i in range(r):
                    for j in range(r): c[i + j] = (c[i + j] + A[i] * B[j]) % p
                for k in range(2 * r - 2, r - 1, -1):
                    t = c[k]
                    if t:
                        for i in range(r + 1): c[k - r + i] = (c[k - r + i] - t * f[i]) % p
                return enc(c[:r])
            self.add = [[enc([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
            self.mul = [[pm(a, b) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.frob = [self.pw(a, p) for a in range(q)]
        self.sq = sorted({self.mul[a][a] for a in range(1, q)})
        self.chi = [0] + [1 if a in set(self.sq) else -1 for a in range(1, q)]
    def pw(self, a, e):
        r = 1
        for _ in range(e): r = self.mul[r][a]
        return r
