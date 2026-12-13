#!/usr/bin/env python3
r"""Check Proposition R (root-of-unity Redei polynomial, Fourier-dual form of blocking) on point sets.

S in PG(2,p), p prime; l_inf a tangent line of S with S ∩ l_inf = {d0}; S' = S \ l_inf in AG(2,p).
Phi_r(y) = sum_{A ⊂ S', |A| ≡ r (mod p), sum(A) = y} (-1)^((|A|-r)/p),  r = 0..p-1.
Prop R: every line not through d0 meets S'  <=>  for every r, Phi_r is constant on each affine line through d0.
Usage: python3 prop_r_check.py p FILE   (FILE: one point per line, homogeneous coords 'x y z', '#' comments)
Prints, for the given set and for a damaged copy (one point removed so that a line misses S),
whether Phi_r is constant along the lines through d0, and (control) along the lines of another direction.
"""
import sys, itertools

def read(fn):
    pts = []
    for l in open(fn):
        l = l.split("#")[0].split()
        if len(l) >= 3:
            pts.append(tuple(int(a) for a in l[:3]))
    return pts

def norm(v, p):
    for c in v:
        if c % p:
            inv = pow(c, p - 2, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError

def all_points(p):
    return [norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v) and norm(v, p) == v]

def dot(a, b, p):
    return sum(x * y for x, y in zip(a, b)) % p

def loads(S, p):
    L = all_points(p)  # lines have the same coordinates as points
    return {l: sum(1 for P in S if dot(l, P, p) == 0) for l in L}

def frame(l, p):
    # rows r1, r2 completing l to an invertible matrix
    for r1 in all_points(p):
        for r2 in all_points(p):
            M = (r1, r2, l)
            det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                   + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % p
            if det:
                return r1, r2
    raise ValueError

def phi(S, p, l):
    r1, r2 = frame(l, p)
    aff, inf = [], []
    for P in S:
        u, v, w = dot(r1, P, p), dot(r2, P, p), dot(l, P, p)
        if w:
            iw = pow(w, p - 2, p); aff.append(((u * iw) % p, (v * iw) % p))
        else:
            inf.append((u, v))
    # DP over subsets: state (size mod 2p, y) -> count
    cnt = {(0, (0, 0)): 1}
    for (a, b) in aff:
        new = dict(cnt)
        for (k, (y1, y2)), c in cnt.items():
            key = ((k + 1) % (2 * p), ((y1 + a) % p, (y2 + b) % p))
            new[key] = new.get(key, 0) + c
        cnt = new
    Phi = [[[0] * p for _ in range(p)] for _ in range(p)]
    for (k, (y1, y2)), c in cnt.items():
        r = k % p
        Phi[r][y1][y2] += c if k < p else -c
    return Phi, inf, len(aff)

def constant_along(Phi, p, d):
    # lines y + t d ; d = (d1, d2) direction vector
    ok = True
    for r in range(p):
        for y1 in range(p):
            for y2 in range(p):
                if Phi[r][y1][y2] != Phi[r][(y1 + d[0]) % p][(y2 + d[1]) % p]:
                    ok = False
    return ok

def run(S, p, tag):
    ld = loads(S, p)
    tang = [l for l, x in ld.items() if x == 1]
    l = tang[0]
    Phi, inf, n = phi(S, p, l)
    d0 = inf[0]
    other = (1, 0) if (d0[1] % p) else (0, 1)
    print("%s: |S|=%d, loads %d..%d, empty lines %d, tangent l_inf=%s, |S'|=%d, d0 dir=%s: Phi_r constant along d0-lines: %s; control (direction %s): %s"
          % (tag, len(S), min(ld.values()), max(ld.values()), sum(1 for x in ld.values() if x == 0), l, n, d0,
             constant_along(Phi, p, d0), other, constant_along(Phi, p, other)))
    return l, d0

p, fn = int(sys.argv[1]), sys.argv[2]
S = [norm(P, p) for P in read(fn)]
l, d0 = run(S, p, "witness")
# damage: remove an affine point that is the unique point of some line not through d0's point
ld = loads(S, p)
d0pt = [P for P in S if dot(l, P, p) == 0][0]
for P in S:
    if P == d0pt:
        continue
    if any(x == 1 and dot(m, P, p) == 0 and dot(m, d0pt, p) != 0 and m != l for m, x in ld.items()):
        S2 = [Q for Q in S if Q != P]
        # keep l_inf tangent with the same d0: l is still a tangent of S2 (P not on l)
        Phi, inf, n = phi(S2, p, l)
        ld2 = loads(S2, p)
        print("damaged (removed %s): empty lines %d (all off d0: %s): Phi_r constant along d0-lines: %s"
              % (P, sum(1 for x in ld2.values() if x == 0),
                 all(dot(m, d0pt, p) != 0 for m, x in ld2.items() if x == 0), constant_along(Phi, p, d0)))
        break
