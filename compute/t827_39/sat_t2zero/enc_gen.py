"""CNF: a 27-set S of PG(2,13) with every line meeting S in 1, 3 or 4 points (equivalently, for s = 27: cap-4
blocking set with t4 = 39, since the three count identities force t = (105,0,39,39) iff t2 = 0).
WLOG (t3 = 39 > 0, line stabiliser induces PGL(2,13) on the line, 3-transitive): l = {z=0} is a 3-secant with
S cap l = {(1,0,0),(0,1,0),(1,1,0)}.  usage: enc_t2zero.py [s] > f.cnf"""
import itertools, sys, re
p = int(sys.argv[1]); s = int(sys.argv[2]); ALLOW = set(map(int, sys.argv[3].split(","))); FRAME = sys.argv[4] == "1"
def norm(v):
    for x in v:
        if x % p:
            inv = pow(x, -1, p); return tuple(y * inv % p for y in v)
pts = sorted({norm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
idx = {P: i + 1 for i, P in enumerate(pts)}
lines = [[idx[P] for P in pts if sum(a * b for a, b in zip(L, P)) % p == 0] for L in pts]
N = p*p+p+1; assert len(pts) == N and all(len(l) == p+1 for l in lines)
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
    for j in range(1, 6):                           # forbid load exactly j-1 ... via o: load==c <-> o[c-1] & -o[c]
        pass
    O = [None] + o
    for c in range(0, 5):
        if c not in ALLOW:
            cl.append(([-O[c]] if c >= 1 else []) + [O[c + 1]])
    cl.append([-O[5]])
if FRAME:
    linf = [idx[P] for P in pts if P[2] == 0]
    fix = {idx[(1, 0, 0)], idx[(0, 1, 0)], idx[(1, 1, 0)]}
    cl += [[v] if v in fix else [-v] for v in linf]
    aff = [i for i in range(1, N + 1) if i not in linf]; m = s - 3
else:
    aff = list(range(1, N + 1)); m = s
o = tot(aff, m + 1); cl += [[o[m - 1]], [-o[m]]]    # exactly m points of aff
if len(sys.argv) > 5:
    for P in open(sys.argv[5]).read().split("\n"):
        P = P.strip()
        if P and not P.startswith("#"): cl.append([idx[norm(tuple(map(int, re.findall(r"-?\d+", P))))]])
print(f"p cnf {nv} {len(cl)}"); print("\n".join(" ".join(map(str, c)) + " 0" for c in cl))
