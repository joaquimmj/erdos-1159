"""Structured conics: dual conics S invariant (up to scalar) under the Frobenius collineation (an element of the Singer
normaliser), together with all their translates by the Singer cycle modulo H: S_g = M^g S M^g^T, g = 0..m-1.
Evaluates phi on the given union of Singer line orbits for every nondegenerate member.
usage: structured.py p d res1,res2,...
"""
import sys, json, numpy as np
import conic_lib as C, census
sys.path.insert(0, census.os.path.join(census.HERE, '../../../../compute/lsinv'))
import groups

p, d = int(sys.argv[1]), int(sys.argv[2]); res = [int(x) for x in sys.argv[3].split(',')]
N = p * p + p + 1; m = N // d
D, abc = census.getD(p)
A = C.singer_lines(p, abc, res, m); F = C.features(A, p); n = len(A)
leg = C.legendre_table(p)
Fm = groups.frobenius_matrix(p, abc)                     # points: v -> Fm v
Phi = C.matmul(Fm, Fm, p)
assert C.matmul(Phi, Fm, p) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
# sanity: Phi maps lines of the set to lines (functional r -> r Phi)
idx = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def S_of(s):
    return C.s_to_S([int(x) for x in s])


def nullspace(Mt):
    """nullspace of a 6x6 matrix mod p (rows = equations)."""
    Mt = [list(r) for r in Mt]; piv = []; r = 0
    for c in range(6):
        pr = next((i for i in range(r, 6) if Mt[i][c] % p), None)
        if pr is None: continue
        Mt[r], Mt[pr] = Mt[pr], Mt[r]; inv = pow(Mt[r][c], p - 2, p)
        Mt[r] = [x * inv % p for x in Mt[r]]
        for i in range(6):
            if i != r and Mt[i][c] % p:
                f = Mt[i][c]; Mt[i] = [(x - f * y) % p for x, y in zip(Mt[i], Mt[r])]
        piv.append(c); r += 1
    free = [c for c in range(6) if c not in piv]; basis = []
    for fc in free:
        v = [0] * 6; v[fc] = 1
        for i, c in enumerate(piv): v[c] = (-Mt[i][fc]) % p
        basis.append(v)
    return basis


PhiT = [list(x) for x in zip(*Phi)]
fam = []
for lam in range(1, p):
    cols = []
    for k in range(6):
        e = [0] * 6; e[k] = 1; S = S_of(e)
        T = C.matmul(C.matmul(Phi, S, p), PhiT, p)
        cols.append([(T[i][j] - lam * S[i][j]) % p for (i, j) in idx])
    Mt = [[cols[k][r] for k in range(6)] for r in range(6)]
    B = nullspace(Mt)
    if B:
        fam.append((lam, B))
# enumerate projective members of each eigenspace (dimension <= 2 expected)
members = []
for lam, B in fam:
    if len(B) == 1: members.append(B[0])
    elif len(B) == 2:
        members.append(B[1])
        for t in range(p): members.append([(x + t * y) % p for x, y in zip(B[0], B[1])])
    else:
        raise SystemExit('eigenspace dim %d' % len(B))
Mx = [[0, 0, abc[0]], [1, 0, abc[1]], [0, 1, abc[2]]]
best = -1; scores = []; Mg = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
Ms = [];
for g in range(m):
    Ms.append(Mg); Mg = C.matmul(Mg, Mx, p)
cnt = 0
allS = []
for s in members:
    S = S_of(s)
    for g in range(m):
        G = Ms[g]; GT = [list(x) for x in zip(*G)]
        T = C.matmul(C.matmul(G, S, p), GT, p)
        allS.append([T[0][0], T[1][1], T[2][2], T[0][1], T[0][2], T[1][2]])
allS = np.array(allS, dtype=np.int64).T
gidx = np.tile(np.arange(m), len(members))
s0, s1, s2, s3, s4, s5 = allS
dt = (s0 * (s1 * s2 - s5 * s5) - s3 * (s3 * s2 - s5 * s4) + s4 * (s3 * s5 - s1 * s4)) % p
ok = dt != 0
nsq = next(x for x in range(2, p) if leg[x] == -1)
flip = leg[(-dt) % p] == -1
allS = np.where(flip[None, :], (allS * nsq) % p, allS)[:, ok]; gidx = gidx[ok]
sc = []
for b in range(0, allS.shape[1], 2000):
    sc.append(C.score_batch(F, allS[:, b:b + 2000], p, leg))
sc = np.concatenate(sc)
# Frobenius acts on line classes by c -> p c + s0 (mod m); a translate by g moves class c to c - g (up to sign
# convention we report both); fixed classes have 3x the variance (lines come in Frobenius triples).
Ds = set(D.tolist())
s0 = int(next(t for t in ((p * int(D[0]) - x) % N for x in D) if {(p * x) % N for x in D} == {(x + t) % N for x in Ds}))
fixed = [int(c) for c in range(m) if (p * c + s0) % m == c]
top = np.argsort(-sc)[:5]
topinfo = [(float(sc[t] / n), int(gidx[t]), sorted({(res[0] - gidx[t]) % m, (res[0] + gidx[t]) % m})) for t in top]
print(json.dumps(dict(p=p, d=d, res=res, n=n, fixed_classes=fixed, top=topinfo, eigen=[(lam, len(B)) for lam, B in fam], n_conics=int(ok.sum()),
                      phi_max=float(sc.max() / n), phi_mean=float(sc.mean() / n), phi_sd=float(sc.std() / n)), default=int))
