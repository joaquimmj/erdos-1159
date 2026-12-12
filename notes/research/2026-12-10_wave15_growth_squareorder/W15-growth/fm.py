# first-moment heuristic with exact plane moment constraints (sum_L |S∩L| = s(p+1), sum_L C(|S∩L|,2) = C(s,2))
import numpy as np, math
from scipy.optimize import minimize
def I(C, mu, m2):
    k = np.arange(1, C+1); logq = k*math.log(mu) - mu - np.array([math.lgamma(x+1) for x in k])
    # dual: min_pi KL(pi||q) s.t. E k = mu, E k(k-1) = m2  -> max_{a,b} a mu + b m2 - log sum q e^{a k + b k(k-1)}
    def neg(ab):
        a, b = ab; z = logq + a*k + b*k*(k-1); M = z.max(); return -(a*mu + b*m2 - (M + math.log(np.exp(z-M).sum())))
    r = minimize(neg, [0., 0.], method='BFGS'); return -r.fun
def rate(p, C, s):
    N = p*p+p+1; mu = s*(p+1)/N; m2 = s*(s-1)/N
    if not (1 < mu < C): return -1e9
    if m2 + mu - mu*mu < 0 or m2 + mu - mu*mu > (mu-1)*(C-mu) + 1e-12: return -1e9  # variance feasibility on [1,C]
    ent = (math.lgamma(N+1) - math.lgamma(s+1) - math.lgamma(N-s+1)) / N
    return ent - I(C, mu, m2)
def best(p, C):
    return max((rate(p, C, s), s) for s in range(p+2, C*p, max(1, p//40)))
if __name__ == '__main__':
    for C in range(4, 11):
        # threshold: largest p (prime) with best rate >= 0
        last = None
        for p in [q for q in range(3, 3000) if all(q % r for r in range(2, int(q**.5)+1))]:
            r, s = best(p, C)
            if r >= 0: last = (p, s)
            elif last and p > 3*last[0]: break
        print(C, 'first-moment threshold p ~', last, flush=True)
