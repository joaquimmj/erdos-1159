#!/usr/bin/env python3
"""Check the cumulant coefficients lambda_k = [x^k] log e_t(x) and the profile formulas of deepen.md 6.1.

mod_j = j! [z^j] prod_c e_t(beta_c z),  e_t(x) = sum_{i<=t} x^i/i!.
With P_k = sum_c beta_c^k = mu * m_{k-1}:  log prod_c e_t(beta_c z) = mu z + sum_{k>t} lambda_k P_k z^k.
Prints lambda_k and the expansions of mod_j for t = 2, 3 (symbolic in mu, P_k), and checks
three whole conics (beta = 1,1,1, t = 2): E[(X)_4] = 54 for X = sum of 3 iid Fix(S_2).
"""
import sympy as sp
from itertools import product
from math import factorial

x, z, mu = sp.symbols('x z mu')
for t in (2, 3):
    et = sum(x**i / sp.factorial(i) for i in range(t + 1))
    ser = sp.series(sp.log(et), x, 0, 2 * t + 2).removeO()
    lam = {k: sp.nsimplify(ser.coeff(x, k)) for k in range(1, 2 * t + 2)}
    print(f"t={t}: lambda_k =", {k: v for k, v in lam.items()})
    P = {k: sp.Symbol(f'P{k}') for k in range(t + 1, 2 * t + 2)}
    logF = mu * z + sum(lam[k] * P[k] * z**k for k in range(t + 1, 2 * t + 2))
    F = sp.series(sp.exp(logF), z, 0, 2 * t + 1).removeO()
    for j in range(t + 1, 2 * t + 1):
        modj = sp.expand(sp.factorial(j) * F.coeff(z, j))
        # drop products of two P's (degree >= 2t+2 > j)
        print(f"  mod_{j} =", modj)

# three whole conics: Fix of uniform S_2 is 2 w.p. 1/2, 0 w.p. 1/2
vals = [(0, 0.5), (2, 0.5)]
E4 = 0.0
for combo in product(vals, repeat=3):
    X = sum(v for v, _ in combo)
    pr = 1.0
    for _, w in combo:
        pr *= w
    ff = 1
    for i in range(4):
        ff *= (X - i)
    E4 += pr * ff
print("three whole conics, E[(X)_4] =", E4, " formula mu^4-4mu*P3+3P4 at mu=3,P3=P4=3:", 81 - 36 + 9,
      " with 6 instead of 3:", 81 - 36 + 18)
