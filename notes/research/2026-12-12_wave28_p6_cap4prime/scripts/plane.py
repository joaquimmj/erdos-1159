"""PG(2,q) for q prime or q = 4, 8, 9, 16 (small fields), points/lines as index lists."""
import itertools

def field(q):
    """return (elements 0..q-1, add table, mul table)"""
    from sympy import isprime
    if isprime(q):
        A = [[(a+b) % q for b in range(q)] for a in range(q)]
        M = [[(a*b) % q for b in range(q)] for a in range(q)]
        return A, M
    polys = {4: (2, 2, [1, 1]), 8: (2, 3, [1, 1, 0]), 9: (3, 2, [1, 0]), 16: (2, 4, [1, 1, 0, 0])}
    # element = integer with base-ch digits; modulus x^n = sum c_i x^i  (x^2 = x+1 for 4; x^3=x+1 for 8; x^2=-1 for 9; x^4=x+1 for 16)
    ch, n, red = polys[q]
    if q == 9: red = [ch-1, 0]          # x^2 = -1  (x^2+1 irreducible over F_3)
    def dig(a): return [(a // ch**i) % ch for i in range(n)]
    def und(d): return sum(d[i]*ch**i for i in range(n))
    def mul(a, b):
        da, db = dig(a), dig(b)
        prod = [0]*(2*n-1)
        for i in range(n):
            for j in range(n):
                prod[i+j] = (prod[i+j] + da[i]*db[j]) % ch
        for k in range(2*n-2, n-1, -1):
            c = prod[k]; prod[k] = 0
            for i in range(n):
                prod[k-n+i] = (prod[k-n+i] + c*red[i]) % ch
        return und(prod[:n])
    A = [[und([(x+y) % ch for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
    M = [[mul(a, b) for b in range(q)] for a in range(q)]
    # sanity: field
    for a in range(1, q):
        assert sum(1 for b in range(q) if M[a][b] == 1) == 1
    return A, M

def pg2(q):
    A, M = field(q)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for (a, b, c) in pts:  # line coordinates use the same normalised triples
        L = [i for i, (x, y, z) in enumerate(pts) if A[A[M[a][x]][M[b][y]]][M[c][z]] == 0]
        assert len(L) == q+1
        lines.append(L)
    ptlines = [[] for _ in pts]
    for j, L in enumerate(lines):
        for i in L: ptlines[i].append(j)
    return pts, lines, ptlines
