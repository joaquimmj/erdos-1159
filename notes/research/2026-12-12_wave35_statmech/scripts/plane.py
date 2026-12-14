"""PG(2,q) for q = p^r (small), self-contained.  GF(p^r) by polynomial arithmetic.
Points/lines indexed 0..N-1; LP[i] = sorted points on line i."""
import itertools
IRR = {(2,2):[1,1,1],(2,3):[1,1,0,1],(3,2):[2,2,1],(3,3):[1,2,0,1],(5,2):[2,1,1],(7,2):[3,1,1]}
class GF:
    def __init__(s, p, r=1):
        s.p, s.r, s.q = p, r, p**r
        q = s.q
        dig = [[(x//p**i) % p for i in range(r)] for x in range(q)]
        enc = lambda v: sum(c*p**i for i, c in enumerate(v))
        s.add = [[enc([(a+b) % p for a, b in zip(dig[x], dig[y])]) for y in range(q)] for x in range(q)]
        if r == 1:
            s.mul = [[(x*y) % p for y in range(q)] for x in range(q)]
        else:
            m = IRR[(p, r)]
            def pm(a, b):
                pr = [0]*(2*r-1)
                for i in range(r):
                    for j in range(r):
                        pr[i+j] = (pr[i+j] + a[i]*b[j]) % p
                for k in range(2*r-2, r-1, -1):
                    c = pr[k]
                    if c:
                        for i in range(r+1):
                            pr[k-r+i] = (pr[k-r+i] - c*m[i]) % p
                return enc(pr[:r])
            s.mul = [[pm(dig[x], dig[y]) for y in range(q)] for x in range(q)]
        s.inv = [0]*q
        for a in range(1, q):
            w = [b for b in range(q) if s.mul[a][b] == 1]
            assert len(w) == 1, 'not a field'
            s.inv[a] = w[0]

def plane(q):
    p = min(d for d in range(2, q+1) if q % d == 0); r = 0; t = q
    while t > 1: t //= p; r += 1
    F = GF(p, r)
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    idx = {v: i for i, v in enumerate(pts)}
    def dot(a, b):
        s = 0
        for u, v in zip(a, b): s = F.add[s][F.mul[u][v]]
        return s
    LP = [sorted(i for i, P in enumerate(pts) if dot(P, L) == 0) for L in pts]
    assert all(len(l) == q+1 for l in LP)
    return F, pts, LP

def write(q, fn):
    F, pts, LP = plane(q)
    with open(fn, 'w') as f:
        f.write(f"{q} {len(LP)}\n")
        for l in LP: f.write(' '.join(map(str, l)) + '\n')

if __name__ == '__main__':
    import sys
    for q in map(int, sys.argv[1:]):
        write(q, f'out/pg{q}.txt')
