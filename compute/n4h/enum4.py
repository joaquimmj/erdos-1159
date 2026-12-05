#!/usr/bin/env python3
"""H-candidates for exactly n = 4 triple slopes on a 2-secant l (q = 13, |S| = 24, f = 3), frame of compute/n5h:
l = line at infinity, V = vertical direction (any non-triple point of l), triple slopes T = {0, 1, m3, m4},
e1 = 0 (translation), root set at slope 0 minimal among its scalar multiples. H = X^3 + e2(Y) X - e3(Y),
deg e2 <= 2, deg e3 <= 3; at m in T, H(X, m) has 3 distinct roots in GF(13) (the intercepts of the three 4-lines).
T is restricted to canonical representatives of 4-sets under AGL(1,13) (slope action of the maps fixing l and V).
usage: enum4.py  -> lines 'CAND T=0,1,m3,m4 R=../../../..'"""
import itertools, sys
p = 13
inv = lambda x: pow(x, p - 2, p)
Z = [c for c in itertools.combinations(range(p), 3) if sum(c) % p == 0]          # 22 zero-sum root sets
def canonT(Tset):  # lexmin sorted image of Tset containing 0,1 over affine maps sending an ordered pair to (0,1)
    best = None
    for u, v in itertools.permutations(Tset, 2):
        a = inv((v - u) % p); im = tuple(sorted(((m - u) * a) % p for m in Tset))
        best = im if best is None or im < best else best
    return best
TREPS = sorted({canonT(T) for T in itertools.combinations(range(p), 4)})
def scalar_min(r): return all(tuple(sorted(x * al % p for x in r)) >= r for al in range(2, p))
ROOTS = {}
for a in range(p):
    for b in range(p):
        ROOTS[(a, b)] = tuple(x for x in range(p) if (x ** 3 + a * x - b) % p == 0)
def e2e3(r): return (r[0]*r[1] + r[0]*r[2] + r[1]*r[2]) % p, (r[0]*r[1]*r[2]) % p
def lag(ms, vals, y):
    s = 0
    for k in range(3):
        num = den = 1
        for k2 in range(3):
            if k2 != k: num = num * (y - ms[k2]) % p; den = den * (ms[k] - ms[k2]) % p
        s += num * inv(den) * vals[k]
    return s % p
def cands(T):
    _, _, m3, m4 = T; ms = (0, 1, m3)
    for r0 in Z:
        if not scalar_min(r0): continue
        for r1 in Z:
            for r3 in Z:
                E = [e2e3(r) for r in (r0, r1, r3)]
                ev2 = lag(ms, [e[0] for e in E], m4); ev3 = lag(ms, [e[1] for e in E], m4)
                w = m4 * (m4 - 1) * (m4 - m3) % p
                for t in range(p):
                    rt = ROOTS[(ev2, (ev3 + t * w) % p)]
                    if len(rt) == 3: yield (r0, r1, r3, rt)
def images(T, R):
    """normal forms (T, e1 = 0, R0 scalar-minimal) of the images of candidate (T, R) under the lifts
    (a,b) -> (a, mu a + lam b) of the slope maps m -> lam m + mu stabilising T, then translation, then scalar."""
    out = []
    for lam in range(1, p):
        for mu in range(p):
            if sorted((lam * m + mu) % p for m in T) != list(T): continue
            R1 = {(lam * m + mu) % p: [lam * d % p for d in r] for m, r in zip(T, R)}   # d' = lam d
            c0 = sum(R1[0]) % p; c1 = (sum(R1[1]) - c0) % p                    # e1'(m) = c0 + c1 m
            eps, beta = (-c0) * inv(3) % p, c1 * inv(3) % p                    # d -> d + eps - m beta
            R2 = {m: [(d + eps - m * beta) % p for d in r] for m, r in R1.items()}
            assert all(sum(r) % p == 0 for r in R2.values())
            best = min(tuple(sorted(x * al % p for x in R2[0])) for al in range(1, p))
            for al in range(1, p):
                if tuple(sorted(x * al % p for x in R2[0])) == best:
                    out.append(tuple(tuple(sorted(x * al % p for x in R2[m])) for m in T))
    return out
def canon_cands():   # one candidate per orbit of the group above (assert: every minimal image is itself a candidate)
    allc = {T: set(cands(T)) for T in TREPS}
    for T in TREPS:
        for R in sorted(allc[T]):
            im = images(T, R); mn = min(im)
            assert R in im and mn in allc[T]
            if R == mn: yield T, R
def tag(T, R): return 'T=' + ','.join(map(str, T)) + ' R=' + '/'.join(','.join(map(str, r)) for r in R)
if __name__ == '__main__':
    if '--canon' in sys.argv:
        n = 0
        for T, R in canon_cands(): print('CAND', tag(T, R)); n += 1
        print(f'{n} canonical candidates', file=sys.stderr); sys.exit()
    tot = 0
    for T in TREPS:
        n = 0
        for R in cands(T): print('CAND', tag(T, R)); n += 1
        tot += n; print(f'T={T}: {n}', file=sys.stderr)
    print(f'{len(TREPS)} T reps, {tot} candidates', file=sys.stderr)
