"""Fixed-characteristic constructions and their verified line-load spectra.

A(p,r,e): q = p^r, Q = p^e, e | r, e < r, Q >= 3.
   S = {(x, x^Q)} u {(x, nu x^Q)} u {(0:1:0)},  nu not a (Q-1)-th power.
   Claim: blocking, |S| = 2q, all loads in [1, Q+1].
B(r): q = 2^r, r >= 2.  c1, c2 distinct nonzero, c3 = c1 + c2.
   S = U_i {(x, c_i x^2)} u {(0:1:0)}.  Claim: blocking, |S| = 3q - 1, loads in [1, 6].
U(p): Hermitian unital x^{p+1}+y^{p+1}+z^{p+1} = 0 in PG(2,p^2): type (1, p+1).
Baer(p): PG(2,p) inside PG(2,p^2): type (1, p+1).
Run: python3 constructions.py  (prints one line per (construction, q))."""
import sys, time
import numpy as np
from gf import GF, summary


def split_proj(F, pts):
    aff, inf, vert = [], [], False
    for (x, y, z) in pts:
        if z:
            iz = F.INV[z]
            aff.append((int(F.MUL[x, iz]), int(F.MUL[y, iz])))
        elif x:
            inf.append(int(F.MUL[y, F.INV[x]]))
        else:
            vert = True
    return aff, inf, vert


def constrA(F, e):
    Q = F.p ** e
    fr = F.powvec(Q)
    sub = set(F.EXP[np.arange(0, F.q - 1, Q - 1)].tolist())  # (Q-1)th powers
    nu = next(a for a in range(1, F.q) if a not in sub)
    aff = [(x, int(fr[x])) for x in range(F.q)] + [(x, int(F.MUL[nu, fr[x]])) for x in range(F.q)]
    return aff, (), True


def constrB(F):
    c1, c2 = 1, F.gen
    c3 = int(F.ADD[c1, c2])
    sq = F.powvec(2)
    aff = [(x, int(F.MUL[c, sq[x]])) for c in (c1, c2, c3) for x in range(F.q)]
    return aff, (), True


def all_proj_points(F):
    q = F.q
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, m, 0) for m in range(q)] + [(0, 1, 0)]
    return pts


def constrU(F):
    p = int(round(F.q ** 0.5))
    e = F.powvec(p + 1)
    pts = [P for P in all_proj_points(F) if F.ADD[F.ADD[e[P[0]], e[P[1]]], e[P[2]]] == 0]
    return split_proj(F, pts)


def constrBaer(F):
    p = int(round(F.q ** 0.5))
    sub = [a for a in range(F.q) if F.pow(a, p) == a]
    pts = [P for P in all_proj_points(F) if all(c in sub for c in P)]
    return split_proj(F, pts)


if __name__ == "__main__":
    jobs = []
    for (p, r) in [(3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (5, 2), (5, 3), (5, 4), (7, 2), (7, 3), (11, 2), (13, 2)]:
        jobs.append(("A", p, r, 1))
    for (p, r, e) in [(2, 4, 2), (2, 6, 2), (2, 8, 2), (2, 6, 3), (3, 4, 2), (3, 6, 2), (3, 6, 3)]:
        jobs.append(("A", p, r, e))
    for r in [2, 3, 4, 5, 6, 7, 8, 9]:
        jobs.append(("B", 2, r, None))
    for p in [2, 3, 5, 7]:
        jobs.append(("U", p, 2, None))
        jobs.append(("Baer", p, 2, None))
    cache = {}
    for (kind, p, r, e) in jobs:
        t = time.time()
        F = cache.get((p, r)) or GF(p, r)
        cache = {(p, r): F}
        if kind == "A":
            aff, inf, vert = constrA(F, e)
            claim = f"cap<={p**e+1}, |S|=2q={2*F.q}"
        elif kind == "B":
            aff, inf, vert = constrB(F)
            claim = f"cap<=6, |S|=3q-1={3*F.q-1}"
        elif kind == "U":
            aff, inf, vert = constrU(F)
            claim = f"type (1,{p+1}), |S|={p**3+1}"
        else:
            aff, inf, vert = constrBaer(F)
            claim = f"type (1,{p+1}), |S|={p*p+p+1}"
        s = summary(F, aff, inf, vert)
        tag = f"{kind}(e={e})" if e else kind
        print(f"{tag:8s} q={F.q:4d} (p={p},r={r})  size={s['size']:5d} minload={s['min']} maxload={s['max']}  hist={s['hist']}  [{claim}]  {time.time()-t:.1f}s", flush=True)
