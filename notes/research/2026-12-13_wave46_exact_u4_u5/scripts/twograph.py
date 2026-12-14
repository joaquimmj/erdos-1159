"""Two-graph (1..4)-set S = {(x, x^3)} u {(x, -x^3)} u {V_inf} at q = 3^r (r odd).
Builds f = h - E h on G = F_q^2, checks the loads, checks invariance of f under the linear automorphisms
A = <(m,b) -> (l^2 m, l^3 b), (m,b) -> (-m,-b), (m,b) -> (m^3, b^3)> of G, and returns orbit representatives."""
import numpy as np
from common import GF, dual_load, to_group


def twograph(F):
    q = F.q
    pts = [(x, F.pw(x, 3)) for x in range(q)] + [(x, int(F.neg[F.pw(x, 3)])) for x in range(1, q)]
    return pts


def check_loads(F, pts):
    q = F.q
    h = dual_load(F, pts)
    vert = np.zeros(q, dtype=np.int64)
    for x, y in pts:
        vert[x] += 1
    vert += 1                     # V_inf
    allv = np.concatenate([h.ravel(), vert, [1]])   # l_inf carries V_inf only
    return int(allv.min()), int(allv.max())


def generators(F):
    q = F.q
    ms = np.arange(q)
    g = int(F.exp[1])
    gens = []
    l2, l3 = F.pw(g, 2), F.pw(g, 3)
    gens.append((F.mul(ms, np.full(q, l2)), F.mul(ms, np.full(q, l3))))   # (m -> l^2 m, b -> l^3 b)
    gens.append((F.neg[ms], F.neg[ms]))
    gens.append((F.powv(ms, 3), F.powv(ms, 3)))
    return gens


def orbits(F, f):
    """union-find orbits of A on G (index m + q b); verifies f o a = f for each generator."""
    q = F.q
    G = q * q
    idx = np.arange(G)
    m, b = idx % q, idx // q
    parent = np.arange(G)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for gm, gb in generators(F):
        img = gm[m] + q * gb[b]
        assert np.allclose(f[img], f), 'f not invariant'
        for x in range(G):
            a, c = find(x), find(int(img[x]))
            if a != c:
                parent[max(a, c)] = min(a, c)
    roots = np.array([find(x) for x in range(G)])
    reps, counts = np.unique(roots, return_counts=True)
    return list(zip(reps.tolist(), counts.tolist()))


def build(r):
    F = GF(3, r)
    pts = twograph(F)
    h = dual_load(F, pts)
    return F, pts, to_group(h)


def orbits_fast(F, f):
    """Same orbits as orbits(), by normal form: m != 0 can be scaled to m = 1 by (m,b) -> (e l^2 m, e l^3 b), e = +-1
    (-1 is a non-square as q = 3 mod 4); the stabiliser of m = 1 acts on b by b -> +-b and Frobenius. On m = 0 the
    action on b != 0 is transitive (l -> l^3 is a bijection). Verifies f o alpha = f for the generators (vectorised)."""
    q = F.q
    idx = np.arange(q * q)
    m, b = idx % q, idx // q
    for gm, gb in generators(F):
        assert np.allclose(f[gm[m] + q * gb[b]], f), 'f not invariant'
    seen = np.zeros(q, dtype=bool)
    out = [(0, 1), (0 + q * 1, q - 1)]          # (m,b) = (0,0) and (0,1)
    frob = F.powv(np.arange(q), 3)
    for b0 in range(q):
        if seen[b0]:
            continue
        orb = set()
        y = b0
        for _ in range(F.r):
            orb.add(int(y)); orb.add(int(F.neg[y]))
            y = frob[y]
        for y in orb:
            seen[y] = True
        out.append((1 + q * b0, (q - 1) * len(orb)))
    assert sum(w for _, w in out) == q * q
    return out
