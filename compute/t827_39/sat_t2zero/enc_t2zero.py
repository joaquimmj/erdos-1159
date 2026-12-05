"""CNF: a 27-set S of PG(2,13) with every line meeting S in 1, 3 or 4 points (equivalently, for s = 27: cap-4
blocking set with t4 = 39, since the three count identities force t = (105,0,39,39) iff t2 = 0).
WLOG (t3 = 39 > 0, line stabiliser induces PGL(2,13) on the line, 3-transitive): l = {z=0} is a 3-secant with
S cap l = {(1,0,0),(0,1,0),(1,1,0)}.  usage: enc_t2zero.py [s] > f.cnf"""
import itertools, sys
p = 13; s = int(sys.argv[1]) if len(sys.argv) > 1 else 27
def norm(v):
    for x in v:
        if x % p:
            inv = pow(x, -1, p); return tuple(y * inv % p for y in v)
pts = sorted({norm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
idx = {P: i + 1 for i, P in enumerate(pts)}
lines = [[idx[P] for P in pts if sum(a * b for a, b in zip(L, P)) % p == 0] for L in pts]
assert len(pts) == 183 and all(len(l) == 14 for l in lines)
nv = len(pts); cl = []
def new():
    global nv; nv += 1; return nv
def tot(xs, cap):
    """outputs o[1..min(len,cap)] with o[j] <-> (#true >= j) (exact up to cap)"""
    if len(xs) == 1: return [xs[0]]
    a = tot(xs[:len(xs)//2], cap); b = tot(xs[len(xs)//2:], cap)
    m = min(len(a) + len(b), cap); o = [new() for _ in range(m)]
    A = [None] + a; B = [None] + b; O = [None] + o
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            if 1 <= i + j <= m:   # A>=i & B>=j -> O>=i+j
                cl.append(([-A[i]] if i else []) + ([-B[j]] if j else []) + [O[i + j]])
            k = i + j + 1         # A<i+1 & B<j+1 -> O<i+j+1
            if k <= m:
                c = [-O[k]]
                if i < len(a): c.append(A[i + 1])
                if j < len(b): c.append(B[j + 1])
                cl.append(c)
    return o
for L in lines:
    o = tot(L, 5)
    cl += [[o[0]], [-o[4]], [-o[1], o[2]]]          # load in {1,3,4}
linf = [idx[P] for P in pts if P[2] == 0]
fix = {idx[(1, 0, 0)], idx[(0, 1, 0)], idx[(1, 1, 0)]}
cl += [[v] if v in fix else [-v] for v in linf]
aff = [i for i in range(1, 184) if i not in linf]
o = tot(aff, s - 2); cl += [[o[s - 4]], [-o[s - 3]]]    # exactly s-3 affine points
print(f"p cnf {nv} {len(cl)}"); print("\n".join(" ".join(map(str, c)) + " 0" for c in cl))
