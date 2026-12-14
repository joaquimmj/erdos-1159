import numpy as np, itertools, random
from verify_witnesses import convert
F, P, C, S = convert("PG32_c5")
q = F.q; M = F.M
Sset = set(S)
L = P.loads(S)
print("hist", P.hist(S))
# point types: for each point, multiset of loads of lines through it
ptlines = [[] for _ in range(P.N)]
for j, Lj in enumerate(P.lines):
    for p in Lj: ptlines[p].append(j)
from collections import Counter
tin = Counter(); tout = Counter()
for p in range(P.N):
    c = tuple(sorted(Counter(L[j] for j in ptlines[p]).items()))
    (tin if p in Sset else tout)[c] += 1
print("types of points in S:", tin)
print("types of points off S (top):", tout.most_common(8))
# lines of load 5: is there a point on many of them?
five = [j for j in range(P.N) if L[j] == 5]
cnt = Counter(p for j in five for p in P.lines[j])
print("max #load-5 lines through a point:", cnt.most_common(5))
# conics through 5 random points of S
pts = [P.pts[i] for i in S]
def conic_through(five_pts):
    # solve a x^2+b y^2+c z^2+d xy+e xz+f yz = 0 over GF(q) (6 unknowns, 5 eq) by Gaussian elimination
    rows = []
    for (x, y, z) in five_pts:
        rows.append([M[x,x], M[y,y], M[z,z], M[x,y], M[x,z], M[y,z]])
    A = [list(map(int, r)) for r in rows]
    n = 6; piv = []; r = 0
    for c in range(n):
        k = next((i for i in range(r, len(A)) if A[i][c]), None)
        if k is None: continue
        A[r], A[k] = A[k], A[r]
        iv = F.inv[A[r][c]]
        A[r] = [F.mul(v, iv) for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [A[i][t] ^ F.mul(f, A[r][t]) for t in range(n)]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1: return None
    fc = free[0]
    sol = [0]*n; sol[fc] = 1
    for i, c in enumerate(piv): sol[c] = A[i][fc]
    return sol
allp = np.array(P.pts)
best = Counter()
random.seed(1)
for _ in range(3000):
    sol = conic_through(random.sample(pts, 5))
    if sol is None: continue
    a,b,c,d,e,f = sol
    X,Y,Z = allp[:,0], allp[:,1], allp[:,2]
    v = M[a][M[X,X]] ^ M[b][M[Y,Y]] ^ M[c][M[Z,Z]] ^ M[d][M[X,Y]] ^ M[e][M[X,Z]] ^ M[f][M[Y,Z]]
    on = set(np.nonzero(v==0)[0].tolist())
    best[len(on & Sset)] += 1
print("conics through 5 random S-points: |conic ∩ S| distribution", sorted(best.items()))
