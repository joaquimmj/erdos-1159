"""Numerical check of the rounding lemma (Lemma R of the memo) at small primes.

W = an H-invariant (1..C0)-set (H = H_{s,t}^{(e)}, CP-SAT); S = W plus k random points, minus some
points of W, keeping 1 <= loads <= C.  For S we compute the average defect
eta = 1 - E_h |S cap hS| / |S|, the multiplicity m(P) = #{h : P in hS}, the rounded set
A = {P : m(P) > C|H|/(C+1)}, and check: A is H-invariant, max load of A <= C, the number of lines missed
by A <= C(C+1) eta N, |S \\ A| <= (C+1) eta |S|, |A \\ S| <= (C+1) eta |S| / C.
Usage: python3 rounding_test.py p s t e C0 C k_add k_del seed"""
import sys
import numpy as np
from ff import Field
from torus_window import solve
from torus_orbits import TorusOrbits

p, s, t, e, C0, C, kadd, kdel, seed = map(int, sys.argv[1:10])
rng = np.random.default_rng(seed)
F = Field(p)
# all points (normalised) and all lines, prime field so plain modular arithmetic
pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
P = np.array(pts)
N = len(pts)
idx = {pt: i for i, pt in enumerate(pts)}
inc = (P @ P.T) % p == 0          # lines have the same normal forms; inc[l, P] : P on line l
assert inc.sum(axis=1).min() == p + 1


def norm(v):
    v = [c % p for c in v]
    for c in reversed(v):
        if c:
            inv = pow(c, p - 2, p)
            return tuple(cc * inv % p for cc in v)


# group elements h_a = diag(a^s, a^t, 1), a in D_e
H = []
for k in range(0, F.n, e):
    a = int(F.exp[k])
    H.append(np.array([idx[norm((pow(a, s, p) * x, pow(a, t, p) * y, z))] for (x, y, z) in pts]))
Hn = len(H)

T, rows, ngen, osize, name, sol = solve(F, s, t, e, C0, 60)
assert sol is not None, name
TO = TorusOrbits(F, s, t, e)
# orbit id of every point
oid = np.array([int(TO.id_affine(np.array([x]), np.array([y]))[0]) if z == 1 else int(TO.id_inf(np.array([x]))[0]) if (x, y, z) != (1, 0, 0) else TO.v100 for (x, y, z) in pts])
W = sol[oid].astype(bool)
loads = inc.astype(int) @ W.astype(int)
print(f"p={p} H=H_({s},{t})^({e}) |H|={Hn} |W|={W.sum()} W loads in [{loads.min()},{loads.max()}]")

S = W.copy()
out = np.flatnonzero(~S)
rng.shuffle(out)
added = 0
for P_ in out:
    if added >= kadd:
        break
    S[P_] = True
    if (inc.astype(int) @ S.astype(int)).max() > C:
        S[P_] = False
    else:
        added += 1
ins = np.flatnonzero(W)
rng.shuffle(ins)
deleted = 0
for P_ in ins:
    if deleted >= kdel:
        break
    S[P_] = False
    if (inc.astype(int) @ S.astype(int)).min() < 1:
        S[P_] = True
    else:
        deleted += 1
L = inc.astype(int) @ S.astype(int)
assert L.min() >= 1 and L.max() <= C
nS = S.sum()
m = np.zeros(N, dtype=int)
inter = 0
for h in H:
    hS = np.zeros(N, bool)
    hS[h[S]] = True
    m += hS
    inter += (hS & S).sum()
eta = 1 - inter / (Hn * nS)
A = m * (C + 1) > C * Hn
LA = inc.astype(int) @ A.astype(int)
missed = int((LA == 0).sum())
inv_ok = all(np.array_equal(A[h], A) for h in H)
print(f"S: added {added}, deleted {deleted}, |S|={nS}, loads in [{L.min()},{L.max()}], eta={eta:.4f}")
print(f"A: H-invariant={inv_ok} |A|={A.sum()} max load={LA.max()} (<= C={C}: {LA.max() <= C}) missed lines={missed} "
      f"bound C(C+1)eta N={C*(C+1)*eta*N:.1f} ; |S-A|={(S & ~A).sum()} bound={(C+1)*eta*nS:.1f} ; "
      f"|A-S|={(A & ~S).sum()} bound={(C+1)*eta*nS/C:.1f} ; A==W: {np.array_equal(A, W)}")
