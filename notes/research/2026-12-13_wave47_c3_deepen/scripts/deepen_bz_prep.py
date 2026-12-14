"""Method 2 (exhaustive), preparation: two disjoint information sets I1, I2 of the hull of the
ternary code of PG(2,9) and the remainder R; writes systematic generator matrices and a basis of
the subcode vanishing on R, for deepen_bz.c.  Usage: python3 deepen_bz_prep.py OUTFILE SEED"""
import sys, numpy as np
import deepen_pg9 as g

def main():
    out, seed = sys.argv[1], int(sys.argv[2])
    H, C, Cp = g.hull()
    if len(sys.argv) > 3 and sys.argv[3] == "C": H = C
    k = H.shape[0]
    rng = np.random.default_rng(seed)
    while True:
        perm = rng.permutation(91)
        R1, piv1 = g.rref(H[:, perm]); I1 = sorted(perm[piv1])
        rest = [c for c in perm if c not in I1]
        R2, piv2 = g.rref(H[:, rest])
        if len(piv2) < k: continue
        I2 = sorted(np.array(rest)[piv2])
        R = sorted(set(range(91)) - set(I1) - set(I2))
        rR = g.rank(H[:, R])
        if rR == len(R): break
    def sysgen(I):
        order = list(I) + [c for c in range(91) if c not in I]
        M, piv = g.rref(H[:, order]); assert piv == list(range(k))
        G = np.zeros((k, 91), dtype=np.int64); G[:, order] = M
        assert np.array_equal(G[:, I], np.eye(k, dtype=np.int64))
        return G
    G1, G2 = sysgen(I1), sysgen(I2)
    # subcode vanishing on R: m H with (m H)|_R = 0
    K = g.nullspace(H[:, R].T)       # m with m H_R = 0
    S = g.rref((K @ H) % 3)[0]
    assert not np.any(S[:, R])
    with open(out, 'w') as f:
        f.write(f'{k} {S.shape[0]}\n')
        f.write(' '.join(map(str, I1)) + '\n' + ' '.join(map(str, I2)) + '\n')
        for G in (G1, G2, S):
            for row in G: f.write(''.join(map(str, row)) + '\n')
    print('I1', len(I1), 'I2', len(I2), 'R', len(R), 'rank H_R', rR, 'dim subcode vanishing on R', S.shape[0])

if __name__ == '__main__':
    main()
