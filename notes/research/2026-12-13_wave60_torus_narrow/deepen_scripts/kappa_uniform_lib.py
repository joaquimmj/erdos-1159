"""Float version of the per-curve law of the model nu (Definition 2), shared by field_check.py."""
from math import comb, factorial
from itertools import product
import numpy as np
def _der(m): return sum((-1)**k * factorial(m) // factorial(k) for k in range(m + 1))
def curve_law_float(t, e, B, R):
    b = len(B) / e; law = np.zeros(t + 1)
    for f in range(0, t - 1):
        w = comb(t, f) * _der(t - f) / factorial(t)
        for y in range(f + 1): law[y] += w * comb(f, y) * b**y * (1 - b)**(f - y)
    cnt = np.zeros(t + 1)
    for xs in product(range(e), repeat=t - 1):
        xt = (R - sum(xs)) % e
        cnt[sum(1 for v in xs + (xt,) if v in B)] += 1
    law += cnt / cnt.sum() / factorial(t)
    return law
