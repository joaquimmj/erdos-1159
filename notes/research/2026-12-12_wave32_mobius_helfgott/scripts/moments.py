# Factorial moments of conic loads N(g), g in PGL(2,q) \ Borel (memo Prop. 3, Sec. 4).
#  F_k = sum_{g not in Borel} N(g)(N(g)-1)...(N(g)-k+1).
#  Checks the closed forms
#    F_1 = |M| (q-1)^2
#    F_2 = (q-2) * P2,   P2 = ordered pairs of M-entries in distinct rows and columns
#    F_3 = T3 - sum_{phi in Borel} n_phi(n_phi-1)(n_phi-2),  T3 = ordered triples, pairwise distinct rows/cols
#  (sharp 3-transitivity of PGL(2,q)), and compares F_4 (first moment not fixed by line data:
#  four M-entries on one conic through A, B) with row/column-shuffle controls
#  (shuffles keep row and column sums, hence F_1, F_2 exactly).
import sys, numpy as np
from mobius import load_set, random_frame, PGL2

def ff(N, k):
    r = np.ones_like(N, dtype=float)
    for i in range(k):
        r = r * (N - i)
    return r.sum()

def loads_all(M, T, q):
    return M[np.arange(q)[None, :], T[:, :q]].sum(1)

def main(names, frames=2, shuffles=40, seed=3):
    rng = np.random.default_rng(seed); cache = {}
    for name in names:
        q, Gp, S = load_set(name)
        if q not in cache:
            H = PGL2(Gp.F); H.build_index(); cache[q] = (H, H.act())
        H, T = cache[q]
        borel = T[:, q] == q
        for f in range(frames):
            fr = random_frame(Gp, S, rng); M = fr.matrix(S)
            Mf = M[:q, :q]
            N = loads_all(M, T, q); Nn, Nb = N[~borel], N[borel]
            m = Mf.sum(); r = Mf.sum(1); c = Mf.sum(0)
            P2 = m * m - (r ** 2).sum() - (c ** 2).sum() + m
            ents = np.argwhere(Mf)
            # T3 by brute force over entries (m <= ~130)
            X, Y = ents[:, 0], ents[:, 1]
            dx = X[:, None] != X[None, :]; dy = Y[:, None] != Y[None, :]
            ok2 = dx & dy
            T3 = 0
            for i in range(m):
                o = ok2[i]
                sub = ok2[np.ix_(o, o)]
                T3 += sub.sum()
            F = [ff(Nn, k) for k in (1, 2, 3, 4)]
            chk = (F[0] == m * (q - 1) ** 2, F[1] == (q - 2) * P2, F[2] == T3 - ff(Nb, 3))
            sh = []
            for _ in range(shuffles):
                Ms = np.zeros_like(M); Ms[:q, :q] = Mf[rng.permutation(q)][:, rng.permutation(q)]
                sh.append(ff(loads_all(Ms, T, q)[~borel], 4))
            sh = np.array(sh)
            # Poisson reference for F_4 with the same mean
            lam = F[0] / len(Nn)
            print(f'{name} f{f}: q={q} |M|={m} | closed forms F1,F2,F3: {chk} | '
                  f'F4/|G\\B|={F[3]/len(Nn):.3f}  shuffles {sh.mean()/len(Nn):.3f}+-{sh.std()/len(Nn):.3f} '
                  f'(z={(F[3]-sh.mean())/max(sh.std(),1e-9):+.2f}), Poisson lam^4={lam**4:.3f}', flush=True)

if __name__ == '__main__':
    main(sys.argv[1:] or ['q7', 'q11', 'q13', 'q17', 'q19', 'baer9', 'q9_0', 'q9_4', 'q27'])
