"""Solution complex of (1..C)-sets.

F = family of (1..C)-sets (convex in the Boolean lattice).  K_C = union of the
cubes [A,B] with A,B in F ~ order complex of F ~ nerve of the up-sets of the
minimal elements (N_min: faces = families of minimal elements whose union has
cap <= C) ~ nerve of the down-sets of the maximal elements (N_max: faces =
families of maximal elements whose intersection is blocking).
We build the smaller nerve, compute chi and F_r-Betti numbers, and check the
Smith/orbit congruence for the translation group.
"""
import sys, itertools, numpy as np
from run_enum import get

def masks_of_lines(L):
    return [sum(1 << x for x in l) for l in L]

def popcount(x):
    return bin(x).count("1")

def cap(S, LM):
    return max(popcount(S & l) for l in LM)

def blocking(S, LM):
    return all(S & l for l in LM)

def minimal_maximal(Fs, LM, n):
    Fset = set(Fs)
    mins = [S for S in Fs if not any((S >> x) & 1 and (S & ~(1 << x)) in Fset for x in range(n))]
    maxs = [S for S in Fs if not any(not (S >> x) & 1 and (S | (1 << x)) in Fset for x in range(n))]
    return mins, maxs

def nerve_faces(V, ok, maxdim=None, limit=3_000_000):
    """faces of the nerve on vertex list V; ok(acc, v) -> new acc or None. acc starts per vertex."""
    faces = []
    nV = len(V)
    def rec(face, acc, start):
        faces.append(tuple(face))
        if len(faces) > limit:
            raise RuntimeError("too many faces")
        if maxdim is not None and len(face) > maxdim:
            return
        for j in range(start, nV):
            a2 = ok(acc, V[j])
            if a2 is not None:
                face.append(j); rec(face, a2, j + 1); face.pop()
    for i in range(nV):
        rec([i], V[i], i + 1)
    return faces

def rank_mod(rows, r):
    """rank over F_r of a sparse matrix given as list of dict{col:val}."""
    piv = {}
    rank = 0
    for row in rows:
        row = {c: v % r for c, v in row.items() if v % r}
        while row:
            c = max(row)
            if c in piv:
                prow = piv[c]
                f = row[c] * pow(prow[c], -1, r) % r
                for cc, vv in prow.items():
                    nv = (row.get(cc, 0) - f * vv) % r
                    if nv: row[cc] = nv
                    else: row.pop(cc, None)
            else:
                piv[c] = row; rank += 1; break
    return rank

def betti(faces, r):
    bydim = {}
    for f in faces:
        bydim.setdefault(len(f) - 1, []).append(f)
    index = {d: {f: i for i, f in enumerate(fs)} for d, fs in bydim.items()}
    D = max(bydim)
    ranks = {}
    for d in range(1, D + 1):
        rows = []
        for f in bydim[d]:
            row = {}
            for k in range(len(f)):
                g = f[:k] + f[k + 1:]
                row[index[d - 1][g]] = (-1) ** k
            rows.append(row)
        ranks[d] = rank_mod(rows, r)
    b = []
    for d in range(D + 1):
        b.append(len(bydim[d]) - ranks.get(d, 0) - ranks.get(d + 1, 0))
    return b

def analyse(kind, q, C, primes=(2, 3, 5, 7), do_betti=True):
    F, P, L, tr, S = get(kind, q, C)
    n = len(P); LM = masks_of_lines(L)
    Fs = [int(x) for x in S]
    print(f"== {kind}(2,{q}) C={C}: |F|={len(Fs)}  (p={F.p})")
    if not Fs:
        return
    mins, maxs = minimal_maximal(Fs, LM, n)
    print(f"   minimal elements {len(mins)}, maximal elements {len(maxs)}")
    # translation (x,y)->(x+1,y): free on F iff no invariant set
    perm = tr(1)
    def act(Smask):
        return sum(1 << perm[x] for x in range(n) if (Smask >> x) & 1)
    fixed = sum(1 for Sm in Fs if act(Sm) == Sm)
    print(f"   sets fixed by the translation of order p: {fixed}")
    if len(mins) <= len(maxs):
        ok = lambda acc, v: (acc | v) if cap(acc | v, LM) <= C else None
        V, name = mins, "N_min"
    else:
        ok = lambda acc, v: (acc & v) if blocking(acc & v, LM) else None
        V, name = maxs, "N_max"
    try:
        faces = nerve_faces(V, ok)
    except RuntimeError:
        print("   nerve too large; skipped"); return
    fv = {}
    for f in faces: fv[len(f) - 1] = fv.get(len(f) - 1, 0) + 1
    chi = sum((-1) ** d * c for d, c in fv.items())
    print(f"   {name}: f-vector {[fv[d] for d in sorted(fv)]}, chi = {chi}, chi mod p^2 = {chi % (F.p**2)}")
    if do_betti and len(faces) <= 400000:
        for r in primes:
            print(f"   Betti over F_{r}: {betti(faces, r)}")
    return chi

if __name__ == "__main__":
    kind, q, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    analyse(kind, q, C)
