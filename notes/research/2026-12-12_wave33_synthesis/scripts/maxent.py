import warnings; warnings.filterwarnings("ignore")
# Max-entropy load laws on {0..K} with the two moment identities of a point set of size
# s = mu*q in a plane of order q (q -> infinity):  E[x] = mu,  E[x(x-1)] = mu^2.
# Max entropy relative to the Poisson reference: h_k ∝ exp(a k + b k(k-1))/k!.
# Solved through the convex dual  min_{a,b} log Z(a,b) - a mu - b mu^2.
# Prints, for each K, min over mu of h_0 (max-entropy uncovered fraction) and the law there.
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln, logsumexp

def maxent(mu, K, lo=0):
    ks = np.arange(lo, K + 1).astype(float); f2 = ks * (ks - 1)
    base = -gammaln(ks + 1)
    def dual(v):
        a, b = v; z = base + a * ks + b * f2; L = logsumexp(z)
        h = np.exp(z - L)
        return L - a * mu - b * mu * mu, np.array([h @ ks - mu, h @ f2 - mu * mu])
    r = minimize(dual, [np.log(mu), 0.0], jac=True, method='BFGS', options={'gtol': 1e-12, 'maxiter': 2000})
    a, b = r.x; z = base + a * ks + b * f2; h = np.exp(z - logsumexp(z))
    err = max(abs(h @ ks - mu), abs(h @ f2 - mu * mu))
    return h, err

if __name__ == '__main__':
    print("K  mu*   h0_maxent_min  exp(-mu*)  moment_err   law at optimum (h_0..h_K)")
    for K in range(4, 13):
        best = (9, None, None, None)
        for mu in np.arange(0.5, K - 1.3, 0.02):
            h, err = maxent(mu, K)
            if err < 1e-7 and h[0] < best[0]:
                best = (h[0], mu, h, err)
        h0, mu, h, err = best
        print(f"{K:2d} {mu:5.2f}  {h0:.5f}       {np.exp(-mu):.5f}    {err:.1e}   {np.round(h, 3).tolist()}")
