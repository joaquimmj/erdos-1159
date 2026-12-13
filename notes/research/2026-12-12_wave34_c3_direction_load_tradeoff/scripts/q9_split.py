"""(iii) control at q = 9: the c1 exact shape-B family A = {(x, x^3)} u {(x, -x^3 + x + 3)}, T = {(2), (3)}
(GF(9) encoding of gf.py).  Reports, for the given splitting f = x^3, g = -x^3 + x + 3, the bijective slopes
D_f, D_g, and over all splittings (Gamma_m analysis) the slopes that can be bijective."""
from gf import GF
from splits import analyse
F = GF(9); A, M, N = F.add, F.mul, F.neg
cube = lambda x: M[M[x][x]][x]
f = [cube(x) for x in range(9)]
g = [A[A[N[cube(x)]][x]][3] for x in range(9)]
T = [2, 3]
cols = [[f[x], g[x]] for x in range(9)]
def bij(h):
    out = []
    for m in range(9):
        if len({A[h[x]][N[M[m][x]]] for x in range(9)}) == 9: out.append(m)
    return out
loads = []
for m in range(9):
    for b in range(9):
        loads.append(sum(1 for x in range(9) if A[M[m][x]][b] in cols[x]) + (m in T))
print("q=9 loads hist", {j: loads.count(j) for j in sorted(set(loads))}, "cap", max(loads), "min", min(loads))
print("D_f =", bij(f), " D_g =", bij(g), " D_f n D_g =", sorted(set(bij(f)) & set(bij(g))))
r = analyse(9, cols, T, add=lambda u, v: A[u][v], mul=lambda u, v: M[u][v], neg=lambda u: N[u])
print("over all splittings: candidate slopes", r['cand_slopes'], "max |D_f| =", r['max_Df'], "2-regular slopes", r['two_regular_slopes'])
# brute-force validation of max |D_f| over all 2^9 splittings
best = 0
for s in range(1 << 9):
    h = [cols[x][(s >> x) & 1] for x in range(9)]
    best = max(best, len(bij(h)))
print("brute force max |D_f| over 512 splittings =", best)
