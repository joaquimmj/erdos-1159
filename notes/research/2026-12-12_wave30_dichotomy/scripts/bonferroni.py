#!/usr/bin/env python3
"""Branch (a) bookkeeping: for loads with factorial moments t_j = mu^j/j! (1+d_j), |d_j| <= eps, j <= k (k odd),
Bonferroni gives h_0 >= e^{-mu} - mu^{k+1}/(k+1)! - eps*e^{mu}.  Smallest odd k making the truncation error
< e^{-mu}/2, and the closeness eps needed then (eps < e^{-2mu}/2)."""
from math import exp, factorial
for mu in [1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 7]:
    k = 1
    while mu ** (k + 1) / factorial(k + 1) >= exp(-mu) / 2:
        k += 2
    print(f"mu={mu}: need odd k >= {k} (window centre has C ~ 2mu = {2*mu:.0f}), eps < {exp(-2*mu)/2:.2e}")
