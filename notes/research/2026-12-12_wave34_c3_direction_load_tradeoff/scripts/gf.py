# Small finite fields GF(q), q = p^k, as integer-coded tables (elements 0..q-1; for k = 1 ordinary residues).
import itertools
IRRED = {9: (3, [2, 2, 1]), 25: (5, [2, 4, 1]), 27: (3, [1, 2, 0, 1]), 49: (7, [3, 6, 1]), 81: (3, [2, 0, 0, 1, 1]), 243: (3, [1, 2, 0, 0, 0, 1])}  # monic, low->high coeffs
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
class GF:
    def __init__(self, q):
        self.q = q
        if isprime(q):
            self.p, self.k = q, 1
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        else:
            p, poly = IRRED[q]; k = len(poly) - 1; self.p, self.k = p, k
            vec = lambda a: [(a // p**i) % p for i in range(k)]
            enc = lambda v: sum(c * p**i for i, c in enumerate(v))
            def pm(u, w):
                r = [0] * (2 * k)
                for i in range(k):
                    for j in range(k): r[i + j] = (r[i + j] + u[i] * w[j]) % p
                for d in range(2 * k - 1, k - 1, -1):
                    c = r[d]
                    if c:
                        for i in range(k + 1): r[d - k + i] = (r[d - k + i] - c * poly[i]) % p
                return r[:k]
            self.add = [[enc([(x + y) % p for x, y in zip(vec(a), vec(b))]) for b in range(q)] for a in range(q)]
            self.mul = [[enc(pm(vec(a), vec(b))) for b in range(q)] for a in range(q)]
            # check it is a field
            for a in range(1, q): assert sum(1 for b in range(q) if self.mul[a][b] == 1) == 1
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
