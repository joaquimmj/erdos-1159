"""Independent verifier for data/sols.txt (written by ls3.c).

Own field arithmetic (integers mod p; GF(3^r) as F_3[t]/(t^2+1) and F_3[t]/(t^3+2t+1), irreducibility
checked here), own lines as homogeneous [a:b:c] triples, points decoded from the ls3 point ids:
  id < q^2: affine (x, y) = divmod(id, q) -> (x : y : 1);  id = q^2 + m: (1 : m : 0);  id = q^2 + q: (0 : 1 : 0).
Checks: every line has 1..C points; for mode 0 also that graph(x^3) is contained and every column has <= 3 points.
Also prints the exact line-type counts of graph(x^3) for primes (Lemma 1 of the memo).
usage: python3 scripts/verify.py data/sols.txt
"""
import sys
from itertools import product


class Field:
    def __init__(self, q):
        self.q = q
        if q in (9, 27):
            self.r = 2 if q == 9 else 3
            # t^r = red(t):  q=9: t^2 = -1 = 2 ;  q=27: t^3 = t + 2
            self.red = [2, 0] if q == 9 else [2, 1, 0]
            self.p = 3
        else:
            self.r, self.p = 1, q

    def dig(self, a):
        return [(a // 3 ** i) % 3 for i in range(self.r)]

    def und(self, d):
        return sum(c * 3 ** i for i, c in enumerate(d))

    def add(self, a, b):
        if self.r == 1:
            return (a + b) % self.q
        return self.und([(x + y) % 3 for x, y in zip(self.dig(a), self.dig(b))])

    def mul(self, a, b):
        if self.r == 1:
            return (a * b) % self.q
        da, db = self.dig(a), self.dig(b)
        pr = [0] * (2 * self.r)
        for i in range(self.r):
            for j in range(self.r):
                pr[i + j] = (pr[i + j] + da[i] * db[j]) % 3
        for k in range(2 * self.r - 2, self.r - 1, -1):
            c, pr[k] = pr[k], 0
            for i in range(self.r):
                pr[k - self.r + i] = (pr[k - self.r + i] + c * self.red[i]) % 3
        return self.und(pr[: self.r])

    def check(self):
        q = self.q
        for a in range(1, q):
            assert any(self.mul(a, b) == 1 for b in range(q)), "no inverse: modulus not irreducible"
        return True


def lines(F):
    q = F.q
    L = []
    for a, b, c in product(range(q), repeat=3):
        if (a, b, c) == (0, 0, 0):
            continue
        first = next(v for v in (a, b, c) if v)
        if first == 1:
            L.append((a, b, c))
    assert len(L) == q * q + q + 1
    return L


def decode(F, i):
    q = F.q
    if i < q * q:
        return (i // q, i % q, 1)
    if i < q * q + q:
        return (1, i - q * q, 0)
    return (0, 1, 0)


def on(F, l, P):
    M, A = F.M, F.A
    return A[A[M[l[0]][P[0]]][M[l[1]][P[1]]]][M[l[2]][P[2]]] == 0


def main(fn):
    cache = {}
    nok = nbad = 0
    for row in open(fn):
        if not row.startswith("q="):
            continue
        head, pts = row.split("pts:")
        kv = dict(t.split("=") for t in head.split())
        q, mode, C = int(kv["q"]), int(kv["mode"]), int(kv["C"])
        ids = list(map(int, pts.split()))
        if q not in cache:
            F = Field(q)
            F.check()
            F.M = [[F.mul(a, b) for b in range(q)] for a in range(q)]
            F.A = [[F.add(a, b) for b in range(q)] for a in range(q)]
            cache[q] = (F, lines(F))
        F, L = cache[q]
        P = [decode(F, i) for i in ids]
        loads = [sum(on(F, l, x) for x in P) for l in L]
        ok = min(loads) >= 1 and max(loads) <= C
        if mode == 0:
            aff = set((x, y) for (x, y, z) in P if z == 1)
            for x in range(q):
                ok &= (x, F.mul(F.mul(x, x), x)) in aff
                ok &= sum(1 for (a, b) in aff if a == x) <= 3
        nok += ok
        nbad += not ok
        print(f"q={q} mode={mode} C={C} |S|={len(ids)} loads {min(loads)}..{max(loads)} {'OK' if ok else 'FAIL'}")
    print(f"verified {nok}, failed {nbad}")
    # Lemma 1: line types of graph(x^3), p prime > 3
    for p in (17, 23, 29, 31, 37, 41):
        T = [0] * 4
        cubes = [x * x * x % p for x in range(p)]
        for m in range(p):
            for b in range(p):
                T[sum(1 for x in range(p) if (cubes[x] - m * x - b) % p == 0)] += 1
        pred = [None, (p * p - p + 2) // 2, p - 1, (p - 1) * (p - 2) // 6]
        pred[0] = p * p - sum(pred[1:])
        print(f"p={p} nonvertical line types T0..T3 = {T}  predicted {pred}  {'OK' if T == pred else 'MISMATCH'}")


if __name__ == "__main__":
    main(sys.argv[1])
