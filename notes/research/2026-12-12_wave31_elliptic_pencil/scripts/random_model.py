"""Random coset selections: load dispersion and zero-load fraction versus Poisson.
Each variable of the coset family (sat_coset.build) is kept independently with probability pi,
chosen so the mean load is lam. Reports mean, variance/mean, P(load=0) and exp(-lam).
Usage: python3 random_model.py q m lam [reps]"""
import sys
import math
import random
import json
from sat_coset import build

q, m, lam = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
reps = int(sys.argv[4]) if len(sys.argv) > 4 else 5
F, pl, pen, kind, var_of, groups, vinfo, dsz = build(q, m, "off" if m > 1 else "free", 1)
npts = sum(len(g) for g in groups)
pi = lam * len(pl.line_pts) / (npts * (q + 1))
rng = random.Random(3)
tot0 = 0.0
mu = var = mx = 0.0
for r in range(reps):
    keep = [rng.random() < pi for _ in groups]
    S = set()
    for v, g in enumerate(groups):
        if keep[v]:
            S.update(g)
    loads = [sum(1 for i in L if int(i) in S) for L in pl.line_pts]
    n = len(loads)
    a = sum(loads) / n
    b = sum((x - a) ** 2 for x in loads) / n
    mu += a / reps
    var += b / reps
    tot0 += loads.count(0) / n / reps
    mx += max(loads) / reps
print(json.dumps({"q": q, "m": m, "lam_target": lam, "mean": round(mu, 3), "var/mean": round(var / mu, 3),
                  "P0": round(tot0, 4), "exp(-mean)": round(math.exp(-mu), 4), "avg max load": mx}))
