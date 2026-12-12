"""Invariants of point sets in PG(2,q): loads, tangents per point, Hilbert function, max points on an
irreducible conic, C-lines per point, collinearity graph data.  usage: python3 invariants.py in.jsonl [out.jsonl]"""
import sys, json, itertools
import numpy as np
import geo

def rank_gf(F, rows):
    A = [list(map(int, r)) for r in rows]
    if not A: return 0
    m, n = len(A), len(A[0]); r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        iv = int(F.inv[A[r][c]])
        A[r] = [int(F.mul[iv, v]) for v in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [int(F.sub[A[i][k], F.mul[f, A[r][k]]]) for k in range(n)]
        r += 1
        if r == m: break
    return r

def monos(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]

def powtab(F, e):
    out = np.ones(F.q, int) if e == 0 else np.arange(F.q)
    for _ in range(e - 1): out = F.mul[out, np.arange(F.q)]
    return out if e else np.ones(F.q, int)

def eval_monos(P, S, d):
    F = P.F; V = P.pts[S]
    cols = []
    for (a, b, c) in monos(d):
        col = F.mul[F.mul[powtab(F, a)[V[:, 0]], powtab(F, b)[V[:, 1]]], powtab(F, c)[V[:, 2]]]
        cols.append(col)
    return np.array(cols).T

def hilbert(P, S, dmax=6):
    return [rank_gf(P.F, eval_monos(P, S, d).tolist()) for d in range(1, dmax + 1)]

def max_conic(P, S):
    """max |S cap Q| over nondegenerate conics Q (odd q)."""
    F = P.F; q = P.q
    E = eval_monos(P, S, 2)  # s x 6, order x^2,xy,xz,y^2,yz,z^2? monos(2): (0,0,2)=z^2,(0,1,1)=yz,(0,2,0)=y^2,(1,0,1)=xz,(1,1,0)=xy,(2,0,0)=x^2
    best = 0
    forms = np.array(list(itertools.product(range(q), repeat=5)))  # leading coefficient handled by loop
    for lead in range(q):
        Fm = np.concatenate([np.full((len(forms), 1), lead), forms], axis=1)
        if lead == 0: pass
        # coefficient order matches monos(2): z2, yz, y2, xz, xy, x2
        z2, yz, y2, xz, xy, x2 = [Fm[:, k] for k in range(6)]
        M, A, Sb = F.mul, F.add, F.sub
        two = A[1, 1]
        a, d, f = M[two, x2], M[two, y2], M[two, z2]
        b, c, e = xy, xz, yz
        det = Sb[M[a, Sb[M[d, f], M[e, e]]], M[b, Sb[M[b, f], M[e, c]]]]
        det = A[det, M[c, Sb[M[b, e], M[d, c]]]]
        nd = det != 0
        Fm = Fm[nd]
        if F.p == q:
            vals = (Fm @ E.T) % q
            cnt = (vals == 0).sum(1)
        else:
            cnt = np.zeros(len(Fm), int)
            for i in range(len(S)):
                acc = np.zeros(len(Fm), int)
                for k in range(6): acc = A[acc, M[Fm[:, k], E[i, k]]]
                cnt += (acc == 0)
        if len(cnt): best = max(best, int(cnt.max()))
    return best

def invariants(P, S, C):
    S = sorted(S); N = P.N
    ld = P.loads(S)
    spec = np.bincount(ld, minlength=C + 1).tolist()
    tang = [int(sum(ld[l] == 1 for l in P.pt_lines[j])) for j in S]
    clines = [int(sum(ld[l] == C for l in P.pt_lines[j])) for j in S]
    hf = hilbert(P, S, 6)
    gen = [min(len(S), (d + 1) * (d + 2) // 2) for d in range(1, 7)]
    dmin = next((d for d in range(1, 7) if hf[d - 1] < (d + 1) * (d + 2) // 2), None)
    return dict(size=len(S), spec=spec, tangents=sorted(tang), tang_hist=np.bincount(tang).tolist(),
                Clines_hist=np.bincount(clines).tolist(), hilbert=hf, hilbert_generic=gen,
                hdefect=[g - h for g, h in zip(gen, hf)], min_curve_degree=dmin)

if __name__ == '__main__':
    recs = [json.loads(l) for l in open(sys.argv[1]) if '"S"' in l]
    out = open(sys.argv[2], 'w') if len(sys.argv) > 2 else None
    Pc = {}
    for r in recs:
        q = r['q']; P = Pc.setdefault(q, geo.Plane(q))
        inv = invariants(P, r['S'], r['C'])
        if r.get('conic', True) and q <= 13: inv['max_conic'] = max_conic(P, r['S'])
        r.update(inv)
        line = {k: r[k] for k in r if k != 'S'}
        print(json.dumps(line))
        if out: out.write(json.dumps(r) + '\n')
