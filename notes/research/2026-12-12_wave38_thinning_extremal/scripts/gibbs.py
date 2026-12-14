import warnings; warnings.filterwarnings("ignore")
# Max-entropy / first-moment references for the minimum missed-line fraction u at max load <= K.
# (c1) static m_K (as in wave 33): min over mu of h_0 of the KL-minimiser (exponential family
#      h_k ∝ Pois_mu(k) e^{a k + b k(k-1)}) on {0..K} with E x = mu, E x(x-1) = mu^2.
# (c2) finite-p first-moment version m_K(p): lines treated as independent (Sanov), a histogram h of an s-set
#      has probability ~ exp(-N D(h || Bin(q+1, s/N))); s-sets with histogram h are expected to exist iff
#      N D(h||B) <= log binom(N, s).  m_K(p) = min over s of min{h_0 : supp h in {0..K}, exact moments
#      (sum x = s(q+1), sum x(x-1) = s(s-1)), N D <= log binom(N,s)}.  KKT: h_k ∝ B_k e^{a k + b k(k-1) - c[k=0]}.
# Also: sigma(K) = best full union of generic graphs with sum of degrees <= K (Chebotarev: P(no root) = der(d)/d!).
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gammaln, logsumexp
from scipy.stats import binom

def solve_ab(logB, ks, m1, m2, c, x0):
    f2 = ks * (ks - 1); ind0 = (ks == 0).astype(float)
    def dual(v):
        a, b = v; z = logB + a * ks + b * f2 - c * ind0; L = logsumexp(z); h = np.exp(z - L)
        return L - a * m1 - b * m2, np.array([h @ ks - m1, h @ f2 - m2])
    r = minimize(dual, x0, jac=True, method='BFGS', options={'gtol': 1e-13, 'maxiter': 5000})
    a, b = r.x; z = logB + a * ks + b * f2 - c * ind0; h = np.exp(z - logsumexp(z))
    err = max(abs(h @ ks - m1), abs(h @ f2 - m2)) / max(m1, 1e-9)
    return h, r.x, err

def KL(h, logB):
    m = h > 0
    return float(np.sum(h[m] * (np.log(h[m]) - logB[m])))

def mK_static(K):
    ks = np.arange(K + 1).astype(float); best = (9, None)
    for mu in np.arange(0.3, K - 0.3, 0.02):
        logB = -mu + ks * np.log(mu) - gammaln(ks + 1)
        h, _, err = solve_ab(logB, ks, mu, mu * mu, 0.0, np.zeros(2))
        if err < 1e-7 and h[0] < best[0]: best = (h[0], mu)
    return best

def mK_finite(K, q, step=0.04):
    N = q * q + q + 1; ks = np.arange(K + 1).astype(float); best = (1.0, None, None)
    for mu in np.arange(0.1, K - 0.2, step):
        s = int(round(mu * N / (q + 1)))
        if s < 2: continue
        m1 = s * (q + 1) / N; m2 = s * (s - 1) / N
        logB = binom.logpmf(np.arange(K + 1), q + 1, s / N)
        E = (gammaln(N + 1) - gammaln(s + 1) - gammaln(N - s + 1)) / N
        h, x, err = solve_ab(logB, ks, m1, m2, 0.0, np.zeros(2))
        if err > 1e-6: continue
        D0 = KL(h, logB)
        if D0 > E: continue                      # no histogram on {0..K} affordable at this size
        lo, hi = 0.0, 60.0; x0 = x
        h_hi, _, e2 = solve_ab(logB, ks, m1, m2, hi, x0)
        if e2 < 1e-6 and KL(h_hi, logB) <= E: hval = h_hi[0]
        else:
            for _ in range(50):
                mid = (lo + hi) / 2; hm, xm, em = solve_ab(logB, ks, m1, m2, mid, x0)
                if em < 1e-6 and KL(hm, logB) <= E: lo = mid; x0 = xm
                else: hi = mid
            hval = solve_ab(logB, ks, m1, m2, lo, x0)[0][0]
        if hval < best[0]: best = (hval, mu, D0 / E)
    return best

def sigma(K):
    from math import factorial
    der = {2: 1, 3: 2, 4: 9, 5: 44, 6: 265}
    P0 = {d: der[d] / factorial(d) for d in der}
    best = {0: 1.0}
    for k in range(1, K + 1):
        best[k] = min([best[k - 1]] + [best[k - d] * P0[d] for d in P0 if d <= k])
    return best[K]

if __name__ == '__main__':
    Ks = [4, 5, 6, 7, 8, 10, 12]
    print("(c1) static max-entropy m_K and sigma(K) (best full union of generic graphs, sum deg <= K)")
    for K in Ks:
        h0, mu = mK_static(K); print(f"K={K:2d}  m_K={h0:.5f} at mu={mu:.2f}   sigma(K)={sigma(K):.5f}   ratio sigma/m_K={sigma(K)/h0:.2f}")
    sys.stdout.flush()
    print("\n(c2) finite-p first-moment reference m_K(p) (independent lines, Sanov); columns: m_K(p) [argmin mu]")
    ps = [int(a) for a in sys.argv[1:]] or [29, 101, 307, 401, 503, 1009, 10007, 100003, 1000003]
    for K in Ks:
        row = []
        for q in ps:
            v, mu, r = mK_finite(K, q)
            row.append(f"{q}:{v:.4f}[{mu if mu is None else round(mu,2)}]")
        print(f"K={K:2d} " + "  ".join(row)); sys.stdout.flush()
