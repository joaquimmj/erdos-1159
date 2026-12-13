"""PG(2,p) for p prime (and PG(2,q) for q = 9, 27 via a small GF(q) implementation).
Point indexing used by the wave-34 c5 data files (checked by verify): affine (x,y) -> x*q+y,
slope point (m) -> q*q+m, R=(0:1:0) -> q*q+q.  Lines: y = m x + b  (index m*q+b), x = c (q*q+c), l_inf (q*q+q)."""
import itertools

class GF:
    """GF(q), q = p^r, elements 0..q-1 as base-p digit vectors; modulus given."""
    def __init__(self, p, r=1, mod=None):
        self.p, self.r, self.q = p, r, p**r
        q = self.q
        if r == 1:
            self.add = [[(a+b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a*b) % p for b in range(q)] for a in range(q)]
        else:
            def tovec(a): return [(a // p**i) % p for i in range(r)]
            def toint(v): return sum(c*p**i for i, c in enumerate(v))
            def pmul(u, v):
                w = [0]*(2*r-1)
                for i in range(r):
                    for j in range(r):
                        w[i+j] = (w[i+j] + u[i]*v[j]) % p
                for d in range(2*r-2, r-1, -1):  # reduce by monic mod (coeffs low..high, length r+1)
                    c = w[d]
                    if c:
                        for i in range(r+1):
                            w[d-r+i] = (w[d-r+i] - c*mod[i]) % p
                return w[:r]
            self.add = [[toint([(x+y) % p for x, y in zip(tovec(a), tovec(b))]) for b in range(q)] for a in range(q)]
            self.mul = [[toint(pmul(tovec(a), tovec(b))) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]

def field(q):
    if q == 9:  return GF(3, 2, [1, 0, 1])      # x^2+1
    if q == 27: return GF(3, 3, [1, 2, 0, 1])   # x^3+2x+1 (irreducible over F_3)
    return GF(q)

def lines_of(q, F=None):
    F = F or field(q)
    A, M = F.add, F.mul
    L = []
    for m in range(q):
        for b in range(q):
            L.append([x*q + A[M[m][x]][b] for x in range(q)] + [q*q + m])
    for c in range(q):
        L.append([c*q + y for y in range(q)] + [q*q + q])
    L.append([q*q + m for m in range(q + 1)])
    return L

def loads(S, L):
    S = set(S)
    return [sum(1 for P in l if P in S) for l in L]

def profile(S, L):
    from collections import Counter
    return dict(sorted(Counter(loads(S, L)).items()))
