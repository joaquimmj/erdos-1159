"""For every prime in [a,b] and every in-window one-orbit Singer set (f=0 coset or f=1 Frobenius orbit, size in
[2.5p,6p]), record (max load K, number z of missed line classes, line-orbit size d). Prints, for each K <= 9,
the minimum z, overall and restricted to d in [p, 1.5p] (line orbits of size ~1.2p)."""
import sys, json, numpy as np
import census, groups
a, b = int(sys.argv[1]), int(sys.argv[2])
best = {}; bestband = {}; norb = 0; nband = 0
for p in range(a, b + 1):
    if not groups.isprime(p): continue
    N = p * p + p + 1; D, abc = census.getD(p)
    for d in census.divisors(N):
        m = N // d
        if m == 1 or d == 1: continue
        L = np.bincount(D % m, minlength=m).astype(np.int32); j = np.arange(m)
        cand = []
        if 2.5 * p <= d <= 6 * p: cand.append([0])
        seen = np.zeros(m, bool)
        for t in range(m):
            if seen[t]: continue
            o = sorted({t, t * p % m, t * p * p % m})
            for u in o: seen[u] = True
            if len(o) == 3 and 2.5 * p <= 3 * d <= 6 * p: cand.append(o)
        for T in cand:
            load = np.zeros(m, np.int32)
            for u in T: load += L[(u - j) % m]
            K = int(load.max()); z = int((load == 0).sum()); norb += 1
            band = p <= d <= 1.5 * p; nband += band
            for kk in range(K, 10):
                if z < best.get(kk, (10**9,))[0]: best[kk] = (z, p, d, T[0])
                if band and z < bestband.get(kk, (10**9,))[0]: bestband[kk] = (z, p, d, T[0])
print('orbits', norb, 'in band d in [p,1.5p]:', nband)
for kk in sorted(best): print('K<=%d  min z overall %s   min z in band %s' % (kk, best[kk], bestband.get(kk)))
