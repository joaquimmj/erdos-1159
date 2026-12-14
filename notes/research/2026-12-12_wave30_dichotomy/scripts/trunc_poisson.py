#!/usr/bin/env python3
"""Compare the load histogram of a (1..C)-set with (i) the Poisson(mu) law and (ii) the exponential-family
(maximum-entropy relative to Poisson) law on {1..C} matching the first TWO moments (the ones fixed by the
two moment identities):  h_k ~ mu0^k/k! * exp(b k^2)  restricted to 1..C.  Prints total-variation distances.
usage: python3 trunc_poisson.py p C file"""
import sys
import numpy as np
from math import factorial
from scipy.optimize import fsolve
from geom import read_set, loads_prime

p, C, f = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
S = read_set(f, p)
_, loads = loads_prime(p, S)
N = len(loads); h = np.bincount(loads, minlength=C + 1)[:C + 1] / N
s = len(S); mu = s * (p + 1) / N; m2 = (s * (p + 1) + s * (s - 1)) / N     # E x^2 exactly
k = np.arange(1, C + 1)
def law(par):
    a, b = par
    w = np.exp(a * k + b * k * k) / np.array([factorial(int(t)) for t in k]); return w / w.sum()
def eqs(par):
    w = law(par); return [w @ k - mu, w @ (k * k) - m2]
a, b = fsolve(eqs, [np.log(mu), 0.0])
me = law((a, b))
poi = np.array([np.exp(-mu) * mu ** t / factorial(t) for t in range(C + 1)])
tv_poi = 0.5 * (np.abs(h - poi).sum() + (1 - poi.sum()))
tv_me = 0.5 * np.abs(h[1:] - me).sum()
print(f"p={p} C={C} s={s} mu={mu:.3f} hist={np.round(h[1:],4).tolist()}")
print(f"   maxent(2 moments)={np.round(me,4).tolist()} (b={b:.3f})  TV(hist,maxent)={tv_me:.4f}  TV(hist,Poisson)={tv_poi:.4f}")
