#!/usr/bin/env python3
"""Why the Singer L does worse than shuffles: for Singer L every T has the same load variance
sum_t (Lambda - mu)^2 = k p (1 - k/m) (exact, flat autocorrelation A(h) = d + p[h=0]); a shuffled L has a fluctuating
autocorrelation, and good T concentrate where sum_{x != y in T} A(x - y) is small.
usage: python3 varcheck.py p m C nshuffles   (k = 3, exhaustive over T containing 0)"""
import sys, numpy as np, random
p, m, C, ns = map(int, sys.argv[1:5]); N = p * p + p + 1


def prim(p):
    for a in range(1, p):
        if p % 3 == 1 and pow(a, (p - 1) // 3, p) == 1: continue
        for b in range(p):
            for c in range(p):
                u, i = (1, 0, 0), 0
                while True:
                    t = u[2]; u = (t * a % p, (u[0] + t * b) % p, (u[1] + t * c) % p); i += 1
                    if (u[1] == 0 and u[2] == 0) or i > N: break
                if i == N: return a, b, c
a, b, c = prim(p); L0 = np.zeros(m, int); u = (1, 0, 0)
for i in range(N):
    if u[2] == 0: L0[i % m] += 1
    t = u[2]; u = (t * a % p, (u[0] + t * b) % p, (u[1] + t * c) % p)
idx = np.arange(m)
for sh in range(ns + 1):
    L = L0.copy()
    if sh: random.Random(sh).shuffle(L)
    A = np.array([int(np.dot(L, np.roll(L, -h))) for h in range(m)])   # A(h) = sum_x L(x) L(x+h)
    good, allv, goodv = 0, [], []
    for x in range(1, m):
        for y in range(x + 1, m):
            lam = L[idx % m] + L[(idx + x) % m] + L[(idx + y) % m]
            v = A[x] + A[y] + A[(y - x) % m]
            allv.append(v)
            if lam.min() >= 1 and lam.max() <= C: good += 1; goodv.append(v)
    allv = np.array(allv)
    print(f"{'Singer ' if sh == 0 else 'shuffle'+str(sh)}: A(h!=0) range [{A[1:].min()},{A[1:].max()}] "
          f"good T = {good}; pair-autocorr sum: all mean {allv.mean():.1f} sd {allv.std():.1f}; "
          f"good mean {np.mean(goodv) if goodv else float('nan'):.1f}")
