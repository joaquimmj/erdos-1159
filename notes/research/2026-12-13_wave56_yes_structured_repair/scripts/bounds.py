#!/usr/bin/env python3
"""Explicit repair bounds for a cap-K skeleton with m empty lines in PG(2,q), N = q^2+q+1.
 c_UB : union bound   N * C(m, c+1) / (q+1)^(c+1) < 1
 c_LLL: variable LLL  e * (c+1) * N * C(m-1, c) / (q+1)^(c+1) <= 1   (Lemma R)
 amp2 : Prop A, two copies S u gS then one point per surviving empty line: cap <= 2K + r, r = ceil(m^2/N) - 1 (or 2K+1 if r <= 2K+2 by W1-A13 Thm 1)
usage: bounds.py q m K"""
import sys, math
def lc(n, k):
    if k > n: return -1e18
    return math.lgamma(n+1) - math.lgamma(k+1) - math.lgamma(n-k+1)
def cub(q, m):
    N = q*q+q+1
    for c in range(0, 200):
        if math.log(N) + lc(m, c+1) - (c+1)*math.log(q+1) < 0: return c
def clll(q, m):
    N = q*q+q+1
    for c in range(0, 200):
        if 1 + math.log(c+1) + math.log(N) + lc(max(m-1,0), c) - (c+1)*math.log(q+1) <= 0: return c
def amp2(q, m, K):
    N = q*q+q+1
    r = math.ceil(m*m/N) - 1 if m*m % N else m*m//N  # some g achieves <= floor(E) ; strict if E not integer
    r = max(r, 0)
    if r == 0: return 2*K
    if r <= 2*K+2: return 2*K+1
    return 2*K + r
if __name__ == "__main__":
    if len(sys.argv) == 4:
        q, m, K = map(int, sys.argv[1:])
        print(f"q={q} m={m} K={K}  c_UB=K+{cub(q,m)}  c_LLL=K+{clll(q,m)}  amp2={amp2(q,m,K)}")
    else:
        print("q   alpha  c_UB c_LLL (extra cap for m = alpha*q empty lines)")
        for q in [101, 401, 1229, 10**4, 10**6, 10**9]:
            for a in [0.1, 1, 7]:
                m = max(1, int(a*q)); print(q, a, cub(q, m), clll(q, m))
