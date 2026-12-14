# Structure of the q = 5 exact (eps = 0) tangent-free witness: full stabiliser in PGL(3,5), line types,
# tangent-free external points, and the point/line incidence statistics.
import itertools, collections
p = 5
def norm(v):
    v = [t % p for t in v]
    for t in v:
        if t: inv = pow(t, p - 2, p); return tuple(x * inv % p for x in v)
pts = sorted({norm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
lines = pts  # dual coordinates
inc = lambda P, L: sum(a * b for a, b in zip(P, L)) % p == 0
A = [(0,0),(0,1),(1,2),(1,4),(2,3),(2,4),(3,3),(3,4),(4,3),(4,4)]; I = [3, 4]
S = [norm((x, y, 1)) for x, y in A] + [norm((1, m, 0)) for m in I]
Ss = set(S)
load = {L: sum(inc(P, L) for P in S) for L in lines}
print('|S| =', len(S), ' line-load spectrum:', dict(sorted(collections.Counter(load.values()).items())))
tf = [P for P in pts if P not in Ss and all(load[L] >= 2 for L in lines if inc(P, L))]
print('tangent-free external points:', tf)
# per point of S: number of 4-lines, 3-lines through it
for P in S:
    c = collections.Counter(load[L] for L in lines if inc(P, L))
    print(' point', P, dict(sorted(c.items())))
# stabiliser via ordered frames
def det(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % p
def solve_map(src, dst):
    # matrix M with M*src_i ~ dst_i, i=0..3 (src, dst frames)
    # columns: M = D * diag(l) * Sinv  where standard approach: find l with sum l_i d_i = l_4 d_4 ...
    import itertools
    for M in maps_cache.get((src, dst), []): return M
    return None
def matmul(M, v): return tuple(sum(M[i][j] * v[j] for j in range(3)) % p for i in range(3))
def inv3(M):
    d = det(M); di = pow(d, p - 2, p)
    C = [[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            m = [[M[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
            C[j][i] = ((-1) ** (i + j) * (m[0][0]*m[1][1]-m[0][1]*m[1][0]) * di) % p
    return C
def frame_matrix(f):
    # matrix sending e1,e2,e3,(1,1,1) to f0,f1,f2,f3
    B = [[f[j][i] for j in range(3)] for i in range(3)]
    if det(B) == 0: return None
    l = matmul(inv3(B), f[3])
    if 0 in l: return None
    return [[B[i][j] * l[j] % p for j in range(3)] for i in range(3)]
frames = [f for f in itertools.permutations(S, 4) if frame_matrix(f) is not None]
F0 = frame_matrix(frames[0]); F0i = inv3(F0)
stab = []
for f in frames:
    M = frame_matrix(f); T = [[sum(M[i][k] * F0i[k][j] for k in range(3)) % p for j in range(3)] for i in range(3)]
    if all(norm(matmul(T, P)) in Ss for P in S): stab.append(T)
print('|Stab_PGL(3,5)(S)| =', len(stab))
orders = collections.Counter()
for T in stab:
    k, X = 1, T
    while not all((X[i][j] * pow(X[0][0] if X[0][0] else (X[1][1] if X[1][1] else X[2][2]), p - 2, p)) % p == (i == j) for i in range(3) for j in range(3)):
        X = [[sum(X[i][t] * T[t][j] for t in range(3)) % p for j in range(3)] for i in range(3)]; k += 1
    orders[k] += 1
print('element orders:', dict(orders))
fixed = [P for P in tf if all(norm(matmul(T, P)) == P for T in stab)]
print('tangent-free points fixed by the whole stabiliser:', fixed)
