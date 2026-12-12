"""PG(2,64) in coordinates over GF(64) = GF(2)[x]/(x^6+x+1); collineations P -> M * P^(2^e).
Shared by groups64.py and verify64.py."""
import itertools

Q = 64
POLY = 0b1000011  # x^6 + x + 1
EXP = [0] * 126
LOG = [0] * 64
x = 1
for i in range(63):
    EXP[i] = x; LOG[x] = i
    x <<= 1
    if x & 64:
        x ^= POLY
assert x == 1 and len(set(EXP[:63])) == 63
for i in range(63, 126):
    EXP[i] = EXP[i - 63]


def mul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]


def inv(a):
    return EXP[(63 - LOG[a]) % 63]


def pw(a, e):
    if a == 0:
        return 0 if e else 1
    return EXP[(LOG[a] * e) % 63]


def frob(a, e):
    return pw(a, 1 << e) if e else a


def norm(v):
    for c in v:
        if c:
            ic = inv(c)
            return tuple(mul(ic, t) for t in v)
    raise ValueError


PTS = []
for a in range(64):
    for b in range(64):
        PTS.append((1, a, b))
for b in range(64):
    PTS.append((0, 1, b))
PTS.append((0, 0, 1))
N = len(PTS)
assert N == 4161
PIDX = {p: i for i, p in enumerate(PTS)}
LINES = PTS  # same normalised triples as dual coordinates


def dot(u, v):
    return mul(u[0], v[0]) ^ mul(u[1], v[1]) ^ mul(u[2], v[2])


def build_incidence():
    # points on each line
    on = [[] for _ in range(N)]
    for li, L in enumerate(LINES):
        for pi, P in enumerate(PTS):
            if dot(L, P) == 0:
                on[li].append(pi)
    return on


def cross(u, v):
    return (mul(u[1], v[2]) ^ mul(u[2], v[1]),
            mul(u[2], v[0]) ^ mul(u[0], v[2]),
            mul(u[0], v[1]) ^ mul(u[1], v[0]))


def apply_pt(g, P):
    M, e = g
    Pf = tuple(frob(c, e) for c in P)
    return norm(tuple(mul(M[r][0], Pf[0]) ^ mul(M[r][1], Pf[1]) ^ mul(M[r][2], Pf[2]) for r in range(3)))


def perm(g):
    return [PIDX[apply_pt(g, P)] for P in PTS]


def line_perm(g, pperm, on):
    out = []
    for li in range(N):
        a, b = on[li][0], on[li][1]
        L2 = norm(cross(PTS[pperm[a]], PTS[pperm[b]]))
        out.append(PIDX[L2])
    return out
