"""Direct check of the lift/projection argument of double_defects.md sec.1 (external notes, bf806bc)
on the class-C (1..4)-sets at q = 4 and q = 7 (q = 1 mod 3; no primality is used in that section).
 w(v) = chi(prod_M l_M(v)^(y_M - 1)) on F_q^3 (chi a cubic character, M over the defect lines), w(0) = 0.
 (i)   ||w||^2 = (q-1) z, w has mean zero;
 (ii)  on each tangent L at x: on every coset v + <x> inside the plane of L (v not in <x>) the nonzero values of w coincide
       and there are exactly z_L of them;
 (iii) sum_{x in S} ||P_x w||^2 <= 4 ||w||^2   and   >= sum_{tangents} (q-1) z_L^2 / q.
Usage: python3 -B fourier_check.py > ../out/fourier_check.txt"""
import sys, json, cmath, itertools
import numpy as np
W63 = '/home/user/erdos-1159/notes/research/2026-12-14_wave63_review_conic/scripts'
sys.path.insert(0, W63)
from plane import PG

sets = json.load(open('../out/sets.json'))
om = cmath.exp(2j * cmath.pi / 3)
for q in (4, 7):
    G = PG(q); F = G.F
    # generator and logs
    for g in range(2, q):
        x, seen = 1, []
        for _ in range(q - 1):
            seen.append(x); x = int(F.mul[x, g])
        if len(set(seen)) == q - 1: break
    lg = {a: k for k, a in enumerate(seen)}
    chi3 = np.array([0] + [(lg[a] * 1) % 3 if (q - 1) % 3 == 0 else None for a in range(1, q)])   # exponent of omega; index 0 unused
    V = np.array(list(itertools.product(range(q), repeat=3)))          # all vectors
    vid = {tuple(v): i for i, v in enumerate(V)}
    def lin(u, W):                                                      # linear form u at vectors W
        return F.add[F.add[F.mul[u[0], W[:, 0]], F.mul[u[1], W[:, 1]]], F.mul[u[2], W[:, 2]]]
    ntest = 0; bad = 0; maxratio = 0.0; zs = []
    for S in sets[str(q)]:
        s = len(S)
        if (s - q - 1) % 3: continue
        inS = np.zeros(G.N, bool); inS[S] = True
        load = G.I[:, inS].sum(axis=1)
        defect = np.nonzero((load == 2) | (load == 3))[0]
        expo = np.zeros(len(V), dtype=int); zero = np.zeros(len(V), bool)
        for M in defect:
            val = lin(G.P[M], V)
            zero |= (val == 0)
            expo += (load[M] - 1) * chi3[np.where(val == 0, 1, val)]
        w = np.where(zero, 0, om ** (expo % 3))
        cover = G.I[defect].sum(axis=0); Z = (cover == 0); z = int(Z.sum())
        ok = abs((abs(w) ** 2).sum() - (q - 1) * z) < 1e-9 and abs(w.sum()) < 1e-9 and not (Z & inS).any()
        # translation tables
        tot = 0.0
        for x in S:
            xv = G.P[x]
            mult = np.array([[int(F.mul[lam, c]) for c in xv] for lam in range(q)])           # lam * x
            acc = np.zeros(len(V), complex)
            for lam in range(q):
                W2 = np.stack([F.add[V[:, 0], mult[lam][0]], F.add[V[:, 1], mult[lam][1]], F.add[V[:, 2], mult[lam][2]]], axis=1)
                idx = W2[:, 0] * q * q + W2[:, 1] * q + W2[:, 2]
                acc += w[idx]
            Pw = acc / q
            tot += (abs(Pw) ** 2).sum()
            # (ii) tangents at x
            low = 0.0
            for L in np.nonzero(G.I[:, x] & (load == 1))[0]:
                onplane = (lin(G.P[L], V) == 0)
                zL = int(Z[G.Lpts[L]].sum())
                # cosets: group plane vectors by coset of <x>
                seen = set()
                for i in np.nonzero(onplane)[0]:
                    if i in seen: continue
                    coset = [vid[tuple(int(F.add[V[i][k], mult[lam][k]]) for k in range(3))] for lam in range(q)]
                    seen.update(coset)
                    vals = w[coset]
                    if vid[(0, 0, 0)] in coset:        # the subspace <x> itself: w vanishes there (x is on a defect)
                        ok &= bool((abs(vals) < 1e-9).all()); continue
                    nz = vals[abs(vals) > 1e-9]
                    ok &= (len(nz) == zL) and (len(nz) == 0 or bool((abs(nz - nz[0]) < 1e-9).all()))
                low += (q - 1) * zL * zL / q
            ok &= ((abs(Pw) ** 2).sum() + 1e-9 >= low)
        ok &= tot <= 4 * (q - 1) * z + 1e-9
        ntest += 1; bad += (not ok); zs.append(z)
        if z: maxratio = max(maxratio, tot / (4 * (q - 1) * z))
    print(f"q={q}: class-C sets tested {ntest}, failures {bad}, z range {min(zs)}..{max(zs)}, max of sum_x||P_x w||^2 / (4||w||^2) = {maxratio:.4f}")
