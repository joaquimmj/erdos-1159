"""Adversarial (greedy local search) minimisation of M_4 over H-invariant sets.

H = H_{s,t}^{(e)} in PG(2,p), m = |H| = (p-1)/e.  S_0 = union of N = round(mu e) distinct H-orbits of
torus points (so |S_0| = N m, mu_0 = N/e).  Moves: replace one chosen orbit by a random unchosen one;
accept if sum over generic lines of (L)_4 does not increase (ties accepted).  Reports M_3/mu^3, M_4/mu^4
for the random start and the local optimum.  m = 1 means no invariance (all sets).
This is a heuristic search: failure to find low M_4 is not a proof that none exists.
"""
import sys, time, numpy as np
from field import GF, orbit, orbit_id

def f4(L): return L * (L - 1) * (L - 2) * (L - 3)

def run(p, s, t, e, mu=2.0, iters=20000, seed=0):
    F = GF(p); n = p - 1; m = n // e; rng = np.random.default_rng(seed)
    N = int(round(mu * e))
    alphas = np.arange(1, p)
    def lines_of(pts):
        X, Y = pts[:, 0][:, None], pts[:, 1][:, None]
        beta = (Y - alphas[None, :] * X) % p
        ids = (alphas[None, :] * p + beta).ravel()
        return ids[beta.ravel() != 0]            # generic lines only
    kappa = {}
    def rand_orbit(chosen):
        while True:
            P = (int(rng.integers(1, p)), int(rng.integers(1, p)))
            oid = orbit_id(F, P, s, t, e)
            if oid not in chosen:
                kappa[oid] = (pow(P[1], s, p) * pow(pow(P[0], t, p), p - 2, p)) % p
                return oid, lines_of(orbit(F, P, s, t, e))
    chosen = {}
    while len(chosen) < N:
        oid, ids = rand_orbit(chosen); chosen[oid] = ids
    L = np.zeros(p * p, np.int64)
    for ids in chosen.values(): np.add.at(L, ids, 1)
    gmask = np.zeros(p * p, bool)
    for a in range(1, p): gmask[a * p + 1: a * p + p] = True
    def mom():
        Lg = L[gmask].astype(float)
        mu0 = N * m / n
        return (Lg * (Lg - 1) * (Lg - 2)).mean() / mu0 ** 3, f4(Lg).mean() / mu0 ** 4
    start = mom()
    keys = list(chosen.keys())
    acc = 0; t0 = time.time()
    for it in range(iters):
        i = int(rng.integers(len(keys))); old = keys[i]
        new, nids = rand_orbit(chosen)
        oids = chosen[old]
        allids = np.concatenate([oids, nids])
        delta = np.concatenate([-np.ones(len(oids), np.int64), np.ones(len(nids), np.int64)])
        u, inv = np.unique(allids, return_inverse=True)
        d = np.bincount(inv, weights=delta).astype(np.int64)
        before = f4(L[u]).sum(); after = f4(L[u] + d).sum()
        if after <= before:
            L[u] += d; del chosen[old]; chosen[new] = nids; keys[i] = new; acc += 1
    end = mom()
    kappa = {o: kappa[o] for o in chosen}
    Lg = L[gmask]
    # curves used: kappa = y^s / x^t
    return dict(curves=len(set(kappa.values())), maxper=max(__import__('collections').Counter(kappa.values()).values()), p=p, s=s, t=t, e=e, m=m, N=N, mu=N * m / n, start=start, end=end, acc=acc,
                zero=float((Lg == 0).mean()), maxload=int(Lg.max()), secs=time.time() - t0)

if __name__ == '__main__':
    p = int(sys.argv[1]); iters = int(sys.argv[2]); es = [int(x) for x in sys.argv[3].split(',')]
    s, t = 1, 4
    print(f"# p={p} (s,t)=({s},{t}) mu=2 greedy minimisation of M_4, iters={iters}")
    print("e    m=|H|  N_orbits  start(M3/mu3, M4/mu4)   local-min(M3/mu3, M4/mu4)  P(L=0)  maxload  accepted  secs  curves  max_orbits_per_curve")
    for e in es:
        r = run(p, s, t, e, iters=iters)
        print(f"{e:<5d}{r['m']:<7d}{r['N']:<10d}({r['start'][0]:.3f}, {r['start'][1]:.3f})          "
              f"({r['end'][0]:.3f}, {r['end'][1]:.3f})            {r['zero']:.3f}   {r['maxload']:<8d}{r['acc']:<10d}{r['secs']:<6.0f}{r['curves']:<8d}{r['maxper']}", flush=True)
