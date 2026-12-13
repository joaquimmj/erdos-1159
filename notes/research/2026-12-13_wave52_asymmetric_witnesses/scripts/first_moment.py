"""First-moment (heuristic) level for the richest conic / cubic on a uniform random s-subset of PG(2,p):
the largest k with  #curves * P(Bin(p+1, s/N) >= k) >= 1, with #conics = p^5 (smooth, ~|PGL3|/|PGL2|)
and #cubics = p^9 (curves with ~p+1 points). Also the 7-net / 3-net view is NOT modelled (heuristic only).
usage: python3 first_moment.py p s [p s ...]"""
import sys, math


def tail(n, q, k):
    return sum(math.comb(n, j) * q ** j * (1 - q) ** (n - j) for j in range(k, n + 1))


def level(p, s, ncurves):
    N = p * p + p + 1; q = s / N; k = 1
    while ncurves * tail(p + 1, q, k + 1) >= 1: k += 1
    return k


if __name__ == '__main__':
    a = sys.argv[1:]
    for i in range(0, len(a), 2):
        p, s = int(a[i]), int(a[i + 1])
        print('p=%d s=%d conic_fm=%d cubic_fm=%d' % (p, s, level(p, s, p ** 5), level(p, s, p ** 9)))
