"""Method 3 preparation (exhaustive, frame-normalised): all words of weight 12..WMAX of the ternary
code C of PG(2,9) (or of its hull) up to PGL(3,9) x F_3^*.  A word of weight >= 12 has a frame
(4 points, no 3 collinear) in its support (deepen.md, Lemma B.2); PGL(3,9) is sharply transitive
on ordered frames, so we may assume F0=(1,0,0), F1=(0,1,0), F2=(0,0,1), F3=(1,1,1) lie in the
support.  I1 (info set) contains F0, F3; I2 (disjoint info set) contains F1, F2; R = the rest.
Usage: python3 deepen_bz2_prep.py OUTFILE SEED [C|hull]"""
import sys, numpy as np
import deepen_pg9 as g

def main():
    out, seed = sys.argv[1], int(sys.argv[2]); which = sys.argv[3] if len(sys.argv) > 3 else 'C'
    H, C, Cp = g.hull()
    Gm = C if which == 'C' else H
    k = Gm.shape[0]
    F = [g.PIDX[p] for p in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]]
    rng = np.random.default_rng(seed)
    while True:
        rest = [c for c in rng.permutation(91) if c not in F]
        o1 = [F[0], F[3]] + rest
        R1, piv1 = g.rref(Gm[:, o1]); I1 = [o1[i] for i in piv1]
        if F[0] not in I1 or F[3] not in I1: continue
        o2 = [F[1], F[2]] + [c for c in rest if c not in I1]
        R2, piv2 = g.rref(Gm[:, o2])
        if len(piv2) < k: continue
        I2 = [o2[i] for i in piv2]
        if F[1] not in I2 or F[2] not in I2: continue
        R = sorted(set(range(91)) - set(I1) - set(I2))
        if g.rank(Gm[:, R]) == len(R): break
    def sysgen(I):
        order = list(I) + [c for c in range(91) if c not in I]
        M, piv = g.rref(Gm[:, order]); assert piv == list(range(k))
        G = np.zeros((k, 91), dtype=np.int64); G[:, order] = M
        assert np.array_equal(G[:, I], np.eye(k, dtype=np.int64))
        return G
    G1, G2 = sysgen(I1), sysgen(I2)
    K = g.nullspace(Gm[:, R].T); S = g.rref((K @ Gm) % 3)[0]; assert not np.any(S[:, R])
    # forced message positions: row indices inside I1 / I2
    f1 = [I1.index(F[0]), I1.index(F[3])]; f2 = [I2.index(F[1]), I2.index(F[2])]
    with open(out, 'w') as f:
        f.write(f'{k} {S.shape[0]}\n')
        f.write(' '.join(map(str, I1)) + '\n' + ' '.join(map(str, I2)) + '\n')
        f.write(' '.join(map(str, f1 + f2)) + '\n')
        f.write(' '.join(map(str, F)) + '\n')
        for G in (G1, G2, S):
            for row in G: f.write(''.join(map(str, row)) + '\n')
    print(which, 'k', k, 'I1', len(I1), 'I2', len(I2), 'R', len(R), 'dim subcode vanishing on R', S.shape[0])

if __name__ == '__main__':
    main()
