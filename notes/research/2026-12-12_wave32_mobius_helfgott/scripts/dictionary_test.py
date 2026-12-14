# Tests of the exact dictionary (Prop. 1 and Prop. 2 of memo.md).
#  (1) every line L not through A, B gives a perspectivity phi_L of P^1, phi_L is Moebius,
#      phi_L fixes infinity (= O), and L -> phi_L is a bijection onto Stab(inf) = Borel;
#  (2) |L cap S| = sum_{x != inf} M(x, phi_L(x)) + [L cap AB in S];
#  (3) for g not fixing inf, {A x cap B g(x)} is a conic through A and B
#      (checked: 5-point conic fit holds for all its points), and N(g) = |S cap conic_g|.
import sys, numpy as np
from mobius import load_set, random_frame, PGL2

def conic_through(G, pts):
    """check that the given points lie on one conic: rank of the 6-monomial matrix <= 5"""
    F = G.F; q = G.q
    rows = []
    for p in pts:
        x, y, z = (int(c) for c in G.P[p])
        rows.append([F.mul[x, x], F.mul[y, y], F.mul[z, z], F.mul[x, y], F.mul[x, z], F.mul[y, z]])
    # rank over GF(q) by elimination
    R = [list(r) for r in rows]; rank = 0; ncol = 6
    for c in range(ncol):
        piv = next((i for i in range(rank, len(R)) if R[i][c]), None)
        if piv is None:
            continue
        R[rank], R[piv] = R[piv], R[rank]
        iv = F.inv[R[rank][c]]; R[rank] = [int(F.mul[iv, v]) for v in R[rank]]
        for i in range(len(R)):
            if i != rank and R[i][c]:
                f = R[i][c]
                R[i] = [int(F.add[R[i][k], F.neg[F.mul[f, R[rank][k]]]]) for k in range(ncol)]
        rank += 1
    return rank

def main(names, seed=1):
    rng = np.random.default_rng(seed)
    for name in names:
        q, G, S = load_set(name)
        loads = G.loads(S)
        fr = random_frame(G, S, rng)
        M = fr.matrix(S)
        H = PGL2(G.F); H.build_index(); T = H.act()
        inf = q
        borel = np.nonzero(T[:, inf] == inf)[0]
        # (1)+(2)
        seen = set(); ok_load = 0; nlines = 0
        inS = np.zeros(G.N, bool); inS[S] = True
        for L in range(G.N):
            if G.I[L, fr.A] or G.I[L, fr.B]:
                continue
            nlines += 1
            # perspectivity: x -> B (A x cap L) cap l0
            phi = np.zeros(q + 1, int)
            for s in range(q + 1):
                P = G.meet(fr.lA[s], L) if s != q else G.meet(fr.AB, L)
                if s == q:
                    phi[s] = q; continue
                lBP = G.join(fr.B, P); Y = G.meet(lBP, fr.l0)
                phi[s] = int(np.nonzero(fr.pts == Y)[0][0])
            g = np.nonzero((T == phi).all(1))[0]
            assert len(g) == 1, 'perspectivity is not Moebius'
            g = int(g[0]); assert g in set(borel.tolist())
            seen.add(g)
            val = M[np.arange(q), phi[:q]].sum() + inS[G.meet(L, fr.AB)]
            ok_load += (val == loads[L])
        assert len(seen) == nlines == len(borel) == q * (q - 1)
        # (3) conics
        nb = np.nonzero(T[:, inf] != inf)[0]
        sample = rng.choice(nb, min(60, len(nb)), replace=False)
        ranks = []; okN = 0
        for g in sample:
            pts = []
            for s in range(q + 1):
                t = T[g, s]
                if s == q:
                    pts.append(fr.B)           # A inf = AB, B g(inf): meet = B
                elif t == q:
                    pts.append(fr.A)
                else:
                    pts.append(fr.X[s, t])
            ranks.append(conic_through(G, pts))
            Ng = sum(M[s, T[g, s]] for s in range(q) if T[g, s] != q)
            okN += (Ng == inS[pts].sum())
        nondeg = all(r == 5 for r in ranks)
        print(f'{name}: q={q} |S|={len(S)} cap={loads.max()} min={loads.min()} | lines off A,B: {nlines} '
              f'= |Borel| = q(q-1): True | load identity holds on {ok_load}/{nlines} | '
              f'row sums in [{M[:q].sum(1).min()},{M[:q].sum(1).max()}] | '
              f'60 sampled g outside Borel: conic (rank 5) {nondeg}, N(g)=|S cap conic| {okN}/60')

if __name__ == '__main__':
    main(sys.argv[1:] or ['q7', 'q11', 'q13', 'baer9', 'q27'])
