# Independent reviewer code: log-table model of PG(2,q) = F_Q^*/F_q^*, point i mod N, coset = i mod m.
import itertools, random, sys
import numpy as np
from math import comb, factorial
from sympy import factorint, divisors, isprime

def prim_poly(p, n, seed=0):
    rng = random.Random(seed); Q = p**n
    pf = list(factorint(Q-1))
    while True:
        f = [rng.randrange(p) for _ in range(n)]  # x^n = sum f[i] x^i
        if f[0] == 0: continue
        # build exp table by multiplication by x
        ok = True
        exp = np.zeros((Q-1, n), dtype=np.int64)
        v = [1]+[0]*(n-1)
        seen_one = False
        for i in range(Q-1):
            exp[i] = v
            top = v[-1]
            v = [0]+v[:-1]
            if top:
                v = [(v[k]+top*f[k]) % p for k in range(n)]
            if i < Q-2 and v == [1]+[0]*(n-1):
                ok = False; break
        if ok and v == [1]+[0]*(n-1):
            return exp

_cache = {}
def line_L(p, r):
    q = p**r; n = 3*r; Q = q**3; N = q*q+q+1
    if (p, r) in _cache: return _cache[(p, r)]
    exp = prim_poly(p, n)
    i = np.arange(N)
    tr = (exp[i] + exp[(i*q) % (Q-1)] + exp[(i*q*q) % (Q-1)]) % p
    pts = i[~tr.any(axis=1)]
    assert len(pts) == q+1, (len(pts), q)
    _cache[(p, r)] = (q, N, pts)
    return q, N, pts

def profile(p, r, m):
    q, N, pts = line_L(p, r)
    assert N % m == 0
    L = np.bincount(pts % m, minlength=m).astype(np.int64)
    return q, N, L

def loads(L, T):
    m = len(L); c = np.arange(m)
    return sum(L[(t - c) % m] for t in T)

def ff(x, j):
    x = x.astype(float); o = np.ones_like(x)
    for i in range(j): o *= (x - i)
    return o.mean()

def partitions(s):
    if not s: yield []; return
    f, rest = s[0], s[1:]
    for P in partitions(rest):
        for i in range(len(P)): yield P[:i]+[[f]+P[i]]+P[i+1:]
        yield [[f]]+P

PARTS = {r: [(np.prod([(-1)**(len(B)-1)*factorial(len(B)-1) for B in P]), P) for P in partitions(list(range(r)))] for r in range(0, 6)}

def M_formula(L, T, j, q):
    """Prop 1 via r-decomposition with W_r over nonzero u (reviewer implementation)."""
    m = len(L); c = np.arange(m)
    g = np.array([np.sum(L*np.exp(2j*np.pi*u*c/m)) for u in range(m)])   # g_u = sum L(c) e(uc/m)
    ind = np.zeros(m); ind[list(T)] = 1
    a = np.array([np.sum(ind*np.exp(-2j*np.pi*u*c/m))/m for u in range(m)])
    rho = len(T)/m
    tot = 0
    for r in range(0, j+1):
        if r == 0: W = 1
        elif r == 1: W = 0
        else:
            W = 0
            for u in itertools.product(range(1, m), repeat=r-1):
                last = (-sum(u)) % m
                if last == 0: continue
                uu = u+(last,)
                coef = np.prod([a[x] for x in uu])
                V = 0
                for mu, P in PARTS[r]:
                    V += mu*np.prod([g[sum(uu[i] for i in B) % m] for B in P])
                W += coef*V
        falling = np.prod([q+1-r-i for i in range(j-r)]) if j > r else 1
        tot += comb(j, r)*rho**(j-r)*falling*W
    return tot.real if hasattr(tot, 'real') else tot

def sm_bound(j, mu, m, q):
    b = comb(j, 2)*(mu**j+mu**(j-1))/(q+1)
    for r in range(3, j+1):
        b += np.prod(range(j-r+1, j+1))*mu**(j-r/2)*m**(r/2-1)
    return b
