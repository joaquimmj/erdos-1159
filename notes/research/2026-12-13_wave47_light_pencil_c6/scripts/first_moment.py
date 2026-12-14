"""Independence (first-moment) heuristic, C = 6, s = 3q+3.
full-U3 pencil shape: choose 3 of the q points on each of the q+1 lines through V (V not in S);
a line not through V then has load exactly Binomial(q+1, 3/q) (one independent Bernoulli per
pencil line).  Unrestricted: a uniform (3q+3)-subset; a line has hypergeometric load.
log E = log(#sets) + (#lines tested) * log P(load in [1,C]).  HEURISTIC (ignores correlations)."""
import math
from math import comb, log
C = 6
def hyp(N, K, n, k):
    return comb(K, k) * comb(N - K, n - k) / comb(N, n)
print(' q   lnE_full   lnE_unres   diff(entropy)')
for q in [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 53, 59, 61, 71, 101, 131, 151, 173, 199]:
    N = q * q + q + 1
    s = 3 * q + 3
    pb = sum(comb(q + 1, k) * (3 / q) ** k * (1 - 3 / q) ** (q + 1 - k) for k in range(1, C + 1))
    lf = (q + 1) * log(comb(q, 3)) + (N - q - 1) * log(pb)
    ph = sum(hyp(N, q + 1, s, k) for k in range(1, C + 1))
    lu = math.lgamma(N + 1) - math.lgamma(s + 1) - math.lgamma(N - s + 1) + N * log(ph)
    print('%3d %10.1f %10.1f %10.1f' % (q, lf, lu, (q + 1) * log(comb(q, 3)) - (math.lgamma(N + 1) - math.lgamma(s + 1) - math.lgamma(N - s + 1))))
