"""Finite field F_{p^r} with log/antilog tables (written for the deepen pass; shares no code with scripts/).
Elements are integers 0..q-1 (base-p digits = coefficients of a polynomial basis). 0 is zero."""
import itertools

def _polymulmod(a, b, mod, p):
    r = len(mod) - 1
    res = [0] * (2 * r)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    for k in range(2 * r - 1, r - 1, -1):          # mod is monic, coefficients low->high
        c = res[k]
        if c:
            for i in range(r + 1):
                res[k - r + i] = (res[k - r + i] - c * mod[i]) % p
    return res[:r]

class GF:
    def __init__(self, p, r):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            g = next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in _pf(p - 1))) if p > 2 else 1
            self.exp = [pow(g, k, p) for k in range(q - 1)]
        else:
            for tail in itertools.product(range(p), repeat=r):
                mod = list(tail) + [1]
                if mod[0] == 0:
                    continue
                x = [0, 1] + [0] * (r - 2)
                cur = [1] + [0] * (r - 1)
                seen = []
                ok = True
                for k in range(q - 1):
                    v = sum(c * p ** i for i, c in enumerate(cur))
                    seen.append(v)
                    cur = _polymulmod(cur, x, mod, p)
                    if k < q - 2 and cur == [1] + [0] * (r - 1):
                        ok = False
                        break
                if ok and len(set(seen)) == q - 1:
                    self.exp = seen
                    break
        self.log = [None] * q
        for k, v in enumerate(self.exp):
            self.log[v] = k
        self.n = q - 1
        # addition table via digit-wise addition
        self.add_t = [[self._add(a, b) for b in range(q)] for a in range(q)] if q <= 3000 else None

    def _add(self, a, b):
        p = self.p; res = 0; m = 1
        while a or b:
            res += ((a % p + b % p) % p) * m
            a //= p; b //= p; m *= p
        return res
    def add(self, a, b):
        return self.add_t[a][b] if self.add_t else self._add(a, b)
    def neg(self, a):
        p = self.p; res = 0; m = 1
        while a:
            res += ((-(a % p)) % p) * m; a //= p; m *= p
        return res
    def sub(self, a, b):
        return self.add(a, self.neg(b))
    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % self.n]
    def inv(self, a):
        return self.exp[(-self.log[a]) % self.n]
    def pw(self, a, k):
        if a == 0:
            return 0 if k > 0 else 1
        return self.exp[(self.log[a] * k) % self.n]
    def g(self, k):
        return self.exp[k % self.n]
    def is_square(self, a):
        return a != 0 and self.log[a] % 2 == 0
    def from_int(self, k):
        return k % self.p   # prime-field element

def _pf(n):
    f, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            f.add(d); n //= d
        d += 1
    if n > 1:
        f.add(n)
    return f
