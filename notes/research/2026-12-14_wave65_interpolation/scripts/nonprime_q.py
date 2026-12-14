"""Where the tool stops over non-prime fields: the form Q of a blocking set of PG(2,q), q = p0^h (t = 1, e = 0).

Over F_q the grid expansion uses U = X^q - X, V = Y^q - Y and Q = u f + v g with base degree k = s - q.
Lemma 4 of the memo (DR = 0 and base degree < char  =>  pencil) needs k < p0 = char F_q.
Here: Baer subplanes of PG(2,9), PG(2,25) (k = sqrt q + 1 >= p0): DQ = 0 although the s dual lines are not a pencil,
and the count s <= 3k - 1 fails; the projective triangle of PG(2,9) (k = 6): DQ != 0 and s <= 3k - 1 holds.
Usage: python3 -B nonprime_q.py > ../out/nonprime_q.txt"""
import sys, random
sys.path.insert(0, '/home/user/erdos-1159/notes/research/2026-12-14_wave63_qmodel_test/scripts')
from gf import GF, Plane

class P2:
    """dict polynomials in X, Y over GF(q) given by tables"""
    def __init__(self, F): self.F = F
    def add(self, A, B):
        F = self.F; C = dict(A)
        for k_, c in B.items():
            z = F.a(C.get(k_, 0), c)
            if z: C[k_] = z
            else: C.pop(k_, None)
        return C
    def mul(self, A, B):
        F = self.F; C = {}
        for (i, j), a in A.items():
            for (k_, l), b in B.items():
                key = (i + k_, j + l); C[key] = F.a(C.get(key, 0), F.m(a, b))
        return {k_: c for k_, c in C.items() if c}

def expand(F, G, q):
    """coefficients c[(i,j,a,b)] of G in the basis X^i Y^j U^a V^b, i, j < q"""
    N = max(i + j for i, j in G)
    E = []
    for i in range(N + 1):
        if i < q: E.append({(i, 0): 1})
        else:
            d = {}
            for (i2, a), c in E[i - q].items(): d[(i2, a + 1)] = F.a(d.get((i2, a + 1), 0), c)
            for (i2, a), c in E[i - q + 1].items(): d[(i2, a)] = F.a(d.get((i2, a), 0), c)
            E.append({k_: c for k_, c in d.items() if c})
    out = {}
    for (i, j), c in G.items():
        for (i2, a), c1 in E[i].items():
            for (j2, b), c2 in E[j].items():
                key = (i2, j2, a, b); out[key] = F.a(out.get(key, 0), F.m(c, F.m(c1, c2)))
    return {k_: c for k_, c in out.items() if c}

def char_mult(F, n, c):
    """n * c in the field (n an integer)"""
    r = 0
    for _ in range(n % F.p): r = F.a(r, c)
    return r

def study(F, PL, S, label, rng):
    q = F.q
    while True:
        M = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
        try:
            T = [PL.norm(tuple(F.a(F.a(F.m(M[r][0], P[0]), F.m(M[r][1], P[1])), F.m(M[r][2], P[2])) for r in range(3))) for P in S]
        except ValueError:
            continue
        if len(set(T)) == len(S) and all((a, b) != (0, 0) for a, b, c in T): break
    R2 = P2(F); G = {(0, 0): 1}
    for a, b, c in T:
        G = R2.mul(G, {k_: z for k_, z in {(1, 0): a, (0, 1): b, (0, 0): c}.items() if z})
    X4 = expand(F, G, q)
    assert all(a + b >= 1 for (_, _, a, b) in X4)
    assert all(a + b == 1 for (_, _, a, b) in X4)
    f = {(i, j): c for (i, j, a, b), c in X4.items() if a == 1}
    g = {(i, j): c for (i, j, a, b), c in X4.items() if b == 1}
    k = max(i + j for i, j in list(f) + list(g))
    dX = lambda h: {(i - 1, j): char_mult(F, i, c) for (i, j), c in h.items() if i and char_mult(F, i, c)}
    dY = lambda h: {(i, j - 1): char_mult(F, j, c) for (i, j), c in h.items() if j and char_mult(F, j, c)}
    DQ = (dX(f), R2.add(dY(f), dX(g)), dY(g))          # coefficients of u^2, uv, v^2
    inv = not any(DQ)
    expo = sorted(set(i for i, j in list(f) + list(g)) | set(j for i, j in list(f) + list(g)))
    print(f"{label}: q={q} char={F.p} s={len(S)} k=s-q={len(S)-q} (base degree found {k}); window k < char: {k < F.p}; "
          f"DQ = 0: {inv}; exponents of X, Y occurring in f, g: {expo}; count s <= 3k-1: {len(S) <= 3*k-1}")

if __name__ == '__main__':
    rng = random.Random(5)
    for p0 in (3, 5):
        F = GF(p0, 2); PL = Plane(F)
        baer = sorted(set(PL.norm((a, b, c)) for a in range(p0) for b in range(p0) for c in range(p0) if (a, b, c) != (0, 0, 0)))
        study(F, PL, baer, f"Baer subplane PG(2,{p0}) in PG(2,{p0*p0})", rng)
    F = GF(3, 2); PL = Plane(F)
    sq = sorted(F.squares)
    tri = [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [PL.norm((0, 1, int(F.neg[s]))) for s in sq] + [PL.norm((int(F.neg[s]), 0, 1)) for s in sq] + [PL.norm((1, int(F.neg[s]), 0)) for s in sq]
    study(F, PL, sorted(set(tri)), "projective triangle in PG(2,9)", rng)
    for p in (7, 11):
        F = GF(p, 1); PL = Plane(F); sq = sorted(F.squares)
        tri = [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [PL.norm((0, 1, int(F.neg[s]))) for s in sq] + [PL.norm((int(F.neg[s]), 0, 1)) for s in sq] + [PL.norm((1, int(F.neg[s]), 0)) for s in sq]
        study(F, PL, sorted(set(tri)), f"projective triangle in PG(2,{p}) (prime control)", rng)
