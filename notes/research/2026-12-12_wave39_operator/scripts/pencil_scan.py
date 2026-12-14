"""Numerical scan: hypergeometric-pencil (1,4) witnesses at s+- for several q (C=4)."""
import sys, json, time
import numpy as np, sympy as sp
from typealg import TypeAlgebra
from pencil_witness import witness_m
K = 4
for q in [int(x) for x in sys.argv[1:]]:
    t0 = time.time()
    A = TypeAlgebra(q, K); A.structure()
    disc = (K * q + K + 1) ** 2 / 4 - K * (q * q + q + 1)
    out = {'q': q}
    for name, r0 in (('s-', (K * q + K + 1) / 2 - disc ** 0.5), ('s+', (K * q + K + 1) / 2 + disc ** 0.5)):
        m, aux = witness_m(A, q, K, r0)
        mv = np.array([float(m[t]) for t in A.T])
        S = A.sym_left(mv); S = (S + S.T) / 2
        ev = np.linalg.eigvalsh(S)
        out[name] = {'s': round(r0, 4), 'min_eig/max_eig': float(ev.min() / ev.max()), 'min_entry': float(mv.min()), 't0': round(float(aux[3]), 4)}
    out['sec'] = round(time.time() - t0, 1)
    print(json.dumps(out), flush=True)
