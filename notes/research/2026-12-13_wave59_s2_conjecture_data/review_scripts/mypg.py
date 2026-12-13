"""Independent PG(2,q) toolkit for the review (prime q, and q = 9, 27 with the repo's encoding convention)."""
import numpy as np, json, os

REPO = '../../../..'
IRR = {9: (3, 2, [2, 2, 1]), 27: (3, 3, [1, 2, 0, 1])}


class Field:
    def __init__(self, q):
        self.q = q
        if q in IRR:
            p, h, f = IRR[q]
        else:
            p, h, f = q, 1, None
        self.p, self.h = p, h
        dig = lambda a: [(a // p ** i) % p for i in range(h)]
        num = lambda v: sum(c * p ** i for i, c in enumerate(v))
        A = np.zeros((q, q), int); M = np.zeros((q, q), int)
        for a in range(q):
            for b in range(q):
                A[a, b] = num([(x + y) % p for x, y in zip(dig(a), dig(b))])
                if h == 1:
                    M[a, b] = a * b % p
                else:
                    c = [0] * (2 * h - 1)
                    for i, x in enumerate(dig(a)):
                        for j, y in enumerate(dig(b)):
                            c[i + j] = (c[i + j] + x * y) % p
                    for d in range(2 * h - 2, h - 1, -1):
                        k = c[d]
                        if k:
                            for i in range(h + 1):
                                c[d - h + i] = (c[d - h + i] - k * f[i]) % p
                    M[a, b] = num(c[:h])
        self.add, self.mul = A, M
        self.neg = np.array([list(A[a]).index(0) for a in range(q)])
        self.inv = np.array([0] + [list(M[a]).index(1) for a in range(1, q)])
        # field sanity
        assert all(sorted(M[a, 1:]) == list(range(1, q)) for a in range(1, q))

    def pw(self, a, n):
        r = 1
        for _ in range(n):
            r = self.mul[r, a]
        return r


class Plane:
    def __init__(self, q):
        self.q = q; F = self.F = Field(q)
        P = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
        self.P = P; self.N = len(P); self.idx = {v: i for i, v in enumerate(P)}
        Pa = np.array(P)
        ad, mu = F.add, F.mul
        d = ad[ad[mu[Pa[:, None, 0], Pa[None, :, 0]], mu[Pa[:, None, 1], Pa[None, :, 1]]], mu[Pa[:, None, 2], Pa[None, :, 2]]]
        self.I = (d == 0)  # I[line, point]
        assert (self.I.sum(0) == q + 1).all() and (self.I.sum(1) == q + 1).all()

    def norm(self, v):
        F = self.F
        for i in (2, 1, 0):
            if v[i] % self.q:
                iv = F.inv[v[i]]
                return tuple(int(F.mul[iv, c]) for c in v)

    def loads(self, S):
        m = np.zeros(self.N, bool); m[list(S)] = True
        return self.I[:, m].sum(1)


def read_prime(path, G):
    S = set()
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        v = tuple(int(t) % G.q for t in line.split()[:3])
        S.add(G.idx[G.norm(v)])
    return sorted(S)


def sets():
    out = []
    planes = {}
    def pl(q):
        if q not in planes:
            planes[q] = Plane(q)
        return planes[q]
    for f, q in [('q7_cap4', 7), ('q11_cap4', 11), ('q13_cap5', 13), ('q17_cap5', 17), ('q19_cap5', 19)]:
        out.append((f, q, read_prime(f'{REPO}/results/{f}.txt', pl(q))))
    W = f'{REPO}/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit'
    for f in ['PG2_13_cap5_s21_1', 'PG2_23_cap5_s53_1', 'PG2_29_cap5_s78_1', 'PG2_31_cap5_s75_1']:
        q = int(f.split('_')[1])
        out.append((f, q, read_prime(f'{W}/{f}.txt', pl(q))))
    D = f'{REPO}/notes/research/2026-12-12_wave30_closure/data'
    d9 = json.load(open(f'{D}/sets_q9.json'))
    for i in range(3):
        out.append((f'q9_set{i}', 9, sorted(d9[i])))
    d27 = json.load(open(f'{D}/sets_q27.json'))
    out.append(('q27_54set', 27, sorted(d27[0])))
    return out, pl
