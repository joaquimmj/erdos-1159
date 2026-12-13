"""Schur-triple counts r(A) = #{(a,b,c) in A^3 : a+b+c = 0} for A in Z/p (the group of smooth
points of a cuspidal cubic over F_p, flex origin) versus F_3^r (char 3).  Exhaustive max/min over
|A| = k for small p, compared with intervals (prime case) and subgroups (char 3).
Collinear distinct triples on the cuspidal cubic correspond to a+b+c = 0 with a,b,c distinct."""
import itertools
import sys


def r_count(A, add, zero_of):
    S = set(A)
    return sum(1 for a in A for b in A if zero_of(a, b) in S)


def zp(p, kmax):
    res = []
    for k in range(2, kmax + 1):
        best, worst = -1, 10 ** 9
        for A in itertools.combinations(range(p), k):
            if A[0] != 0 and k < p:   # translation does not preserve a+b+c=0; keep all sets
                pass
            S = set(A)
            r = sum(1 for a in A for b in A if (-a - b) % p in S)
            best = max(best, r)
            worst = min(worst, r)
        # centred interval {-(k-1)/2..}
        best_int = 0
        for start in range(p):
            I = {(start + i) % p for i in range(k)}
            best_int = max(best_int, sum(1 for a in I for b in I if (-a - b) % p in I))
        res.append((k, best, best_int, worst, k * k))
    return res


def f3r(r, kmax):
    q = 3 ** r
    vec = list(itertools.product(range(3), repeat=r))
    neg = lambda u, v: tuple((-x - y) % 3 for x, y in zip(u, v))
    res = []
    for k in range(2, kmax + 1):
        best = -1
        for A in itertools.combinations(vec, k):
            S = set(A)
            rr = sum(1 for a in A for b in A if neg(a, b) in S)
            best = max(best, rr)
        res.append((k, best, k * k))
    return res


if __name__ == '__main__':
    for p in (11, 13, 17):
        print('Z/%d: (k, max r, max over intervals, min r, k^2)' % p)
        for row in zp(p, min(p - 1, 9 if p == 17 else p - 1)):
            print('  ', row)
    print('F_3^2 (q = 9): (k, max r, k^2)')
    for row in f3r(2, 9):
        print('  ', row)
