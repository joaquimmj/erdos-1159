"""Window experiment (deepen2 §5): moments of Singer-invariant sets with bounded mu.

For primes p and divisors m of N = p^2+p+1:
  k = 1 (S = one H-coset): Delta_j = M_j - mu^j, j = 3, 4, with mu = (q+1)/m;
  k = 2 (S = H u (h+H)): worst |M_j - mu^j| over all h != 0 (FFT cross-correlations);
  Theorem SM bound and the ratio |Delta| / bound (must be <= 1).
Usage: python3 deepen2_window.py PMIN PMAX STEP MU_LO MU_HI
"""
import sys, time
import numpy as np
from math import comb
from sympy import primerange, divisors
from deepen2_lib import line_profile_prime, sm_bound


def ff(x, j):
    out = np.ones_like(x, dtype=np.float64)
    for i in range(j):
        out *= (x - i)
    return out


def corr(F, G):
    return np.real(np.fft.ifft(np.conj(np.fft.fft(F)) * np.fft.fft(G)))


def pair_moments(L, j):
    """M_j(h) for T = {0, h}, all h, via (A+B)_j = sum_i C(j,i)(A)_i (B)_{j-i}."""
    m = len(L)
    Lf = L.astype(np.float64)
    tot = np.zeros(m)
    for i in range(j + 1):
        tot += comb(j, i) * corr(ff(Lf, i), ff(Lf, j - i))
    return tot / m


def main():
    pmin, pmax, step = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    lo, hi = float(sys.argv[4]), float(sys.argv[5])
    ps = list(primerange(pmin, pmax))[::step]
    print("p m d mu1 | k=1: D3 D4 D3*sqrt(q) D4*sqrt(q) | k=2 mu2: maxD3 maxD4 maxD3*sqrt(q) | ratio_to_SM(k=1,j=4) | sec")
    for p in ps:
        N = p * p + p + 1
        ms = [m for m in divisors(N) if 1 < m < N and lo <= (p + 1) / m <= hi]
        for m in ms:
            t0 = time.time()
            q, _, L = line_profile_prime(p, m)
            Lf = L.astype(np.float64)
            mu1 = (q + 1) / m
            D3 = ff(Lf, 3).mean() - mu1 ** 3
            D4 = ff(Lf, 4).mean() - mu1 ** 4
            mu2 = 2 * mu1
            P3 = pair_moments(L, 3)[1:]
            P4 = pair_moments(L, 4)[1:]
            mD3 = np.abs(P3 - mu2 ** 3).max()
            mD4 = np.abs(P4 - mu2 ** 4).max()
            rat = abs(D4) / sm_bound(4, mu1, m, q)
            sq = q ** 0.5
            print(f"{p} {m} {N//m} {mu1:.3f} | {D3:+.4f} {D4:+.4f} {D3*sq:+.2f} {D4*sq:+.2f} | {mu2:.3f} {mD3:.4f} {mD4:.4f} {mD3*sq:.2f} | {rat:.2e} | {time.time()-t0:.1f}", flush=True)


main()
