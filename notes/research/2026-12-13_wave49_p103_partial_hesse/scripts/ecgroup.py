"""Group law on a smooth Hesse member E_t: x^3+y^3+z^3 = t xyz over F_p, origin O = (1:-1:0) (a flex).
P*Q = third intersection of line PQ (tangent if P = Q) with E_t, P+Q = O*(P*Q). Generic chord formula
via the restricted binary cubic, so tangency/multiplicities are handled exactly."""
import numpy as np
from pg import norm


def F(v, p, t):
    x, y, z = (int(a) for a in v)
    return (x ** 3 + y ** 3 + z ** 3 - t * x * y * z) % p


def grad(v, p, t):
    x, y, z = (int(a) for a in v)
    return np.array([(3 * x * x - t * y * z) % p, (3 * y * y - t * x * z) % p, (3 * z * z - t * x * y) % p])


def coeffs(A, B, p, t):
    """F(sA+B) = c3 s^3 + c2 s^2 + c1 s + c0 (mod p)."""
    vals = [F((s * np.asarray(A) + np.asarray(B)) % p, p, t) for s in range(4)]
    # Vandermonde solve over F_p
    M = [[pow(s, k, p) for k in range(4)] for s in range(4)]
    # gaussian elimination
    M = [row[:] + [vals[i]] for i, row in enumerate(M)]
    n = 4
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] % p)
        M[c], M[piv] = M[piv], M[c]
        iv = pow(M[c][c], p - 2, p)
        M[c] = [x * iv % p for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                f = M[r][c]
                M[r] = [(a - f * b) % p for a, b in zip(M[r], M[c])]
    c0, c1, c2, c3 = (M[i][n] for i in range(4))
    return c3, c2, c1, c0


def third(Pp, Qq, p, t):
    Pp = np.asarray(Pp) % p; Qq = np.asarray(Qq) % p
    if tuple(norm(Pp, p)[0]) != tuple(norm(Qq, p)[0]):
        c3, c2, c1, c0 = coeffs(Pp, Qq, p, t)     # A=P at s=inf, B=Q at s=0; form s*(c2 s + c1) (c3=c0=0)
        assert c3 == 0 and c0 == 0
        # roots of s(c3 s^2 + c2 s + c1) in (s:1) plus s=inf: F(sA+B)/s ... third root s = -c1/c2 ; if c2 == 0, third = A (s=inf)
        if c2 == 0:
            return norm(Pp, p)[0]
        s = (-c1) * pow(c2, p - 2, p) % p
        return norm((s * Pp + Qq) % p, p)[0]
    # tangent at P
    g = grad(Pp, p, t)
    # pick B on tangent line g.X = 0, B != P
    for B in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1], [1, 1, 1], [1, 2, 3]):
        B = np.array(B)
        # project B onto line: choose B' = B x ... simpler: B' = cross(g, B) lies on line g
        Bp = np.cross(g, B) % p
        if Bp.any() and tuple(norm(Bp, p)[0]) != tuple(norm(Pp, p)[0]):
            break
    c3, c2, c1, c0 = coeffs(Pp, Bp, p, t)        # s^2 factor at s = inf: c3 = c2 = 0 ; form c1 s + c0
    assert c3 == 0 and c2 == 0
    if c1 == 0:
        return norm(Pp, p)[0]                    # flex: tangent meets with multiplicity 3
    s = (-c0) * pow(c1, p - 2, p) % p
    return norm((s * Pp + Bp) % p, p)[0]


def add(Pp, Qq, p, t, O=(1, -1, 0)):
    return third(np.array(O) % p, third(Pp, Qq, p, t), p, t)


def mul(n, Pp, p, t, O=(1, -1, 0)):
    R = norm(np.array(O) % p, p)[0]
    for _ in range(n):
        R = add(R, Pp, p, t, O)
    return R
