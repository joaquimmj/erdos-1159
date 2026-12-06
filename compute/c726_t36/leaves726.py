"""Canonical leaves of frame D (compute/c726_t36/NOTE.md §2), q = 13.
A configuration is c = (lam, Zinf, Z0, Z1): D = (0,0,1) is a point outside S of type (10,0,0,4); its four 4-secants are
x = 0 (INF), y = 0 (slope 0), y = x (slope 1), y = lam x (lam in F13 minus {0,1}); every other line through D is a tangent;
S cap {x = 0} = {(0,1,z): z in Zinf}, S cap {y = 0} = {(1,0,z): z in Z0}, S cap {y = x} = {(1,1,z): z in Z1} (4-subsets of
F13); the four points of S on y = lam x are not fixed (the 'free' line).
Group G (order 6 * 2028 = 12168) acting on configurations: collineations fixing D, fixing the free line and permuting the
three lines INF, 0, 1:  sigma = diag(M, 1) with M in GL(2,13) permuting the directions (0,1), (1,0), (1,1) of these lines
(6 choices up to scalars), followed by a perspectivity h = (a,b,c): (x,y,z) -> (x, y, a x + b y + c z), c != 0, i.e.
Zinf -> b + c Zinf, Z0 -> a + c Z0, Z1 -> a + b + c Z1.  Key of c: (lam, Z0, Zinf, Z1) (sorted tuples).  A leaf is a
configuration that is lex-minimal in its G-orbit.
usage: python3 leaves726.py --write F.gz     write the leaves (one 'lam Zinf Z0 Z1' line each, comma lists) gzip-compressed
       python3 leaves726.py --count          check: sum over leaves of |G| / |stabiliser| = 11 * C(13,4)^3 (all configurations)
       python3 leaves726.py --test N         N random configurations c and random g in G realised by explicit 3x3 matrices
                                             acting on the 12 points: canon(c) == canon(g c), and canon(c) is a leaf."""
import itertools, sys, gzip, random, hashlib
p = 13
inv = lambda a: pow(a, p - 2, p)
SUB = [tuple(z) for z in itertools.combinations(range(p), 4)]
srt = lambda Z: tuple(sorted(Z))
AGL = [(a, c) for a in range(p) for c in range(1, p)]
aff = lambda Z, a, c: srt((a + c*z) % p for z in Z)
aglmin = {Z: min(aff(Z, a, c) for a, c in AGL) for Z in SUB}
R0 = sorted(set(aglmin.values()))
# directions of the lines through D: INF = (0,1), slope m = (1,m); point (x,y,z) of S on such a line, normalised as in src/gen_cube.plane
DIRS = {'I': (0, 1), '0': (1, 0), '1': (1, 1)}
def mats():
    """the 6 matrices M (up to scalar) with M permuting {(0,1),(1,0),(1,1)} projectively; M sends old line X to new line perm[X]."""
    out = []
    for perm in itertools.permutations('I01'):
        tgt = dict(zip('I01', perm))   # old line -> new line
        # M e_old = mu * e_new: solve M = [u v] (columns images of (1,0),(0,1)) with M(1,0) ~ dir(tgt['0']), M(0,1) ~ dir(tgt['I']), M(1,1) ~ dir(tgt['1'])
        d0, dI, d1 = DIRS[tgt['0']], DIRS[tgt['I']], DIRS[tgt['1']]
        sol = None
        for s in range(1, p):
            for t in range(1, p):
                v = ((s*d0[0] + t*dI[0]) % p, (s*d0[1] + t*dI[1]) % p)
                if (v[0]*d1[1] - v[1]*d1[0]) % p == 0 and v != (0, 0): sol = (s, t); break
            if sol: break
        s, t = sol; M = ((s*d0[0] % p, t*dI[0] % p), (s*d0[1] % p, t*dI[1] % p))   # rows
        out.append((tgt, M))
    return out
MATS = mats()
def apply_dir(M, d):
    return ((M[0][0]*d[0] + M[0][1]*d[1]) % p, (M[1][0]*d[0] + M[1][1]*d[1]) % p)
def newlam(M, lam):
    x, y = apply_dir(M, (1, lam)); assert x != 0; return y * inv(x) % p
def sigma(M, tgt, lam, Zs):
    """apply diag(M,1) to c = (lam, {'I': Zinf, '0': Z0, '1': Z1}); returns (lam', {new line: Z'})."""
    out = {}
    for X, Z in Zs.items():
        x, y = apply_dir(M, DIRS[X]); n = x if x else y   # normalising coordinate of the image direction
        Y = 'I' if x == 0 else ('0' if y == 0 else ('1' if x == y else None)); assert Y == tgt[X]
        out[Y] = srt(z * inv(n) % p for z in Z)
    return newlam(M, lam), out
LAMCLASS = {}
for lam in range(2, p):
    LAMCLASS[lam] = sorted({newlam(M, lam) for _, M in MATS})
LAMS = sorted({min(v) for v in LAMCLASS.values()})
assert sorted(set(x for v in LAMCLASS.values() for x in v)) == list(range(2, p))

def canon_info(lam, Zinf, Z0, Z1):
    """(is c lex-min in its orbit, |stabiliser of c in G|) for c with lam = min of its class, Z0 AGL-min (asserted)."""
    key = (lam, Z0, Zinf, Z1); stab = 0
    for tgt, M in MATS:
        l2, Zs = sigma(M, tgt, lam, {'I': Zinf, '0': Z0, '1': Z1})
        if l2 < lam: return False, None
        if l2 > lam: continue
        a0 = aglmin[Zs['0']]
        if a0 < Z0: return False, None
        if a0 > Z0: continue
        for a, c in AGL:
            if aff(Zs['0'], a, c) != Z0: continue
            for b in range(p):
                zi = aff(Zs['I'], b, c)
                if zi < Zinf: return False, None
                if zi > Zinf: continue
                z1 = aff(Zs['1'], (a + b) % p, c)
                if z1 < Z1: return False, None
                if z1 == Z1: stab += 1
    return True, stab

def leaves():
    for lam in LAMS:
        for Z0 in R0:
            K0 = [(a, c) for a, c in AGL if aff(Z0, a, c) == Z0]
            for Zinf in SUB:
                if any(aff(Zinf, b, c) < Zinf for _, c in K0 for b in range(p)): continue
                for Z1 in SUB:
                    ok, st = canon_info(lam, Zinf, Z0, Z1)
                    if ok: yield lam, Zinf, Z0, Z1, st

fmt = lambda t: f'{t[0]} ' + ' '.join(','.join(map(str, Z)) for Z in t[1:4])

def canon(lam, Zinf, Z0, Z1):
    """lex-min key over G by brute force (independent of canon_info's pruning)."""
    best = None
    for tgt, M in MATS:
        l2, Zs = sigma(M, tgt, lam, {'I': srt(Zinf), '0': srt(Z0), '1': srt(Z1)})
        for a, c in AGL:
            for b in range(p):
                k = (l2, aff(Zs['0'], a, c), aff(Zs['I'], b, c), aff(Zs['1'], (a + b) % p, c))
                if best is None or k < best: best = k
    return best

def realtest(n, seed=1):
    """random configuration -> its 12 points in PG(2,13); random g in G as an explicit 3x3 matrix (diag(M,1) then a
    perspectivity, plus a random scalar); read the image configuration off the image points; compare canon."""
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../src'))
    from gen_cube import norm
    rnd = random.Random(seed); G = set(); L = None
    for _ in range(n):
        lam = rnd.randrange(2, p); Zs = {X: srt(rnd.sample(range(p), 4)) for X in 'I01'}
        P = [norm((0, 1, z), p) for z in Zs['I']] + [norm((1, 0, z), p) for z in Zs['0']] + [norm((1, 1, z), p) for z in Zs['1']]
        tgt, M = rnd.choice(MATS); a, b, c = rnd.randrange(p), rnd.randrange(p), rnd.randrange(1, p); sc = rnd.randrange(1, p)
        A3 = [[M[0][0], M[0][1], 0], [M[1][0], M[1][1], 0], [0, 0, 1]]
        Hm = [[1, 0, 0], [0, 1, 0], [a, b, c]]
        T = [[sc * sum(Hm[i][k]*A3[k][j] for k in range(3)) % p for j in range(3)] for i in range(3)]
        img = [norm(tuple(sum(T[i][j]*q[j] for j in range(3)) % p for i in range(3)), p) for q in P]
        assert norm(tuple(T[i][2] for i in range(3)), p) == (0, 0, 1)               # D fixed
        Z2 = {'I': srt(q[2] for q in img if q[0] == 0), '0': srt(q[2] for q in img if q[0] == 1 and q[1] == 0),
              '1': srt(q[2] for q in img if q[0] == 1 and q[1] == 1)}
        assert all(len(Z) == 4 for Z in Z2.values())
        x, y = (T[0][0] + T[0][1]*lam) % p, (T[1][0] + T[1][1]*lam) % p; l2 = y * inv(x) % p    # image of the free line
        k1, k2 = canon(lam, Zs['I'], Zs['0'], Zs['1']), canon(l2, Z2['I'], Z2['0'], Z2['1'])
        assert k1 == k2, (lam, Zs, l2, Z2)
        ok, _ = canon_info(k1[0], k1[2], k1[1], k1[3]); assert ok
    print(f'test ok: {n} random configurations, canon invariant under explicit collineations of G; every canon is a leaf')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--write':
        n = 0; tot = 0; h = hashlib.sha256()
        with gzip.open(a[1], 'wt') as f:
            for t in leaves():
                s = fmt(t) + '\n'; f.write(s); h.update(s.encode()); n += 1; tot += 12168 // t[4]
        print(f'{n} leaves, sha256 {h.hexdigest()[:16]}, orbit sizes sum {tot} (expected {11 * len(SUB)**3})')
        assert tot == 11 * len(SUB)**3
    elif a[0] == '--count':
        n = 0; tot = 0
        for t in leaves(): n += 1; tot += 12168 // t[4]; assert 12168 % t[4] == 0
        print(f'{n} leaves; sum of orbit sizes {tot}; expected 11 * 715^3 = {11 * len(SUB)**3}:', 'OK' if tot == 11 * len(SUB)**3 else 'MISMATCH')
    elif a[0] == '--test':
        realtest(int(a[1]))
    elif a[0] == '--info':
        print('lam classes', {l: LAMCLASS[l] for l in LAMS}, '; AGL(1,13)-classes of 4-subsets', len(R0))
