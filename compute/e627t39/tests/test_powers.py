#!/usr/bin/env python3
"""Test of gentomo.add_powers (NOTE.md 4). Positive: random sets with n points in every column (no other condition)
are models. Negative control (column constraints left out): random sets with unequal columns must be rejected.
usage: test_powers.py"""
import random
from gentomo import build, model_of
from test_gentomo import solve
random.seed(2)
ok = bad = 0
for p, n, K in [(5, 2, 3), (7, 2, 5), (7, 3, 5), (11, 2, 9), (13, 2, 11)]:
    for t in range(3):
        A = {(a, b) for a in range(p) for b in random.sample(range(p), n)}
        r = solve(build(p, [n] * p, set(range(p + 1)), None, None, None, powers=K), model_of(A, p))
        B = {(a, b) for a in range(p) for b in random.sample(range(p), random.randint(0, p))}
        rn = solve(build(p, None, set(range(p + 1)), None, None, None, powers=K), model_of(B, p))
        print(p, n, K, "model ok" if r else "FAIL", "neg rejected" if not rn else "neg accepted", flush=True)
        ok += r; bad += not r
print("passed", ok, "failed", bad)
