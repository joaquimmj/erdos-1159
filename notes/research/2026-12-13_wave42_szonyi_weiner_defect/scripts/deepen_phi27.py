"""Is the characteristic-3 analogue of Szonyi-Weiner Example 4.7 (concurrent dual lines, multiplicities
given by an F_3-linear functional phi) a codeword of the ternary code spanned by the pencils of PG(2,q)?
v_L = phi(b) on y=b, -phi(a) on x=a, -phi(c) on y-x=c (centres (1,0,0),(0,1,0),(1,1,0)), 0 elsewhere.
Rank test over F_3.  Usage: python3 deepen_phi27.py q  -> prints line-sum set and membership."""
import sys
import numpy as np
import pg


def rank3(M):
    M = M.copy() % 3; r = 0; R, C = M.shape
    for c in range(C):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        i = r + piv[0]; M[[r, i]] = M[[i, r]]
        if M[r, c] == 2: M[r] = (2 * M[r]) % 3
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % 3
        r += 1
        if r == R: break
    return r


if __name__ == '__main__':
    q = int(sys.argv[1]); P = pg.PG2(q); F = P.F
    phi = lambda a: a % 3                       # first base-3 digit: F_3-linear, nonzero
    v = np.zeros(P.N, dtype=np.int64)
    for b in range(q):
        v[P.index((0, 1, int(F.neg[b])))] = phi(b) % 3                    # y = b
        v[P.index((1, 0, int(F.neg[b])))] = (-phi(b)) % 3                 # x = b
        v[P.index((int(F.neg[1]), 1, int(F.neg[b])))] = (-phi(b)) % 3     # -x + y - b = 0
    A = P.inc.astype(np.int64)                  # A[line, point]; column j = pencil of point j (on lines)
    sums = (A.T @ v) % 3
    print('weight', int((v != 0).sum()), 'point sums mod 3:', sorted(set(sums.tolist())))
    r0 = rank3(A); r1 = rank3(np.concatenate([A, v[:, None]], axis=1))
    print('rank A =', r0, ' rank [A|v] =', r1, ' -> v in code' if r0 == r1 else ' -> v NOT in code')
