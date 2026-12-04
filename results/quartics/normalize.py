"""Constructive check of the reduction used by quartic.c: any quartic f with a rational 4-secant
(4 distinct F_q-zeros on an F_q-line that is not a component) is PGL(3,q)-equivalent to a member of
the enumerated family. Tests random quartics and the AGY q=5 curve; asserts invariance of the
line-intersection spectrum."""
import itertools, random, sys
from chk import pts
q = int(sys.argv[1]); ntests = int(sys.argv[2])
P = pts(q)
def pmul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2)); r[e] = (r.get(e, 0) + c1 * c2) % q
    return {e: c for e, c in r.items() if c}
def subst(f, M):  # f'(X) = f(M X)
    lin = [{(1,0,0): M[i][0] % q, (0,1,0): M[i][1] % q, (0,0,1): M[i][2] % q} for i in range(3)]
    lin = [{e: c for e, c in l.items() if c} for l in lin]
    r = {}
    for e, c in f.items():
        t = {(0,0,0): c}
        for i in range(3):
            for _ in range(e[i]): t = pmul(t, lin[i])
        for k, v in t.items(): r[k] = (r.get(k, 0) + v) % q
    return {e: c for e, c in r.items() if c}
def ev(f, p): return sum(c * p[0]**e[0] * p[1]**e[1] * p[2]**e[2] for e, c in f.items()) % q
def spec(f):
    Z = [p for p in P if ev(f, p) == 0]
    cnt = sorted(sum(1 for z in Z if sum(a*b for a, b in zip(L, z)) % q == 0) for L in P)
    return len(Z), tuple(cnt), Z
inv = lambda a: pow(a % q, -1, q)
lamreps = []; seen = set()
for l in range(2, q):
    if l in seen: continue
    o = {l, inv(l), (1-l) % q, inv(1-l), l*inv(l-1) % q, (l-1)*inv(l) % q}; seen |= o; lamreps.append(l)
uvs = [(0,0),(0,1)] + [(1,t) for t in range(q)]
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % q
def normalize(f):
    n, cnt, Z = spec(f)
    for L in P:
        on = [z for z in Z if sum(a*b for a, b in zip(L, z)) % q == 0]
        if len(on) != 4: continue
        for pA, pB, pC, pD in itertools.permutations(on):
            # alpha pB + beta pA = pC
            sol = [(al, be) for al in range(1, q) for be in range(1, q)
                   if all((al*pB[i] + be*pA[i] - pC[i]) % q == 0 for i in range(3))]
            if not sol: continue
            al, be = sol[0]
            lam = [l for l in range(q) if any(all((al*l*pB[i] + be*pA[i] - mu*pD[i]) % q == 0 for i in range(3)) for mu in range(1, q))]
            if not lam or lam[0] not in lamreps: continue
            l = lam[0]
            third = next(v for v in P if sum(a*b for a, b in zip(L, v)) % q)
            M = [[al*pB[i] % q, be*pA[i] % q, third[i]] for i in range(3)]
            assert det3(M)
            g = subst(f, M)
            c = g.get((3,1,0), 0); assert c
            g = {e: v * inv(c) % q for e, v in g.items()}
            h = {(3,1,0): 1, (2,2,0): (-(1+l)) % q, (1,3,0): l}
            assert all(g.get(e, 0) == h.get(e, 0) for e in [(4,0,0),(3,1,0),(2,2,0),(1,3,0),(0,4,0)]), (g, l)
            b = (-g.get((3,0,1), 0)) % q; a = (-g.get((0,3,1), 0) * inv(l)) % q
            g = subst(g, [[1,0,a],[0,1,b],[0,0,1]])
            assert g.get((3,0,1), 0) == 0 and g.get((0,3,1), 0) == 0
            u, v = g.get((2,1,1), 0), g.get((1,2,1), 0)
            cs = 1 if (u, v) == (0, 0) else inv(u) if u else inv(v)
            g = subst(g, [[1,0,0],[0,1,0],[0,0,cs]])
            assert (g.get((2,1,1), 0), g.get((1,2,1), 0)) in uvs
            assert all(g.get(e, 0) == h.get(e, 0) for e in [(4,0,0),(3,1,0),(2,2,0),(1,3,0),(0,4,0)])
            n2, cnt2, _ = spec(g); assert (n, cnt) == (n2, cnt2)
            return g, l
    return None
mons = [e for e in itertools.product(range(5), repeat=3) if sum(e) == 4]
random.seed(1); done = 0; tried = 0
agy = {(1,1,2-0): 0}
if q == 5:
    agy = {}
    for e, c in [((3,1,0),1), ((1,3,0),1), ((3,0,1),1), ((1,0,3),1), ((2,1,1),1), ((0,1,3),1)]: agy[e] = c
    r = normalize(agy); print("AGY q=5 curve ->", r); assert r
while done < ntests:
    tried += 1
    f = {e: random.randrange(q) for e in mons}; f = {e: c for e, c in f.items() if c}
    if random.random() < 0.5:  # product of two conics, also tested
        c1 = {e: random.randrange(q) for e in itertools.product(range(3), repeat=3) if sum(e) == 2}
        c2 = {e: random.randrange(q) for e in itertools.product(range(3), repeat=3) if sum(e) == 2}
        f = pmul({e: c for e, c in c1.items() if c}, {e: c for e, c in c2.items() if c})
    if not f: continue
    n, cnt, Z = spec(f)
    if max(cnt) > 4 or 4 not in cnt: continue
    assert normalize(f) is not None
    done += 1
print("ok: normalized", done, "random cap-4 quartics with a 4-secant (", tried, "drawn ) q =", q)
