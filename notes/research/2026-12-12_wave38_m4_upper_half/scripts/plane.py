"""Build PG(2,q) for q = p (prime) or q = 9, 27 (and other small prime powers).
Writes an incidence file: first line "q N", then N lines, line j = indices of the q+1 points on line j.
Points and lines are both indexed by normalised vectors; line [a,b,c] contains point (x,y,z) iff ax+by+cz = 0.
Usage: python3 plane.py q outfile
"""
import sys, itertools

def field(q):
    # returns (elements 0..q-1, add table, mul table)
    p = None
    for c in range(2, q + 1):
        if q % c == 0:
            p = c; break
    r = 0; t = q
    while t > 1:
        t //= p; r += 1
    if r == 1:
        add = [[(a + b) % p for b in range(q)] for a in range(q)]
        mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        return add, mul
    # irreducible polynomials: q=9: x^2+1 over F3 ... choose by search
    def polys():
        for coeffs in itertools.product(range(p), repeat=r):
            yield list(coeffs) + [1]  # monic, low..high
    def is_irred(f):
        # brute force: no root and (for r<=3) that suffices
        if r > 3:
            raise ValueError("r>3 not supported")
        for x in range(p):
            v = 0
            for c in reversed(f):
                v = (v * x + c) % p
            if v == 0:
                return False
        return True
    f = next(g for g in polys() if is_irred(g))
    def to_vec(a):
        v = []
        for _ in range(r):
            v.append(a % p); a //= p
        return v
    def to_int(v):
        a = 0
        for c in reversed(v):
            a = a * p + c
        return a
    def pmul(u, v):
        w = [0] * (2 * r - 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                w[i + j] = (w[i + j] + a * b) % p
        for k in range(2 * r - 2, r - 1, -1):
            c = w[k]
            if c:
                for i in range(r + 1):
                    w[k - r + i] = (w[k - r + i] - c * f[i]) % p
        return w[:r]
    add = [[to_int([(x + y) % p for x, y in zip(to_vec(a), to_vec(b))]) for b in range(q)] for a in range(q)]
    mul = [[to_int(pmul(to_vec(a), to_vec(b))) for b in range(q)] for a in range(q)]
    return add, mul

def build(q):
    add, mul = field(q)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    lines = []
    for L in pts:
        row = []
        for i, P in enumerate(pts):
            v = add[add[mul[L[0]][P[0]]][mul[L[1]][P[1]]]][mul[L[2]][P[2]]]
            if v == 0:
                row.append(i)
        assert len(row) == q + 1
        lines.append(row)
    return pts, lines

if __name__ == '__main__':
    q = int(sys.argv[1]); out = sys.argv[2]
    pts, lines = build(q)
    with open(out, 'w') as fh:
        fh.write(f"{q} {len(pts)}\n")
        for row in lines:
            fh.write(" ".join(map(str, row)) + "\n")
