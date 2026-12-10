# moment-conditioned first-moment heuristic, binomial base. prints N*rate (log expected count) and thresholds.
import numpy as np, math, sys
from scipy.optimize import minimize
def lbinom(n,k): return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def I(C, base, mu, m2):
    k = np.arange(1, C+1); logq = base[1:C+1]
    def neg(ab):
        a, b = ab; z = logq + a*k + b*k*(k-1); M = z.max(); return -(a*mu + b*m2 - (M + math.log(np.exp(z-M).sum())))
    r = minimize(neg, [0., 0.], method='BFGS'); return -r.fun
def rate(p, C, s):
    N = p*p+p+1; x = s/N; mu = s*(p+1)/N; m2 = s*(s-1)/N
    var = m2 + mu - mu*mu
    if not (1 < mu < C) or var <= 0 or var > (mu-1)*(C-mu): return -1e9
    base = np.array([lbinom(p+1,i) + i*math.log(x) + (p+1-i)*math.log1p(-x) for i in range(C+1)])
    return lbinom(N, s)/N - I(C, base, mu, m2)
def best(p, C):
    return max((rate(p, C, s), s) for s in range(p+2, C*p, max(1, p//60)))
isprime = lambda q: q > 1 and all(q % r for r in range(2, int(q**.5)+1))
if __name__ == '__main__':
    if sys.argv[1] == 'pt':
        for a in sys.argv[2:]:
            p, C = map(int, a.split(',')); r, s = best(p, C); N = p*p+p+1
            print(f"p={p} C={C} best s={s} rate={r:.5f} log E ~ N*rate = {N*r:.1f}")
    else:
        for C in range(4, int(sys.argv[2])+1):
            lo = 3
            ps = [q for q in range(3, 20000) if isprime(q)]
            # binary search assuming monotone sign change
            a, b = 0, len(ps)-1
            while b - a > 1:
                m = (a+b)//2
                if best(ps[m], C)[0] >= 0: a = m
                else: b = m
            print(C, 'threshold: last p with rate>=0:', ps[a], 'next', ps[b], flush=True)
