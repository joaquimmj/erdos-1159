# Shared helpers: PG(2,q) points in affine/slope coordinates, the group G = {(x,y) -> (a x^s + c, b y^s + m x^s + d)}
# (s a power of Frobenius) fixing R = (0:1:0) and ell_inf, loads, interpolation.
# Point encoding: ('a', x, y) affine; ('s', m) slope point of y = mx + b; R excluded (never in S here).
import itertools
from gf import GF

def all_I(forced, free, kmin, kmax, q):
    fr = [m for m in range(q) if free >> m & 1]; base = [m for m in range(q) if forced >> m & 1]
    for r in range(len(fr) + 1):
        for sub in itertools.combinations(fr, r):
            k = len(base) + r
            if kmin <= k <= kmax: yield tuple(sorted(base + list(sub)))

def parse(fn, q, shape, C=4):
    out = []
    for ln in open(fn):
        if not ln.startswith('A'): continue
        a, b = ln[1:].split('|'); cols = list(map(int, a.split())); forced, free, used = map(int, b.split())
        A = [(x, y) for x in range(q) for y in range(q) if cols[x] >> y & 1]
        kmin, kmax = (1, C) if shape == 0 else (2, min(C, 4 - used))
        for I in all_I(forced, free, kmin, kmax, q): out.append((tuple(A), I))
    return out

class Geo:
    def __init__(self, q):
        self.q = q; F = self.F = GF(q)
        self.G = []
        frobs = [list(range(q))]
        f = F.frob
        while True:
            nxt = [f[t] for t in frobs[-1]]
            if nxt == list(range(q)): break
            frobs.append(nxt)
        self.frobs = frobs
        for s in range(len(frobs)):
            for a in range(1, q):
                for b in range(1, q):
                    for c in range(q):
                        for d in range(q):
                            for m in range(q): self.G.append((s, a, b, c, d, m))
    def img(self, g, A, I):
        s, a, b, c, d, m = g; F = self.F; ad, mu = F.add, F.mul; fs = self.frobs[s]
        A2 = []
        for (x, y) in A:
            x, y = fs[x], fs[y]
            A2.append((ad[mu[a][x]][c], ad[ad[mu[b][y]][mu[m][x]]][d]))
        ia = F.inv[a]
        I2 = [mu[ad[mu[b][fs[m0]]][m]][ia] for m0 in I]
        return (tuple(sorted(A2)), tuple(sorted(I2)))
    def loads(self, A, I):
        q = self.q; F = self.F; As = set(A); Is = set(I)
        L = []
        for c in range(q): L.append(sum(1 for y in range(q) if (c, y) in As))
        for m in range(q):
            h = [0] * q
            for (x, y) in A: h[F.sub[y][F.mul[m][x]]] += 1
            L += [v + (m in Is) for v in h]
        L.append(len(I)); return L

def interp(F, vals):
    """coefficients c_0..c_{q-1} of the unique polynomial of degree < q with f(x) = vals[x]."""
    q = F.q; ad, mu = F.add, F.mul
    # f(x) = sum_a vals[a] * (1 - (x-a)^{q-1});  expand (x-a)^{q-1} by repeated multiplication
    coef = [0] * q
    for a in range(q):
        if vals[a] == 0: continue
        poly = [1]
        for _ in range(q - 1):
            new = [0] * (len(poly) + 1)
            for i, t in enumerate(poly):
                new[i + 1] = ad[new[i + 1]][t]; new[i] = ad[new[i]][mu[t][F.neg[a]]]
            poly = new
        # 1 - poly
        term = [F.neg[t] for t in poly]; term[0] = ad[term[0]][1]
        for i, t in enumerate(term[:q]): coef[i] = ad[coef[i]][mu[t][vals[a]]]
    return coef
