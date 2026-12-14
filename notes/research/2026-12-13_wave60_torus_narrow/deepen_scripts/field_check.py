"""Small-field test of the chain  exact generic-load law -> even Bonferroni sum S_J -> model nu  (deepen.md Section 5).
Own finite-field arithmetic: prime fields and GF(3^r) (r = 2, 3) by exp/log tables of a primitive element.
Sets: S_0 = union over curves kappa of {(a, kappa a^t): a in F*, [a] in B_kappa} (s = 1, so u = 0, v = 1).
For each set: generic-load law over all (q-1)^2 lines y = alpha x + beta (alpha beta != 0), P(0), factorial
moments M_1..M_6, S_J = sum_{i<=J} (-1)^i M_i / i! for J = 4, 6; the same for the model nu (Definition 2, exact);
the Theorem-B-infinity error budget Err_J = sum_{i<=J} 5(i+4) t^i e^{i-1} mu^i / (i! sqrt q);
and whether the hypothesis char not dividing s t (t-s) holds."""
import numpy as np
from math import comb, factorial, sqrt, perm
from itertools import product
import sys
sys.path.insert(0, '.')
from kappa_uniform_lib import curve_law_float

def gf(p, r):
    q = p**r
    if r == 1:
        g = next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in range(2, p) if (p - 1) % f == 0 and all(f % d for d in range(2, f))))
        exp_ = [pow(g, k, p) for k in range(p - 1)]
        add = lambda a, b: (a + b) % p
        neg = lambda a: (-a) % p
    else:
        # elements = base-p digit vectors encoded as ints; find primitive polynomial x^r = c(x)
        def mulx(v, c):
            d = [(v // p**i) % p for i in range(r)]
            top = d[-1]; d = [0] + d[:-1]
            d = [(d[i] + top * c[i]) % p for i in range(r)]
            return sum(d[i] * p**i for i in range(r))
        for c in product(range(p), repeat=r):
            if c[0] == 0: continue
            v = 1; seen = []
            for k in range(q - 1): seen.append(v); v = mulx(v, c)
            if v == 1 and len(set(seen)) == q - 1: exp_ = seen; break
        def add(a, b): return sum((((a // p**i) % p + (b // p**i) % p) % p) * p**i for i in range(r))
        def neg(a): return sum(((-((a // p**i) % p)) % p) * p**i for i in range(r))
    log_ = {x: k for k, x in enumerate(exp_)}
    n = q - 1
    ADD = np.array([[add(a, b) for b in range(q)] for a in range(q)], dtype=np.int32)
    NEG = np.array([neg(a) for a in range(q)], dtype=np.int32)
    EXP = np.array(exp_ * 2, dtype=np.int32); LOG = np.zeros(q, dtype=np.int64)
    for x, k in log_.items(): LOG[x] = k
    return q, n, ADD, NEG, EXP, LOG

def loads(field, t, curves, e):
    q, n, ADD, NEG, EXP, LOG = field
    alphas = EXP[:n]                    # all nonzero alpha
    L = np.zeros((n, q), dtype=np.int32)   # [log alpha, beta]
    for klog, B in curves:
        for ka in range(n):
            if ka % e not in B: continue
            a = EXP[ka]; y = EXP[(klog + t * ka) % n]
            aa = EXP[(np.arange(n) + ka) % n]          # alpha * a for alpha = g^i
            beta = ADD[y, NEG[aa]]
            L[np.arange(n), beta] += 1
    gen = L[:, 1:].ravel() if False else np.delete(L, 0, axis=1).ravel()
    return np.bincount(gen)

def fm(P, j): return sum(P[k] * perm(k, j) for k in range(len(P)))
def model(t, e, curves):
    top = t * len(curves) + 1; nu = np.zeros(top)
    for r in range(e):
        tot = np.array([1.0])
        for klog, B in curves: tot = np.convolve(tot, curve_law_float(t, e, B, (r - klog) % e))
        nu[:len(tot)] += tot / e
    return nu
def bon(P, J): return sum((-1)**i * fm(P, i) / factorial(i) for i in range(J + 1))

def report(name, field, char, s, t, e, curves):
    q = field[0]
    h = loads(field, t, curves, e); P = h / h.sum()
    nu = model(t, e, curves)
    mu = sum(len(B) / e for _, B in curves)
    err = {J: sum(5 * (i + 4) * t**i * e**(i - 1) * mu**i / (factorial(i) * sqrt(q)) for i in range(1, J + 1)) for J in (4, 6)}
    hyp = (s * t * (t - s)) % char != 0
    support = sorted(k for k in range(len(h)) if h[k])
    print(f"{name:28s} q={q:5d} (s,t)=({s},{t}) e={e} mu={mu:.2f} hyp={'yes' if hyp else 'NO '} "
          f"loads={support[:8]}{'...' if len(support)>8 else ''} P0={P[0]:.4f} nu0={nu[0]:.4f} "
          f"S4={bon(P,4):+.4f} S4(nu)={bon(nu,4):+.4f} S6={bon(P,6):+.4f} S6(nu)={bon(nu,6):+.4f} "
          f"Err4={err[4]:.3g} Err6={err[6]:.3g}")
    print(" " * 30 + "M1..M6 exact " + str([round(float(fm(P, j)), 3) for j in range(1, 7)]) + "  model " + str([round(float(fm(nu, j)), 3) for j in range(1, 7)]))

if __name__ == "__main__":
    # q = 9, 27 (characteristic 3)
    for r in (2, 3):
        F = gf(3, r); q, n = F[0], F[1]
        mone = n // 2            # log of -1
        report(f"GF(3^{r}) y=+-x^2", F, 3, 1, 2, 1, [(0, {0}), (mone, {0})])
        report(f"GF(3^{r}) y=x^3, g x^3", F, 3, 1, 3, 1, [(0, {0}), (1, {0})])
        report(f"GF(3^{r}) y=+-x^3", F, 3, 1, 3, 1, [(0, {0}), (mone, {0})])
        if r == 3:
            report("GF(27) y=+-x^5", F, 3, 1, 5, 1, [(0, {0}), (mone, {0})])
            report("GF(27) e=2, 6 conics B={0}", F, 3, 1, 2, 2, [(2 * i, {0}) for i in range(6)])
    for p in (31, 61, 211, 1009):
        F = gf(p, 1); n = p - 1; mone = n // 2
        report(f"p={p} y=+-x^2", F, p, 1, 2, 1, [(0, {0}), (mone, {0})])
        report(f"p={p} y=+-x^3", F, p, 1, 3, 1, [(0, {0}), (mone, {0})])
        report(f"p={p} y=+-x^5", F, p, 1, 5, 1, [(0, {0}), (mone, {0})])
        if n % 3 == 0:
            report(f"p={p} e=3, 9 conics B={{0}}", F, p, 1, 2, 3, [(3 * i, {0}) for i in range(9)])
            report(f"p={p} e=3, 9 cubics B={{0}}", F, p, 1, 3, 3, [(3 * i, {0}) for i in range(9)])
