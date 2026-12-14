"""Plane cubics over F_p (p > 3 prime): representatives of the projective classes of absolutely
irreducible cubics, each returned as its set X of smooth rational points in PG(2,p).

Points are normalised triples (x,y,1), (1,m,0), (0,1,0).
Classes produced:
  ('W', a, b)        smooth, y^2 = x^3 + a x + b, one per F_p-isomorphism class (has a rational flex);
  ('N', a, b, P0)    the same curve embedded by |2O + P0| with P0 not in 3E(F_p) (no rational flex);
                     one P0 per class of E(F_p)/3E(F_p) modulo +-1 (duplicates possible when j = 0, 1728);
  ('cusp',)          y = x^3 (smooth locus: affine points);
  ('node+',), ('node-',)   y^2 = x^2 (x+1) and y^2 = nu x^2 (x+1) (split / non-split node)
                     (for p = 1 mod 3, resp. p = 2 mod 3, these have further classes without rational
                      flex, which are NOT generated here).
"""
import itertools


def norm(P, p):
    x, y, z = [c % p for c in P]
    if z:
        i = pow(z, -1, p)
        return (x * i % p, y * i % p, 1)
    if x:
        i = pow(x, -1, p)
        return (1, y * i % p, 0)
    return (0, 1, 0)


def ec_points(p, a, b):
    pts = [None]
    for x in range(p):
        r = (x ** 3 + a * x + b) % p
        for y in range(p):
            if y * y % p == r:
                pts.append((x, y))
    return pts


def ec_add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        l = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else:
        l = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (l * l - x1 - x2) % p
    return (x3, (l * (x1 - x3) - y1) % p)


def ec_mul(k, P, a, p):
    R = None
    for _ in range(k):
        R = ec_add(R, P, a, p)
    return R


def weierstrass_classes(p):
    seen, out = set(), []
    for a in range(p):
        for b in range(p):
            if (4 * a ** 3 + 27 * b * b) % p == 0:
                continue
            orb = frozenset((a * pow(l, 4, p) % p, b * pow(l, 6, p) % p) for l in range(1, p))
            if orb in seen:
                continue
            seen.add(orb)
            out.append((a, b))
    return out


def embed_2O_P0(p, a, b, P0):
    """image of E under (1 : x : (y+y0)/(x-x0))."""
    x0, y0 = P0
    X = []
    for P in ec_points(p, a, b):
        if P is None:
            X.append((0, 1, 0))
        elif P == P0:
            X.append((0, 0, 1))
        else:
            x, y = P
            if x != x0:
                f = (y + y0) * pow(x - x0, -1, p) % p
            else:       # P = -P0, y = -y0 != y0
                f = (x * x + x * x0 + x0 * x0 + a) * pow(y - y0, -1, p) % p
            X.append(norm((1, x, f), p))
    return X


def classes(p, singular=True):
    out = []
    for (a, b) in weierstrass_classes(p):
        pts = ec_points(p, a, b)
        X = [(0, 1, 0)] + [(x, y, 1) for (x, y) in pts[1:]]
        out.append((('W', a, b), X))
        N = len(pts)
        if N % 3 == 0:
            triple = set(ec_mul(3, P, a, p) for P in pts)
            # cosets of 3E, modulo +-1
            done = set()
            for P0 in pts:
                if P0 is None or P0 in triple or P0 in done:
                    continue
                coset = set(ec_add(P0, T, a, p) for T in triple)
                neg = set((None if Q is None else (Q[0], (-Q[1]) % p)) for Q in coset)
                done |= coset | neg
                if P0[1] == 0:
                    # 2-torsion P0: -P0 = P0, formula for P=-P0 not needed; still fine
                    pass
                out.append((('N', a, b, P0), embed_2O_P0(p, a, b, P0)))
    if singular:
        out.append((('cusp',), [(u, pow(u, 3, p), 1) for u in range(p)]))
        Xn = [(0, 1, 0)] + [((t * t - 1) % p, t * (t * t - 1) % p, 1) for t in range(p) if (t * t - 1) % p]
        out.append((('node+',), Xn))
        nu = next(v for v in range(2, p) if pow(v, (p - 1) // 2, p) == p - 1)
        inu = pow(nu, -1, p)
        Xm = [(0, 1, 0)] + [((t * t * inu - 1) % p, t * (t * t * inu - 1) % p, 1) for t in range(p)]
        out.append((('node-',), Xm))
    return out


def plane(p):
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(1, m, 0) for m in range(p)] + [(0, 1, 0)]
    idx = {P: i for i, P in enumerate(pts)}
    lines = []
    for L in pts:  # same normal forms used for line coordinates
        lines.append([idx[P] for P in pts if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % p == 0])
    return pts, idx, lines


if __name__ == '__main__':
    import sys
    p = int(sys.argv[1])
    pts, idx, lines = plane(p)
    cl = classes(p)
    print(p, 'classes', len(cl))
    for name, X in cl:
        Xi = set(idx[P] for P in X)
        assert len(Xi) == len(X)
        prof = {}
        for l in lines:
            k = len(Xi.intersection(l))
            prof[k] = prof.get(k, 0) + 1
        assert max(prof) <= 3, (name, prof)
        print(name, 'N=%d' % len(X), dict(sorted(prof.items())))
