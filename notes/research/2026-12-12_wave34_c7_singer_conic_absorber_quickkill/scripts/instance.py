"""print the load histogram and missed line classes of the f=1 orbit {t, pt, p^2 t} (or f=0 coset if f=0)."""
import sys, json, numpy as np, census
p, d, t, f = map(int, sys.argv[1:5])
N = p * p + p + 1; m = N // d; D, abc = census.getD(p)
L = np.bincount(D % m, minlength=m); j = np.arange(m)
T = sorted({t, t * p % m, t * p * p % m}) if f else [t]
load = sum(L[(u - j) % m] for u in T)
print(json.dumps(dict(p=p, d=d, m=m, f=f, T=T, size=len(T) * d, K=int(load.max()), missed=np.nonzero(load == 0)[0].tolist(),
                      hist={int(a): int(b) for a, b in zip(*np.unique(load, return_counts=True))})))
