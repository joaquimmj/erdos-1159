"""Theorem B over F_q (p^r, p not dividing st(t-s), including p < t): exact generic-line factorial moments of
H^{(e)}_{s,t}-invariant sets with random profiles, compared with mu^j.  Own code (ff.py)."""
import math, random, sys
import numpy as np
from ff import GF

def setup(F):
    q, n = F.q, F.n
    exp = np.array(F.exp, dtype=np.int64)
    log = np.array([0 if v is None else v for v in F.log], dtype=np.int64)
    sub = np.zeros((q, q), dtype=np.int32)
    neg = [F.neg(b) for b in range(q)]
    for a in range(q):
        row = F.add_t[a] if F.add_t else [F._add(a, b) for b in range(q)]
        sub[a] = [row[neg[b]] for b in range(q)]
    return exp, log, sub

def run(F, T, s, t, e, profile, seed):
    exp, log, sub = T
    n = F.n; rng = random.Random(seed)
    v = pow(s, -1, t); u = (s * v - 1) // t
    curves = rng.sample(range(n), 4 * e)            # log kappa
    S0 = []
    beta_sum = 0.0
    for lk in curves:
        if profile == "thin":
            cls = [rng.randrange(e)]
        elif profile == "half":
            cls = [c for c in range(e) if rng.random() < 0.5] or [0]
        else:
            cls = list(range(e))
        beta_sum += len(cls) / e
        for c in cls:
            for i in range(n // e):
                la = c + e * i
                S0.append(((u * lk + s * la) % n, (v * lk + t * la) % n))   # logs of (x, y)
    mu = len(S0) / n
    load = np.zeros((F.q, F.q), dtype=np.int32)
    alog = np.arange(n)
    for (lx, ly) in S0:
        ax = exp[(alog + lx) % n]
        be = sub[exp[ly], ax]
        np.add.at(load, (exp[alog], be), 1)
    L = load[1:, 1:].astype(float).ravel()
    L = L[np.nonzero(np.array([1] * 0 + [1]))[0][0]:] if False else L
    gen = load[np.ix_(np.arange(1, F.q), np.arange(1, F.q))].astype(float).ravel()
    res = []
    for j in range(1, t + 1):
        f = np.ones_like(gen)
        for i in range(j):
            f *= gen - i
        Mj = f.sum() / n**2
        res.append((j, Mj, mu**j, abs(Mj / mu**j - 1), math.sqrt(F.q) * abs(Mj / mu**j - 1) / t**j))
    return mu, res

if __name__ == "__main__":
    cases = [((3, 7), [(1, 5), (2, 7), (4, 5)], [1, 2]), ((5, 4), [(3, 7), (1, 3), (2, 3)], [1, 4, 6]),
             ((7, 3), [(3, 8), (1, 9)], [1, 2, 3])]
    for ((p, r), sts, es) in cases:
        F = GF(p, r); T = setup(F)
        for (s, t) in sts:
            assert (s * t * (t - s)) % p
            for e in es:
                if F.n % e: continue
                for prof in ("whole", "half", "thin"):
                    if e == 1 and prof != "whole": continue
                    mu, res = run(F, T, s, t, e, prof, seed=1000 * s + 10 * t + e)
                    worst = max(r_[3] for r_ in res); worstn = max(r_[4] for r_ in res)
                    print(f"q={p}^{r}={F.q} (s,t)=({s},{t}) e={e} {prof:5s} mu={mu:.3f}: "
                          + " ".join(f"M{j}/mu^{j}={Mj/m:.4f}" for (j, Mj, m, _, _) in res)
                          + f" | max rel.err={worst:.4f}, max sqrt(q)*err/t^j={worstn:.4f} (proved bound 5(j+4)e^(j-1) >= 25)")
                    sys.stdout.flush()
