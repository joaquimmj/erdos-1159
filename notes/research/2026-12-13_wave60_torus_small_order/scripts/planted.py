"""Planted-line barrier: H-saturation of k points on one generic line, versus random invariant sets.

Prediction (Theorem P): M_j(planted) >= m (k)_j / n^2 and, heuristically, M_j ~ mu^j + m (k)_j / n^2.
"""
import sys, numpy as np
from field import GF, generic_loads, moments, orbit, orbit_id

def random_invariant(F, s, t, e, N, rng):
    n = F.q - 1; seen = set(); pts = []
    while len(seen) < N:
        P = (int(rng.integers(1, F.q)), int(rng.integers(1, F.q)))
        oid = orbit_id(F, P, s, t, e)
        if oid in seen: continue
        seen.add(oid); pts.append(orbit(F, P, s, t, e))
    return np.concatenate(pts), seen

def planted(F, s, t, e, k, rng, base=None):
    """k torus points on a random generic line in distinct H-orbits (and not in 'base' orbits)."""
    q = F.q
    while True:
        alpha, beta = int(rng.integers(1, q)), int(rng.integers(1, q))
        xs = [x for x in range(1, q) if F.add[F.mul[alpha, x], beta] != 0]
        rng.shuffle(xs)
        if len(xs) < k: k = len(xs)
        seen = set(base) if base else set(); pts = []
        for x in xs:
            P = (x, int(F.add[F.mul[alpha, x], beta]))
            oid = orbit_id(F, P, s, t, e)
            if oid in seen: continue
            seen.add(oid); pts.append(orbit(F, P, s, t, e))
            if len(pts) == k: return np.concatenate(pts), (alpha, beta)
        if pts and len(pts) >= k // 2: return np.concatenate(pts), (alpha, beta)

def falling(x, j):
    r = 1.0
    for i in range(j): r *= (x - i)
    return r

def run(q, s, t, es, mu=2.0, seed=1, jmax=5):
    F = GF(q); n = q - 1; rng = np.random.default_rng(seed)
    print(f"# q={q} (s,t)=({s},{t}) n={n}  mu_target={mu}")
    print("e   m=|H|  kind      mu      " + "  ".join(f"M{j}/mu^{j}" for j in range(1, jmax + 1)) + "   pred_M4/mu^4  maxload")
    for e in es:
        if n % e: continue
        m = n // e
        k = max(1, int(round(mu * e)))
        for kind in ("random", "planted"):
            if kind == "random":
                S, _ = random_invariant(F, s, t, e, k, rng)
            else:
                S, _ = planted(F, s, t, e, k, rng)
            L = generic_loads(F, S)
            M = moments(L, jmax)
            mu0 = len(S) / n
            ratios = [M[j] / mu0 ** (j + 1) for j in range(jmax)]
            kk = len(S) // m
            pred = (mu0 ** 4 + m * falling(kk, 4) / n ** 2) / mu0 ** 4 if kind == "planted" else 1.0
            print(f"{e:<4d}{m:<7d}{kind:9s}{mu0:7.3f}  " + "  ".join(f"{r:8.4f}" for r in ratios) + f"   {pred:10.4f}   {L.max()}")
    print()

if __name__ == "__main__" and len(sys.argv) > 1:
    run(27, 1, 4, [1, 2, 13]); run(27, 2, 5, [1, 2, 13]); run(9, 1, 4, [1, 2, 4]); sys.exit()
if __name__ == "__main__":
    run(1009, 1, 4, [4, 8, 12, 16, 24, 36, 48, 63, 72, 112])
    run(1009, 2, 5, [8, 24, 48, 112])
    run(2017, 1, 4, [6, 12, 18, 32, 48, 63, 96, 126])
    run(4001, 1, 4, [8, 16, 25, 40, 50, 80, 100, 160])
    run(27, 1, 4, [1, 2, 13])
    run(27, 2, 5, [1, 2, 13])
    run(9, 1, 4, [1, 2, 4])
