"""Size window of (1..C)-sets in PG(2,q) from sum (n-1)(n-C) <= 0 (solid, elementary)."""
import math, sys
def window(q, C):
    # s^2 - ((C+1)q + C+1 - q... ) : sum n = s(q+1), sum n(n-1) = s(s-1), N = q^2+q+1
    # sum (n-1)(n-C) = s(s-1) + s(q+1) - (C+1) s (q+1) + C N... careful: (n-1)(n-C)= n(n-1) - C n + C
    N = q*q + q + 1
    f = lambda s: s*(s-1) - C*s*(q+1) + C*N
    return [s for s in range(0, N+1) if f(s) <= 0]
if __name__ == '__main__':
    for q in map(int, sys.argv[1:]):
        w = window(q, 4)
        print(q, 'C=4 window', w[0], w[-1], 'centre 2q+3 =', 2*q+3)
