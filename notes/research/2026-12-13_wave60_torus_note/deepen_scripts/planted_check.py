"""Theorem P (planted line, W60-torus-small) re-checked with own code: S_0 = H.X, X = k torus points of one generic
line in distinct H-orbits, H = H^{(e)}_{s,t}.  Exact generic-line factorial moments vs the bound m (k)_j / n^2."""
import math, collections, sys
import numpy as np
from ff import GF

def falling(x, j):
    r = np.ones_like(x, dtype=float)
    for i in range(j):
        r *= (x - i)
    return r

def run(F, s, t, e, mu):
    n = F.n; m = n // e
    v = pow(s, -1, t); u = (s * v - 1) // t
    # X on the line y = x + 1
    X, ids = [], set()
    k_target = int(mu * e)
    for x in range(1, F.q):
        y = F.add(x, 1)
        if y == 0:
            continue
        kap = F.mul(F.pw(y, s), F.inv(F.pw(x, t)))
        a = F.mul(F.pw(x, v), F.inv(F.pw(y, u))) if u >= 0 else None
        oid = (kap, F.log[a] % e)
        if oid not in ids:
            ids.add(oid); X.append((x, y))
        if len(X) == k_target:
            break
    k = len(X)
    S0 = set()
    for (x, y) in X:
        for i in range(m):
            lam = F.g(e * i)
            S0.add((F.mul(F.pw(lam, s), x), F.mul(F.pw(lam, t), y)))
    assert len(S0) == k * m
    # loads on generic lines y = al x + be, al, be != 0
    load = np.zeros((F.q, F.q), dtype=np.int32)
    for (x, y) in S0:
        for al in range(1, F.q):
            be = F.sub(y, F.mul(al, x))
            if be:
                load[al, be] += 1
    L = load[1:, 1:].astype(float).ravel()
    mu0 = k / e
    out = []
    for j in (2, 3, 4):
        Mj = falling(L, j).sum() / n**2
        bound = m * math.perm(k, j) / n**2
        out.append((j, Mj, bound, Mj / mu0**j, e**(j - 1) / n))
    return k, mu0, out

if __name__ == "__main__":
    cases = [((3, 2), 1, 3, 4, 2.0), ((3, 3), 1, 4, 1, 2.0), ((3, 3), 2, 5, 2, 2.0), ((3, 3), 1, 4, 13, 2.0),
             ((211, 1), 1, 4, 14, 2.0), ((211, 1), 1, 4, 30, 2.0), ((211, 1), 2, 5, 42, 2.0),
             ((1009, 1), 1, 4, 16, 2.0), ((1009, 1), 1, 4, 36, 2.0), ((1009, 1), 2, 5, 56, 2.0)]
    for ((p, r), s, t, e, mu) in cases:
        F = GF(p, r)
        if F.n % e:
            continue
        k, mu0, out = run(F, s, t, e, mu)
        print(f"q={F.q} (s,t)=({s},{t}) e={e} |H|={F.n//e} k={k} mu0={mu0:.3f}")
        for (j, Mj, b, rat, thr) in out:
            print(f"   j={j}: M_j={Mj:.4f} >= bound m(k)_j/n^2={b:.4f}: {Mj >= b - 1e-9};  M_j/mu0^j={rat:.3f};"
                  f"  e^(j-1)/n={thr:.3f}")
        sys.stdout.flush()
