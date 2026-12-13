# Small finite fields GF(q) for q = p or q = 9 (F_9 = F_3[i]/(i^2 + 1)).
# Elements are integers: a0 + 3*a1 stands for a0 + a1*i when q = 9; residues 0..p-1 for primes.
class GF:
    def __init__(self, q):
        self.q = q
        if q == 9:
            self.p = 3
            dig = lambda a: (a % 3, a // 3)
            enc = lambda u, v: (u % 3) + 3 * (v % 3)
            def mul(a, b):
                (a0, a1), (b0, b1) = dig(a), dig(b)
                return enc(a0 * b0 - a1 * b1, a0 * b1 + a1 * b0)   # i^2 = -1
            self.add = [[enc(dig(a)[0] + dig(b)[0], dig(a)[1] + dig(b)[1]) for b in range(q)] for a in range(q)]
            self.mul = [[mul(a, b) for b in range(q)] for a in range(q)]
        else:
            assert all(q % d for d in range(2, q)), "prime q or q = 9 only"
            self.p = q
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r

    def frob(self, a):
        return self.pw(a, self.p)


def tables_text(q, C, shape, col0, col1):
    F = GF(q)
    out = [f"{q} {C} {shape} {col0} {col1}"]
    out += [" ".join(map(str, r)) for r in F.add]
    out += [" ".join(map(str, r)) for r in F.mul]
    return "\n".join(out) + "\n"
