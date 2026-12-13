"""Thinning test: is there a (1..C)-subset of a support made of K curve graphs y = a_i x^k (+ l_inf)?
Compared across q = 23, 25, 29 (C = 5) with random supports of equal size as control.
Usage: python3 run_support.py C K trials timeout q1,q2,..."""
import sys, random
from plane import Plane
import sat_support as ss

C, K, trials, timeout = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
qs = [int(x) for x in sys.argv[5].split(",")]
rng = random.Random(46)
for q in qs:
    P = Plane(q)
    for k in [2, 3]:
        for t in range(trials):
            coeffs = rng.sample(range(1, q), K)
            specs = [f"g:{k}:{a}:0:0" for a in coeffs] + ["linf"]
            v, S, nT = ss.run(q, C, timeout, specs, [], P)
            print(f"q={q} C={C} k={k} coeffs={coeffs} support={nT} -> {v}" + (f" |S|={len(S)}" if S else ""), flush=True)
    # random-support control of the same size: K*q random affine points + l_inf
    for t in range(trials):
        aff = rng.sample(range(q * q), K * q)
        T = set(aff) | set(range(q * q, P.N))
        # encode as explicit support through a tiny shim
        specs = []
        old = ss.curve_points
        ss.curve_points = lambda P_, s: T
        v, S, nT = ss.run(q, C, timeout, ["x"], [], P)
        ss.curve_points = old
        print(f"q={q} C={C} control random support={nT} -> {v}" + (f" |S|={len(S)}" if S else ""), flush=True)
