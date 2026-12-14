"""Point-set families in PG(2,p) whose description grows with p.

usage: python3 gen.py FAMILY p seed [params...]   -> triples "x y z" on stdout

Families
  rand rho            Bernoulli(rho) on all points (baseline)
  tern r              ternary 'linear set': <sum eps_i u_i>, eps in {-1,0,1}^r, u_i random in F_p^3
  terntheta r         same with u_i = theta^i, theta a root of an irreducible cubic (F_{p^3} as F_p^3)
  digit b r           <sum d_i u_i>, d_i in [0,b), u_i random
  mono k J            union of J curves y = a_j x^k (+ x = 0 axis points), a_j random, k ~ p^(1/2)
  dgraph J            union of J graphs y = a_j*swap(x) + c_j, swap = base-b digit swap, b = ceil(sqrt p)
  polar k             conic-polar Schreier family: poles of secants {x, g x}, g in T (k random elements of
                      PGL(2,p), no involutions), plus conic points fixed by some g
  polargreedy k       as polar, but T chosen greedily to cover the involutions (set cover), k elements max
"""
import sys, random

def inv(a, p): return pow(a % p, p - 2, p)

def irreducible_cubic(p, rng):
    while True:
        a, b, c = (rng.randrange(p) for _ in range(3))
        if c == 0: continue
        if all((x * x * x + a * x * x + b * x + c) % p for x in range(p)):
            return a, b, c

def linear_combos(p, us, digits):
    out = {}
    vecs = [(0, 0, 0)]
    for u in us:
        new = []
        for v in vecs:
            for d in digits:
                new.append(((v[0] + d * u[0]) % p, (v[1] + d * u[1]) % p, (v[2] + d * u[2]) % p))
        vecs = new
    for v in vecs:
        if v != (0, 0, 0):
            # normalise
            if v[2]: i = inv(v[2], p); key = (v[0] * i % p, v[1] * i % p, 1)
            elif v[0]: i = inv(v[0], p); key = (1, v[1] * i % p, 0)
            else: key = (0, 1, 0)
            out[key] = 1
    return list(out)

def conic_point(t, p):
    # P^1 -> conic y^2 = xz : t -> (t^2 : t : 1) ... use (1 : t : t^2) with t = p meaning infinity
    if t == p: return (0, 0, 1)
    return (1, t, t * t % p)

def pole_of_secant(a, b, p):
    # conic X Z = Y^2 param (1:t:t^2); tangent at t: t^2 X - 2 t Y + Z = 0
    # intersection of tangents at a, b: (1 : (a+b)/2 : a b); at infinity tangent is X = 0
    if a == p: a, b = b, a
    if b == p: return (0, 1, 2 * a % p)  # tangents X=0 and a^2X-2aY+Z=0 -> (0:1:2a)
    return (2, (a + b) % p, 2 * a * b % p)

def mob(g, x, p):
    a, b, c, d = g
    if x == p:
        return p if c == 0 else a * inv(c, p) % p
    num, den = (a * x + b) % p, (c * x + d) % p
    return p if den == 0 else num * inv(den, p) % p

def rand_pgl(p, rng, allow_inv=False):
    while True:
        g = tuple(rng.randrange(p) for _ in range(4))
        if (g[0] * g[3] - g[1] * g[2]) % p == 0: continue
        if not allow_inv and (g[0] + g[3]) % p == 0: continue  # trace 0 = involution
        return g

def polar_set(p, T):
    S = set()
    for g in T:
        for x in range(p + 1):
            y = mob(g, x, p)
            if y == x: S.add(conic_point(x, p))
            else: S.add(pole_of_secant(x, y, p))
    return list(S)

def split_mask(p, g):
    """bitmask over involutions iota (trace-zero matrices [[u,v],[w,-u]] up to scalar, det != 0)
    of 'g^{-1} iota has a fixed point on P^1(F_p)'; returns dict index->bool via list."""
    a, b, c, d = g
    # g^{-1} ~ [[d,-b],[-c,a]]
    res = []
    for (u, v, w) in INVOL:
        # M = g^{-1} iota
        m11 = (d * u - b * w) % p; m12 = (d * v + b * u) % p
        m21 = (-c * u + a * w) % p; m22 = (-c * v - a * u) % p
        tr = (m11 + m22) % p; det = (m11 * m22 - m12 * m21) % p
        disc = (tr * tr - 4 * det) % p
        res.append(disc == 0 or pow(disc, (p - 1) // 2, p) == 1)
    return res

INVOL = []

def main():
    fam, p, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    a = sys.argv[4:]
    rng = random.Random(seed * 1000003 + p)
    pts = []
    if fam == 'rand':
        rho = float(a[0])
        for x in range(p):
            for y in range(p):
                if rng.random() < rho: pts.append((x, y, 1))
        for m in range(p):
            if rng.random() < rho: pts.append((1, m, 0))
        if rng.random() < rho: pts.append((0, 1, 0))
    elif fam in ('tern', 'terntheta', 'digit'):
        r = int(a[-1])
        if fam == 'digit': digits = range(int(a[0]))
        else: digits = (-1, 0, 1)
        if fam == 'terntheta':
            A, B, C = irreducible_cubic(p, rng)
            # theta^i as vectors in basis 1, theta, theta^2 with theta^3 = -A th^2 - B th - C
            v = (1, 0, 0); us = []
            for i in range(r):
                us.append(v)
                v = ((-C * v[2]) % p, (v[0] - B * v[2]) % p, (v[1] - A * v[2]) % p)
            # random projective change of coordinates is irrelevant for loads
        else:
            us = [tuple(rng.randrange(p) for _ in range(3)) for _ in range(r)]
        pts = linear_combos(p, us, digits)
    elif fam == 'mono':
        k, J = int(a[0]), int(a[1])
        for j in range(J):
            aj = rng.randrange(1, p)
            for x in range(p): pts.append((x, aj * pow(x, k, p) % p, 1))
    elif fam == 'dgraph':
        J = int(a[0]); b = 1
        while b * b < p: b += 1
        def swap(x): return ((x % b) * b + x // b) % p
        for j in range(J):
            aj, cj = rng.randrange(1, p), rng.randrange(p)
            for x in range(p): pts.append((x, (aj * swap(x) + cj) % p, 1))
    elif fam in ('polar', 'polargreedy'):
        k = int(a[0])
        if fam == 'polar':
            T = [rand_pgl(p, rng) for _ in range(k)]
        else:
            for u in range(p):
                for v in range(p):
                    for w in ([0, 1] if False else range(p)):
                        pass
            # enumerate involutions: projective points (u:v:w) with -u^2 - v w != 0
            seen = []
            for (u, v, w) in [(1, v, w) for v in range(p) for w in range(p)] + [(0, 1, w) for w in range(p)] + [(0, 0, 1)]:
                if (-u * u - v * w) % p: seen.append((u, v, w))
            INVOL.extend(seen)
            uncovered = set(range(len(INVOL)))
            T = []
            cand = int(a[1]) if len(a) > 1 else 40
            while uncovered and len(T) < k:
                best, bs, bm = None, -1, None
                for _ in range(cand):
                    g = rand_pgl(p, rng); m = split_mask(p, g)
                    sc = sum(1 for i in uncovered if m[i])
                    if sc > bs: best, bs, bm = g, sc, m
                T.append(best); uncovered = {i for i in uncovered if not bm[i]}
                print('# k=%d uncovered involutions=%d' % (len(T), len(uncovered)), file=sys.stderr)
        pts = polar_set(p, T)
    else:
        raise SystemExit('unknown family')
    print('\n'.join('%d %d %d' % t for t in pts))

if __name__ == '__main__':
    main()
