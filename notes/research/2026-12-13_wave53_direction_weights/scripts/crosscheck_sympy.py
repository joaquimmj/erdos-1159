"""Independent rank check with sympy (DomainMatrix over GF(p)) for a prime instance and for a GF(9) instance
expanded to GF(3) (unknown u = u0 + u1*alpha, alpha = the element encoded 3)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from sympy.polys.matrices import DomainMatrix
from sympy import GF as sGF
from sets import collect
from weights import Instance


def srank(M, p):
    K = sGF(p)
    dm = DomainMatrix([[K(int(v)) for v in row] for row in M.tolist()], M.shape, K)
    return dm.rank()


def check(F, S, D, model="hom"):
    I = Instance(F, S)
    M = I.build(D, model)
    ok, rk, _ = I.solve(D, model)
    if F.h == 1:
        rA, rAb = srank(M[:, :-1], F.p), srank(M, F.p)
        return ok, rk, (rA, rAb, rA == rAb)
    # expand to GF(3): columns u0, u1 for each unknown
    A, b = M[:, :-1], M[:, -1]
    alpha = 3
    Aa = F.mul[A, alpha]
    nr, nc = A.shape
    E = np.zeros((nr * F.h, 2 * nc + 1), dtype=np.int64)
    for k in range(F.h):
        E[k::F.h, 0:2 * nc:2] = F.dig[A][:, :, k]
        E[k::F.h, 1:2 * nc:2] = F.dig[Aa][:, :, k]
        E[k::F.h, -1] = F.dig[b][:, k]
    rA, rAb = srank(E[:, :-1], 3), srank(E, 3)
    return ok, rk, (rA // 2, rAb, rA == rAb)


if __name__ == "__main__":
    for which, name, Ds in (("primes", "q11_cap4", (4, 5)), ("char3", "PG9_c4", (2, 3))):
        for F, fam, nm, S in collect(which):
            if nm == name:
                for D in Ds:
                    print(name, "D=%d" % D, "C-code (solvable, rank)=", check(F, S, D)[:2], "sympy (rankA, rank[A|b], solvable)=", check(F, S, D)[2], flush=True)
                break
