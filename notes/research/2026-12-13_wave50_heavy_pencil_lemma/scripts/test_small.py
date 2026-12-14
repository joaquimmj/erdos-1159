"""A = B = brute force on random sets, q = 4, 5, 7, 8, 9, 27 (field axioms checked too)."""
import numpy as np, itertools
from hpl import Plane, profile_A, profile_B

rng = np.random.default_rng(1)
for q in (4, 5, 7, 8, 9, 27):
    PL = Plane(q); F = PL.F
    # field axioms spot check
    for _ in range(200):
        a, b, c = rng.integers(0, q, 3)
        assert F.mul[a, F.add[b, c]] == F.add[F.mul[a, b], F.mul[a, c]]
        assert F.mul[F.mul[a, b], c] == F.mul[a, F.mul[b, c]]
    assert all(F.mul[x, F.inv[x]] == 1 for x in range(1, q))
    for trial in range(3):
        S = np.sort(rng.choice(PL.N, size=int(2.2 * q), replace=False))
        ld, pA = profile_A(PL, S)
        pA = -np.sort(-pA, 1)
        pB = profile_B(PL, S)
        assert (pA == pB).all(), q
        # brute force for small q
        if q <= 9:
            Sset = set(S.tolist())
            for v in rng.choice(PL.N, 15):
                V = PL.pts[v]
                loads = []
                for L in range(PL.N):
                    if (PL.dot(PL.pts[[L]], V[None])[0, 0]) == 0:
                        loads.append(sum(1 for s in Sset if PL.dot(PL.pts[[L]], PL.pts[[s]])[0, 0] == 0))
                assert sorted(loads, reverse=True) == pA[v].tolist()
    print('q', q, 'ok')
