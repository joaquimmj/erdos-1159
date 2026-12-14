"""Left kernel over F_2 of the flattening T1 (memo section 4.2): vectors v on S with
sum(v) = 0 and sum over S∩L of v = 0 for every secant L.  Prints support, loads of the support."""
import numpy as np
from collections import Counter
from sets import load, plane

def kernel_f2(rows):
    # rows: list of 0/1 constraint vectors (length s); return basis of {v : <row,v>=0}
    A = np.array(rows, dtype=np.uint8) % 2
    m, s = A.shape; piv = []; r = 0
    for c in range(s):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]; A[[r, i]] = A[[i, r]]
        others = np.nonzero(A[:, c])[0]; others = others[others != r]
        A[others] ^= A[r]
        piv.append(c); r += 1
        if r == m: break
    free = [c for c in range(s) if c not in piv]
    basis = []
    for f in free:
        v = np.zeros(s, dtype=np.uint8); v[f] = 1
        for k, c in enumerate(piv):
            v[c] = A[k, f]
        basis.append(v)
    return basis

for name in ['cap_q9_C4', 'cap_q27_C4', 'q9_unital', 'baer_q9']:
    q, S, lo, C = load(name); P = plane(q); Sset = set(S); idx = {x: i for i, x in enumerate(S)}
    ld = P.loads(S)
    rows = [np.ones(len(S), dtype=np.uint8)]
    for j, L in enumerate(P.lines):
        if ld[j] >= 2:
            v = np.zeros(len(S), dtype=np.uint8)
            for x in L:
                if x in Sset: v[idx[x]] = 1
            rows.append(v)
    B = kernel_f2(rows)
    print(name, 'kernel dim', len(B))
    for v in B:
        sup = [S[i] for i in range(len(S)) if v[i]]
        supset = set(sup)
        prof = Counter((ld[j], sum(1 for x in P.lines[j] if x in supset)) for j in range(P.N) if ld[j] >= 1)
        print('  |supp| =', len(sup), ' (load, |L∩supp|) counts:', sorted(prof.items()))
