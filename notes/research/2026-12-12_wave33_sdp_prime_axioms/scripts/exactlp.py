"""Tiny exact LP solver over the rationals (two-phase dense simplex, Bland's rule).

solve(c, A, b) minimises c.x subject to A x = b, x >= 0 (all entries Fractions or ints).
Returns ('optimal', value, x) / ('infeasible', None, None) / ('unbounded', None, None).
Exact arithmetic, so 'infeasible' and optimal values are certified (no rounding).
"""
from fractions import Fraction as Fr


def _pivot(T, r, c):
    pr = T[r]
    pv = pr[c]
    T[r] = pr = [v / pv for v in pr]
    for i, row in enumerate(T):
        if i != r and row[c] != 0:
            f = row[c]
            T[i] = [a - f * b for a, b in zip(row, pr)]


def _simplex(T, basis, ncols):
    # T: rows 0..m-1 constraints [A | b], last row = objective reduced costs [c | -z]
    m = len(T) - 1
    while True:
        obj = T[-1]
        enter = next((j for j in range(ncols) if obj[j] < 0), None)
        if enter is None:
            return 'optimal'
        best, leave = None, None
        for i in range(m):
            a = T[i][enter]
            if a > 0:
                ratio = T[i][-1] / a
                if best is None or ratio < best or (ratio == best and basis[i] < basis[leave]):
                    best, leave = ratio, i
        if leave is None:
            return 'unbounded'
        _pivot(T, leave, enter)
        basis[leave] = enter


def solve(c, A, b):
    m, n = len(A), len(c)
    A = [[Fr(v) for v in row] for row in A]
    b = [Fr(v) for v in b]
    for i in range(m):
        if b[i] < 0:
            A[i] = [-v for v in A[i]]; b[i] = -b[i]
    # phase I: artificials n..n+m-1
    T = [A[i] + [Fr(int(j == i)) for j in range(m)] + [b[i]] for i in range(m)]
    obj = [Fr(0)] * (n + m + 1)
    for i in range(m):
        for j in range(n):
            obj[j] -= A[i][j]
        obj[-1] -= b[i]
    T.append(obj)
    basis = list(range(n, n + m))
    _simplex(T, basis, n + m)
    if T[-1][-1] != 0:
        return 'infeasible', None, None
    # drive artificials out of the basis where possible
    for i in range(m):
        if basis[i] >= n:
            j = next((j for j in range(n) if T[i][j] != 0), None)
            if j is not None:
                _pivot(T, i, j); basis[i] = j
    keep = [i for i in range(m) if basis[i] < n]
    T2 = [T[i][:n] + [T[i][-1]] for i in keep]
    basis2 = [basis[i] for i in keep]
    obj = [Fr(v) for v in c] + [Fr(0)]
    for i, bi in enumerate(basis2):
        if obj[bi] != 0:
            f = obj[bi]
            obj = [a - f * r for a, r in zip(obj, T2[i])]
    T2.append(obj)
    st = _simplex(T2, basis2, n)
    if st == 'unbounded':
        return 'unbounded', None, None
    x = [Fr(0)] * n
    for i, bi in enumerate(basis2):
        x[bi] = T2[i][-1]
    return 'optimal', -T2[-1][-1], x


if __name__ == '__main__':
    # self-test: min x+y s.t. x+2y = 4, x - y >= -1 (x - y - s = -1)
    print(solve([1, 1, 0], [[1, 2, 0], [1, -1, -1]], [4, -1]))
    print(solve([1, 0], [[1, 1]], [-1]))
