"""Nullstellensatz dual feasibility over small fields F_r, symmetrised only under a Singer cycle
(order N = q^2+q+1, coprime to r when r does not divide N), so the reduction is valid in every characteristic r with gcd(r,N)=1.
Same encoding as ns_sym.py.  Rank via random projection (rank-preserving w.h.p.) + flint nmod_mat."""
import sys, itertools, random, time
import numpy as np, scipy.sparse as sp, flint
from plane import Plane

def singer_perm(P, seed=0):
    rnd = random.Random(seed)
    q = P.q
    while True:
        g = [[rnd.randrange(q) for _ in range(3)] for _ in range(3)]
        if not P._det(g): continue
        perm = [P._apply(g, x) for x in range(P.N)]
        # cycle length of point 0
        x, n = perm[0], 1
        while x != 0: x = perm[x]; n += 1
        if n == P.N: return perm

def run(q, C, D, r, seed=1):
    P = Plane(q); N = P.N
    s = singer_perm(P)
    pows = [list(range(N))]
    for _ in range(N - 1): pows.append([s[x] for x in pows[-1]])
    def can(W):
        return min(tuple(sorted(pw[x] for x in W)) for pw in pows)
    def adm(W):
        return all(len(S) <= C for S in P.lines_of_set(W))
    t0 = time.time()
    reps = {0: [()]}; allU = [()]
    for k in range(1, D - C + 1):
        seen = {}
        for R in reps[k - 1]:
            for x in range(N):
                if x in R: continue
                W = tuple(sorted(R + (x,)))
                if not adm(W): continue
                c = can(W)
                if c not in seen: seen[c] = W
        reps[k] = list(seen.values()); allU += reps[k]
    col = {(): 0}; cache = {}
    rows = []
    for U in allU:
        for L in P.lines:
            row = {}
            for j in range(C + 1):
                for J in itertools.combinations(L, j):
                    W = frozenset(U) | frozenset(J)
                    if W not in cache:
                        cache[W] = can(W) if adm(W) else None
                    c = cache[W]
                    if c is None: continue
                    if c not in col: col[c] = len(col)
                    row[col[c]] = row.get(col[c], 0) + (-1) ** j
            row = {k: v % r for k, v in row.items() if v % r}
            if row: rows.append(row)
    m, n = len(rows), len(col)
    print(f'q={q} C={C} D={D} r={r}: Singer-orbit U reps {len(allU)}, rows {m}, cols {n}, {time.time()-t0:.1f}s', flush=True)
    ri, ci, vv = [], [], []
    for i, row in enumerate(rows):
        for k, v in row.items(): ri.append(i); ci.append(k); vv.append(v)
    ri.append(m); ci.append(0); vv.append(1)        # extra row e_0
    A = sp.csr_matrix((np.array(vv, dtype=np.int64), (ri, ci)), shape=(m + 1, n))
    k = min(n, m + 12)
    rng = np.random.default_rng(seed)
    R = rng.integers(0, r, size=(n, k), dtype=np.int64)
    B = (A @ R) % r
    def rank(Bm):
        M = flint.nmod_mat(Bm.shape[0], Bm.shape[1], [int(x) for x in Bm.flatten()], r)
        return M.rank()
    rA = rank(B[:m]); rM = rank(B)
    feas = (rM == rA + 1)
    print(f'   rank {rA}/{rM}: dual {"EXISTS (no degree-%d refutation over F_%d)" % (D, r) if feas else "NONE (refutation exists over F_%d)" % r}  {time.time()-t0:.1f}s', flush=True)
    return feas

if __name__ == '__main__':
    q, C, D = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for r in [int(x) for x in sys.argv[4].split(',')]:
        run(q, C, D, r)
