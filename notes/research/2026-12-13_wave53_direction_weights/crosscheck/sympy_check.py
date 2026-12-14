"""sympy rank check of the F_p-expanded system for two instances (prime field and GF(9))."""
from sympy.polys.matrices import DomainMatrix
from sympy import GF as sGF
import numpy as np
from cc import build, solve_modp
from load import load
from run_cc import SETS


def ranks(A, b, p):
    K = sGF(p)
    dA = DomainMatrix([[K(int(v)) for v in row] for row in A.tolist()], A.shape, K)
    Ab = np.concatenate([A, b[:, None]], axis=1)
    dAb = DomainMatrix([[K(int(v)) for v in row] for row in Ab.tolist()], Ab.shape, K)
    return dA.rank(), dAb.rank()


for name, D, model in (("hesse_p13_C5", 7, "sep"), ("hesse_p13_C5", 8, "sep"), ("PG9_c4", 2, "hom"), ("PG9_c4", 3, "hom")):
    path, p, r, kind, cap = SETS[name]
    (mod, F, S, c), = load(path, p, r, kind, cap)
    A, b, _ = build(F, S, D, model)
    ok, rk, _ = solve_modp(A, b, p)
    print(name, model, "D=%d" % D, "own: solvable=%s rank=%d" % (ok, rk), "sympy rank A, [A|b] =", ranks(A, b, p))
