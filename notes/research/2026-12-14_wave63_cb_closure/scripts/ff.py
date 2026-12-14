"""Minimal finite fields GF(p) and GF(3^r) plus projective-plane helpers (no third-party packages)."""
import itertools


class Field:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            self.add = lambda a, b: (a + b) % p
            self.sub = lambda a, b: (a - b) % p
            self.mul = lambda a, b: (a * b) % p
            self.inv = lambda a: pow(a, p - 2, p)
            return
        # elements: ints 0..q-1, base-p digits = coefficients of x^0..x^{r-1}
        def poly_irred(c):
            # monic x^r + c_{r-1}x^{r-1}+...+c_0 ; irreducible iff no roots in subfields (r<=5: check factors deg<=r//2)
            f = list(c) + [1]
            for d in range(1, r // 2 + 1):
                for g in itertools.product(range(p), repeat=d):
                    gg = list(g) + [1]
                    rem = f[:]
                    for i in range(len(rem) - 1, d - 1, -1):
                        coef = rem[i]
                        if coef:
                            for j in range(d + 1):
                                rem[i - d + j] = (rem[i - d + j] - coef * gg[j]) % p
                    if not any(rem[:d]):
                        return False
            return True
        for c in itertools.product(range(p), repeat=r):
            if c[0] and poly_irred(c):
                mod = c
                break
        self.mod = mod
        dig = lambda a: [(a // p ** i) % p for i in range(r)]
        num = lambda v: sum(x * p ** i for i, x in enumerate(v))
        A = [[0] * q for _ in range(q)]
        for a in range(q):
            da = dig(a)
            for b in range(q):
                A[a][b] = num([(x + y) % p for x, y in zip(da, dig(b))])
        def pmul(a, b):
            da, db = dig(a), dig(b)
            prod = [0] * (2 * r - 1)
            for i, x in enumerate(da):
                if x:
                    for j, y in enumerate(db):
                        prod[i + j] = (prod[i + j] + x * y) % p
            for i in range(2 * r - 2, r - 1, -1):
                coef = prod[i]
                if coef:
                    prod[i] = 0
                    for j in range(r):
                        prod[i - r + j] = (prod[i - r + j] - coef * mod[j]) % p
            return num(prod[:r])
        # primitive element -> exp/log
        for g in range(2, q):
            e, x, seen = [1], 1, {1}
            ok = True
            for _ in range(q - 2):
                x = pmul(x, g)
                if x in seen:
                    ok = False
                    break
                seen.add(x); e.append(x)
            if ok:
                break
        exp = e + e
        log = {v: i for i, v in enumerate(e)}
        self._A = A
        neg = [num([(-x) % p for x in dig(a)]) for a in range(q)]
        self.neg = neg
        self.add = lambda a, b: A[a][b]
        self.sub = lambda a, b: A[a][neg[b]]
        self.mul = lambda a, b: 0 if (a == 0 or b == 0) else exp[log[a] + log[b]]
        self.inv = lambda a: exp[(q - 1 - log[a]) % (q - 1)]
        self.pw = lambda a, k: 0 if a == 0 else exp[(log[a] * k) % (q - 1)]


def cross(F, u, v):
    m, s = F.mul, F.sub
    return (s(m(u[1], v[2]), m(u[2], v[1])), s(m(u[2], v[0]), m(u[0], v[2])), s(m(u[0], v[1]), m(u[1], v[0])))


def norm(F, u):
    for x in u:
        if x:
            t = F.inv(x)
            return tuple(F.mul(y, t) for y in u)
    return None


def all_points(F):
    q = F.q
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    return pts


def read_points(path, F):
    S = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        v = tuple(int(x) % F.q for x in line.split()[:3])
        S.append(norm(F, v))
    assert len(set(S)) == len(S)
    return S


def lines_of(F, S):
    """map normalized line -> list of indices of S on it (only lines with >=2 points)"""
    L = {}
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            l = norm(F, cross(F, S[i], S[j]))
            L.setdefault(l, set()).update((i, j))
    return {l: sorted(v) for l, v in L.items()}


def all_loads(F, S):
    """load of every line of the plane (to verify the (1..C) property)."""
    Sset = set(S)
    loads = []
    for l in all_points(F):  # lines are points of the dual plane
        c = 0
        for P in S:
            if F.add(F.add(F.mul(l[0], P[0]), F.mul(l[1], P[1])), F.mul(l[2], P[2])) == 0:
                c += 1
        loads.append(c)
    return loads
