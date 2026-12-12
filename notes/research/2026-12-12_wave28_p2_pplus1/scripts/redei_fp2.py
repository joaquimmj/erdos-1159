"""Section 2 check: Redei polynomial of S evaluated at imaginary lines of PG(2,p^2).
For P not in S, u = u0 + t*u1 (u0,u1 real lines through P, t in F_{p^2}\\F_p):
   R(u)^(p-1) = prod_{L through P, L != u1} (t - mu_L)^((p-1) x_L)      (formula F)
so R(u)^(p-1) is a function of the pencil loads x_L at P only (weight-linear, valued in mu_{p+1}).
Also: every imaginary line contains exactly one real point; zeta_t : PG(1,p) -> mu_{p+1} is a bijection.
"""
import random, itertools
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import norm
random.seed(2)

class F2:
    def __init__(s, p):
        s.p = p
        s.nu = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
    def mul(s, x, y):
        p = s.p
        return ((x[0] * y[0] + s.nu * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)
    def add(s, x, y): return ((x[0] + y[0]) % s.p, (x[1] + y[1]) % s.p)
    def pw(s, x, e):
        r = (1, 0)
        e %= (s.p * s.p - 1)
        while e:
            if e & 1: r = s.mul(r, x)
            x = s.mul(x, x); e >>= 1
        return r

def dot(Q, u, F):   # Q real, u in F_{p^2}^3
    r = (0, 0)
    for a, b in zip(Q, u):
        r = F.add(r, (a * b[0] % F.p, a * b[1] % F.p))
    return r

def run(p, trials=60):
    F = F2(p)
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    ok = 0
    for _ in range(trials):
        S = random.sample(pts, random.randint(1, len(pts) // 2))
        out = [P for P in pts if P not in S]
        P = random.choice(out)
        lines_P = [L for L in pts if sum(a * b for a, b in zip(L, P)) % p == 0]
        u0, u1 = random.sample(lines_P, 2)
        while True:
            t = (random.randrange(p), random.randrange(1, p))   # t not in F_p
            break
        u = [F.add((a, 0), F.mul(t, (b, 0))) for a, b in zip(u0, u1)]
        # imaginary line u: count real points on it
        real_on_u = [Q for Q in pts if dot(Q, u, F) == (0, 0)]
        assert real_on_u == [P], real_on_u
        R = (1, 0)
        for Q in S:
            R = F.mul(R, dot(Q, u, F))
        lhs = F.pw(R, p - 1)
        rhs = (1, 0)
        for L in lines_P:
            if L == u1: continue
            xL = sum(1 for Q in S if sum(a * b for a, b in zip(L, Q)) % p == 0)
            Q0 = next(Q for Q in pts if Q != P and sum(a * b for a, b in zip(L, Q)) % p == 0)
            mu = (-sum(a * b for a, b in zip(Q0, u0)) * pow(sum(a * b for a, b in zip(Q0, u1)) % p, -1, p)) % p
            rhs = F.mul(rhs, F.pw(F.add(t, (-mu % p, 0)), (p - 1) * xL))
        ok += (lhs == rhs)
        # zeta_t bijection onto mu_{p+1}
        zs = {F.pw(F.add(t, (-m % p, 0)), p - 1) for m in range(p)} | {(1, 0)}
        assert len(zs) == p + 1 and all(F.pw(z, p + 1) == (1, 0) for z in zs)
    print(f"p={p}: formula F holds in {ok}/{trials} random (S,P,u0,u1,t); unique real point on u; zeta_t bijective")

for p in [5, 7, 11, 13]:
    run(p, 60 if p < 13 else 25)
