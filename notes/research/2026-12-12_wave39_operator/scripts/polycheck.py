"""Check that the structure constants of the type algebra are polynomials in q (degree <= 6):
fit on q in FIT, test on q in TEST."""
import numpy as np, json
from fractions import Fraction
from typealg import TypeAlgebra
FIT = [7, 8, 9, 11, 13, 16, 17]; TEST = [19, 23, 25]
C = 4
P = {}
for q in FIT + TEST:
    A = TypeAlgebra(q, C); A.structure(); P[q] = A.p
    T = A.T
R = len(T)
nz = sorted({(i, j, k) for q in P for (i, j, k) in zip(*np.nonzero(P[q]))})
V = np.vander(np.array(FIT, float), 7, increasing=True)
bad = 0; maxdeg = 0
for (i, j, k) in nz:
    y = np.array([P[q][i, j, k] for q in FIT])
    c = np.linalg.solve(V, y)
    for q in TEST:
        pred = sum(c[d] * q ** d for d in range(7))
        if abs(pred - P[q][i, j, k]) > 1e-6 * max(1, abs(P[q][i, j, k])): bad += 1
    deg = max([d for d in range(7) if abs(c[d]) > 1e-6] + [0]); maxdeg = max(maxdeg, deg)
print(json.dumps({'nonzero_structure_constants': len(nz), 'test_failures': bad, 'max_degree_seen': maxdeg}))
