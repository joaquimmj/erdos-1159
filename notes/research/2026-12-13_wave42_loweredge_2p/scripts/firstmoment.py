"""Independent-lines first-moment heuristic for (1..C)-sets of size s in PG(2,p):
log E = log binom(N, s) + N * log P(1 <= X <= C), X ~ Hypergeometric(N, p+1, s).
HEURISTIC only (lines are not independent).  Prints the largest p (prime) with E >= 1 at s = 2p + K."""
from math import lgamma, log, exp
def lbin(n, k): return lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)
def logE(p, C, s):
    N = p*p + p + 1; n = p + 1
    P = sum(exp(lbin(n, x) + lbin(N-n, s-x) - lbin(N, s)) for x in range(1, C+1))
    return (lbin(N, s) + N*log(P)) / log(10)
primes = [x for x in range(5, 400) if all(x % d for d in range(2, int(x**.5)+1))]
for C in (5, 6, 7, 8, 9, 12):
    for K in (0, 7):
        last = max([p for p in primes if p > C and logE(p, C, 2*p+K) >= 0], default=None)
        row = ' '.join('%d:%.0f' % (p, logE(p, C, 2*p+K)) for p in (17, 19, 23, 29, 41, 61, 101))
        print('C=%2d s=2p+%d  last prime with E>=1: %s   log10 E at %s' % (C, K, last, row))
# best size per p at fixed C (where log E is maximal) for comparison
for C in (6, 8):
    print('C=%d argmax_s log E / p:' % C, ' '.join('%d:%.2f' % (p, max(range(p, 6*p), key=lambda s: logE(p, C, s))/p) for p in (17, 29, 61, 101)))
