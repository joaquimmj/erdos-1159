"""Compare, for a set A of m points in AG(2,p) (A = S minus a line, |S| = s ~ K p), two upper bounds on
n_k = #{lines with >= k points of A}:
  Lewko (arXiv 2609.27023, prime field):  k n <= 3 (m n)^{2/3} + m + n + m n / p
  exact second moment (Chebyshev):        n_k <= V / (k - mu)^2,  V = sum_L (x_L - mu)^2 over all p^2+p lines
                                          (affine lines; mu = m/p,  V = m(p-1)... computed exactly below)
For each K and p, print the smallest k at which Lewko's bound is below Chebyshev's."""
import math
def lewko_nk(m, p, k):
    # largest n with k n <= 3 (m n)^{2/3} + m + n + m n / p  (n real >= 1); None if no finite bound
    a = k - 1 - m / p
    if a <= 0: return None
    lo, hi = 1.0, 1e30
    f = lambda n: 3 * (m * n) ** (2 / 3) + m + n * (1 + m / p) - k * n
    if f(lo) < 0: return 0.0
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if f(mid) >= 0: lo = mid
        else: hi = mid
    return lo
def cheb_nk(m, p, k):
    N = p * p + p                      # affine lines
    S1 = m * (p + 1)                   # sum of loads
    S2 = m * (p + 1) + m * (m - 1)     # sum of x^2 = sum x + sum x(x-1), each pair on one line
    mu = S1 / N
    V = S2 - S1 * S1 / N
    return V / (k - mu) ** 2 if k > mu else None
for p in [101, 1009, 10007, 100003]:
    for K in [2, 4, 8]:
        m = K * p
        cross = None
        for k in range(2, 100000):
            L, Cb = lewko_nk(m, p, k), cheb_nk(m, p, k)
            if L is not None and Cb is not None and L < Cb:
                cross = (k, L, Cb); break
        k8 = 9
        print(f'p={p:6d} |A|={K}p  first k with Lewko<Chebyshev: {cross[0]} (n_k bounds {cross[1]:.3g} vs {cross[2]:.3g});'
              f'  at k={k8}: Lewko={lewko_nk(m,p,k8)}  Cheb={cheb_nk(m,p,k8):.3g}  (lines total {p*p+p})')
