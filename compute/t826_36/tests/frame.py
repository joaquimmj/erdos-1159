"""Projective plane PG(2,p) helpers and the affine frame of gen_d.py: L_inf = line through X0, X1, D;
X0 -> direction of slope 0, X1 -> slope 1, D -> vertical; O (off L_inf) -> origin."""
import itertools
def norm(v, p):
    v = [x % p for x in v]; f = next(x for x in v if x); i = pow(f, -1, p); return tuple(x * i % p for x in v)
def pts(p): return sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
def dot(u, v, p): return sum(a * b for a, b in zip(u, v)) % p
def cross(u, v, p): return norm(tuple(u[(i+1) % 3]*v[(i+2) % 3] - u[(i+2) % 3]*v[(i+1) % 3] for i in range(3)), p)
def inv3(M, p):
    a, b, c = M[0]; d, e, f = M[1]; g, h, i = M[2]
    det = (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)) % p; di = pow(det, -1, p)
    adj = [[e*i - f*h, c*h - b*i, b*f - c*e], [f*g - d*i, a*i - c*g, c*d - a*f], [d*h - e*g, b*g - a*h, a*e - b*d]]
    return [[x * di % p for x in r] for r in adj]
def mul(M, v, p): return tuple(sum(M[r][k] * v[k] for k in range(3)) % p for r in range(3))
def frame(X0, X1, D, O, p):
    """returns aff: projective point -> affine (a, b) or None (on L_inf)"""
    for lam in range(1, p):              # X1 = lam X0 + mu D (projectively)
        for mu in range(1, p):
            if norm([lam * x + mu * d for x, d in zip(X0, D)], p) == norm(X1, p): break
        else: continue
        break
    B = [[lam * X0[r], mu * D[r], O[r]] for r in range(3)]
    Bi = inv3(B, p)
    def aff(P):
        f = mul(Bi, P, p)
        return None if f[2] == 0 else (f[0] * pow(f[2], -1, p) % p, f[1] * pow(f[2], -1, p) % p)
    return aff
