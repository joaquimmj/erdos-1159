"""Independent check of a SAT model: read solver output, verify loads and pencil profile."""
import sys
from plane import Plane

def check(q, model_lits, sigma, a, C=4):
    P = Plane(q)
    S = set(i for i in range(P.N) if (i + 1) in model_lits)
    loads = [len(S.intersection(on)) for on in P.L]
    assert all(1 <= n <= C for n in loads), 'load out of range'
    O = P.point((0, 1, 0))
    assert (O in S) == bool(sigma)
    prof = [0] * C
    for j in P.through[O]:
        prof[loads[j] - 1] += 1
    assert tuple(prof) == tuple(a), (prof, a)
    return S, loads

def read_model(fn):
    lits = set()
    for line in open(fn):
        if line.startswith('v '):
            lits.update(int(t) for t in line.split()[1:] if int(t) > 0)
    return lits
