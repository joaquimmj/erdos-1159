"""YES side in characteristic 3: two-graph sets TG = {(x, x^3)} u {(x, nu x^3)} in PG(2,3^r) (first nu
giving a blocking set) and unions TG u g(TG) with random collineations g (cap <= 8).
Reports Theorem A quantities with checker A' on all points and checker B (projection) on all points
for q <= QB, else on a 600-point sample plus the argmin points.
usage: python3 yes_sets.py QB q1 q2 ..."""
import sys, math
import numpy as np
from hpl import Plane
from hcount import h_counts

QB = int(sys.argv[1])
rng = np.random.default_rng(11)


def checkB(PL, S, cnt, C, pts):
    F, q = PL.F, PL.q
    P = PL.pts[S]
    inS = np.zeros(PL.N, bool); inS[S] = True
    for w in pts:
        V = PL.pts[w]
        others = P[~(P == V).all(1)]
        L = PL.cross(np.broadcast_to(V, others.shape), others)
        piv = np.where(L[:, 2] != 0, L[:, 2], np.where(L[:, 1] != 0, L[:, 1], L[:, 0]))
        W = F.mul[L, F.inv[piv][:, None]]
        _, c = np.unique(W[:, 0] * q * q + W[:, 1] * q + W[:, 2], return_counts=True)
        c = c + int(inS[w])
        if not inS[w] and len(c) != q + 1:
            return False
        if c.max() > C:
            return False
        for t in range(2, C + 1):
            if (c >= t).sum() != cnt[t][w]:
                return False
    return True


def report(PL, S, label):
    q = PL.q
    ld, cnt = h_counts(PL, S, 9)
    C = int(ld.max()); s = len(S)
    assert ld.min() >= 1
    inS = np.zeros(PL.N, bool); inS[S] = True
    tang = (q + 1) - cnt[2]
    ess = inS & (tang >= 1)
    bb = int((tang[ess] - (2 * q + 1 - s)).min()) if ess.any() else None
    A3 = math.ceil(max(q - 1, s - q - 2) / (C - 2))
    A4 = math.ceil(max(2 * q - s - 1, s - 2 * q - 3, 0) / (C - 3)) if C > 3 else None
    h4 = cnt[4]
    vS = np.where(ess)[0][np.argmin(h4[ess])] if ess.any() else None
    vO = np.where(~inS)[0][np.argmin(h4[~inS])]
    pts = np.arange(PL.N) if q <= QB else np.unique(np.concatenate([rng.choice(PL.N, 600, replace=False), [vO] + ([vS] if vS is not None else [])]))
    okB = checkB(PL, S, cnt, C, pts)
    # pencil at the V-in-S argmin: number of lines through it with load != 3
    prof = None
    print(f'{label}\tq={q}\tC={C}\ts={s}\tess={int(ess.sum())}\tBBslack={bb}\tA3={A3}\th3_ess_min={int(cnt[3][ess].min()) if ess.any() else None}'
          f'\tA4={A4}\th4_ess_min={int(h4[ess].min()) if ess.any() else None}\th4_out_min={int(h4[~inS].min())}'
          f'\th4_all_min={int(h4.min())}\th4_mean={h4.mean():.2f}\th4_out_min/q={h4[~inS].min()/q:.3f}\tB={okB}({"all" if q <= QB else "sample"})', flush=True)
    return C


def two_graph(PL):
    F, q = PL.F, PL.q
    cube = F.frob  # x -> x^3
    for nu in range(2, q):
        pts = [(x, int(cube[x]), 1) for x in range(q)] + [(x, int(F.mul[nu, cube[x]]), 1) for x in range(q)]
        S = np.unique(PL.norm_first(np.array(pts)))
        from hpl import loads_A
        for m in range(q):          # one ideal point (1:m:0), never the vertical direction (0:1:0)
            T = np.union1d(S, PL.norm_first(np.array([(1, m, 0)])))
            ld = loads_A(PL, T)
            if ld.min() >= 1 and ld.max() <= 4:
                return nu, T, int(ld.max())
    return None


def random_collineation(PL):
    F, q = PL.F, PL.q
    while True:
        M = rng.integers(0, q, (3, 3))
        # det != 0
        d = F.sub[F.add[F.add[F.mul[M[0,0], F.sub[F.mul[M[1,1], M[2,2]], F.mul[M[1,2], M[2,1]]]],
                            F.mul[M[0,2], F.sub[F.mul[M[1,0], M[2,1]], F.mul[M[1,1], M[2,0]]]]], 0],
                  F.mul[M[0,1], F.sub[F.mul[M[1,0], M[2,2]], F.mul[M[1,2], M[2,0]]]]]
        if d != 0:
            return M


def apply(PL, M, S):
    F = PL.F
    P = PL.pts[S]
    out = []
    for i in range(3):
        acc = np.zeros(len(P), dtype=np.int64)
        for j in range(3):
            acc = F.add[acc, F.mul[M[i, j], P[:, j]]]
        out.append(acc)
    return np.unique(PL.norm_first(np.stack(out, 1)))


for q in map(int, sys.argv[2:]):
    PL = Plane(q)
    nu, S, C = two_graph(PL)
    report(PL, S, f'TG(nu={nu})')
    for k in range(2):
        g = random_collineation(PL)
        U = np.union1d(S, apply(PL, g, S))
        report(PL, U, f'TG+g(TG)#{k}')
