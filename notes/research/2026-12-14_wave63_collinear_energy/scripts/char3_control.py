"""Char-3 control: U = {(x, x^3, 1) : x in F_27} in PG(2,27) (the additive graph of the external notes,
section 5 of grid_dispersion).  Builds GF(27) = F_3[t]/(t^3 - t - 1), checks U is an exact STS(27)
under the 3-point lines, and reports the same incidence statistics as incstats.py (CS, Vinh, dual
density) together with the closure rate n*kappa.  Output ../out/char3_control.txt"""
import itertools, math
import numpy as np
from incstats import closure

q = 27
E = list(itertools.product(range(3), repeat=3))       # a0 + a1 t + a2 t^2
idx = {e: i for i, e in enumerate(E)}
def add(a, b): return tuple((x+y) % 3 for x, y in zip(a, b))
def neg(a): return tuple((-x) % 3 for x in a)
def mul(a, b):
    c = [0]*5
    for i in range(3):
        for j in range(3): c[i+j] += a[i]*b[j]
    for k in (4, 3):                                    # t^3 = t + 1
        c[k-2] += c[k]; c[k-3] += c[k]; c[k] = 0
    return tuple(x % 3 for x in c[:3])
ADD = np.array([[idx[add(a, b)] for b in E] for a in E]); MUL = np.array([[idx[mul(a, b)] for b in E] for a in E])
NEG = np.array([idx[neg(a)] for a in E]); ZERO, ONE = idx[(0, 0, 0)], idx[(1, 0, 0)]
INV = {a: b for a in range(q) for b in range(q) if MUL[a, b] == ONE}
def sub(a, b): return ADD[a, NEG[b]]
# points of PG(2,27) normalised like the prime case
pts = [(a, b, ONE) for a in range(q) for b in range(q)] + [(a, ONE, ZERO) for a in range(q)] + [(ONE, ZERO, ZERO)]
def canon(v):
    x, y, z = v
    if z != ZERO: i = INV[z]; return (MUL[x, i], MUL[y, i], ONE)
    if y != ZERO: i = INV[y]; return (MUL[x, i], ONE, ZERO)
    return (ONE, ZERO, ZERO)
def cross(u, v):
    return (sub(MUL[u[1], v[2]], MUL[u[2], v[1]]), sub(MUL[u[2], v[0]], MUL[u[0], v[2]]), sub(MUL[u[0], v[1]], MUL[u[1], v[0]]))
def dot(L, P): return ADD[ADD[MUL[L[0], P[0]], MUL[L[1], P[1]]], MUL[L[2], P[2]]]
cube = lambda x: MUL[MUL[x, x], x]
U = [(x, cube(x), ONE) for x in range(q)]
n = len(U); N = q*q + q + 1
lines = {}
for i in range(n):
    for j in range(i+1, n):
        lines.setdefault(canon(cross(U[i], U[j])), set()).update((i, j))
L3 = [sorted(s) for s in lines.values() if len(s) == 3]
assert all(len(s) == 3 for s in lines.values()) and len(L3) == n*(n-1)//6
op = -np.ones((n, n), dtype=np.int64)
for a, b, c in L3:
    op[a, b] = op[b, a] = c; op[a, c] = op[c, a] = b; op[b, c] = op[c, b] = a
m3 = len(L3); I = 3*m3
cs = I/(n*math.sqrt(m3) + m3); vinh = abs(I - n*m3*(q+1)/N)/math.sqrt(q*n*m3)
Uset = set(U)
k = []
Lv = [canon(cross(U[a], U[b])) for a, b, c in L3]
for P in pts:
    if P in Uset: continue
    k.append(sum(1 for L in Lv if dot(L, P) == ZERO))
k = np.array(k, float); lam = k.mean()
R3 = (k*(k-1)*(k-2)).sum()/(len(k)*lam**3)
tot, G = closure(op)
out = (f"q=27 U=(x,x^3): n={n} L3={m3} D=0 CS={cs:.3f} Vinh={vinh:.3f} dual_density={m3/N:.4f} "
       f"lam={lam:.3f} R3={R3:.3f} kmax={int(k.max())} tot={tot} G={G} n_kappa={n*G/tot:.3f} G/n^4={G/n**4:.4f}")
print(out); open('../out/char3_control.txt', 'w').write(out + '\n')
