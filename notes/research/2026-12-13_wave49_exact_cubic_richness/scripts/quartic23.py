"""Find and decompose the 32-point quartic on the W16 cap-5 set p = 23, s = 53."""
import sys, json, math
import numpy as np
from curves import *
import witnesses as W
build()
p = 23
S = read_set(W.path(W.W16 + '/PG2_23_cap5_s53_1.txt'), p)
L = loads(S, p); print('s =', len(S), 'loads', L.min(), L.max())
G, cls = stabiliser(S, p)
print('|Stab| =', len(G), 'orders', sorted(Counter(element_order(M, p) for M in G).items()),
      'point classes', sorted(len(v) for v in cls.values()))
pl = Plane(p)
E4 = eval_monos(S, p, 4)
I = np.eye(15, dtype=np.int64)
top, info = run_hyperacc(p, E4, np.ones(len(S), dtype=np.int64), 1, T=400000, seed=11, tau=26, lc=(4, I, S))
print('quartic scan T=400000 good', info.get('good'), 'k95', detect_k95(len(S), 12, info.get('good', 1)))
print('top m*:', [(m, r) for m, r, _ in top[:10]])
res = {}
for m, raw, y in top[:5]:
    d = pl.describe(y, 4, S)
    print(' m*=%d raw=%d |E(F_p)|=%d sing=%d lines=%d coef=%s' % (d['m'], d['raw'], d['nE'], d['sing'], d['lines'], y.tolist()))
best = top[0][2]
json.dump(dict(coef=best.tolist(), m=top[0][0]), open(os.path.join(HERE, '..', 'out', 'quartic23_best.json'), 'w'))

# ---------- decomposition ----------
print('\n--- decomposition ---')
F = best
mons = monomials(4)
print('F =', ' + '.join('%d*x^%dy^%dz^%d' % (c, *m) for c, m in zip(F, mons) if c))
X = S[(E4 @ F) % p == 0]
print('|S cap E| =', len(X))
# invariance under the stabiliser
inv_under = []
for M in G:
    T = form_action(M, p, 4); G2 = T @ F % p
    # proportional?
    k = next(i for i in range(15) if F[i]); lam = G2[k] * pow(int(F[k]), p - 2, p) % p
    inv_under.append(bool(np.all((G2 - lam * F) % p == 0)))
print('F semi-invariant under', sum(inv_under), 'of', len(G), 'stabiliser elements')
Gs = [M for M, f in zip(G, inv_under) if f]
for M in G:
    print('  element order %d  fixes F: %s  M=%s' % (element_order(M, p), inv_under[[proj_key(A, p) for A in G].index(proj_key(M, p))], M.tolist()))
# orbits of Stab(S) on S and on X
def orbit_partition(Y, Gl):
    idx = index_of(Y, p); pos = {int(v): i for i, v in enumerate(idx)}
    par = list(range(len(Y)))
    def f(a):
        while par[a] != a: a = par[a]
        return a
    for M in Gl:
        im = index_of(Y @ M.T % p, p)
        for a in range(len(Y)):
            b = pos.get(int(im[a]))
            if b is not None:
                ra, rb = f(a), f(b)
                if ra != rb: par[ra] = rb
    return Counter(f(a) for a in range(len(Y)))
print('Stab(S)-orbit sizes on S:', sorted(orbit_partition(S, G).values()))
print('Stab(F) cap Stab(S) orbit sizes on S cap E:', sorted(orbit_partition(X, Gs).values()))
# structure: if F(x,y,z) = z^4 + B z^2 + A in suitable coordinates, D = B^2 - 4A
def coef_of(F, a, b, c): return int(F[mons.index((a, b, c))])
odd_z = [F[i] for i, m in enumerate(mons) if m[2] % 2 == 1]
print('only even powers of z:', not any(odd_z))
if not any(odd_z):
    A = {(a, b): coef_of(F, a, b, 0) for a in range(5) for b in range(5) if a + b == 4}
    B = {(a, b): coef_of(F, a, b, 2) for a in range(3) for b in range(3) if a + b == 2}
    c4 = coef_of(F, 0, 0, 4)
    print('F = %d z^4 + B(x,y) z^2 + A(x,y);  B =' % c4, B, ' A =', A)
    # D = B^2 - 4 c4 A as binary quartic, coefficients of x^4..y^4
    Bv = [B[(2, 0)], B[(1, 1)], B[(0, 2)]]
    B2 = [0] * 5
    for i in range(3):
        for j in range(3): B2[i + j] += Bv[i] * Bv[j]
    Av = [A[(4 - k, k)] for k in range(5)]
    D = [(B2[k] - 4 * c4 * Av[k]) % p for k in range(5)]
    print('D(x,y) = B^2 - 4A, coefficients x^4..y^4:', D)
    # roots of D on P^1(F_p)
    rts = [t for t in range(p) if sum(D[k] * pow(t, k, p) for k in range(5)) % p == 0]
    print('roots of D(1,t):', rts, ' D(0,1)=y^4 coeff', D[4])
    # is D a square of a binary quadratic? test all monic-ish quadratics
    sq = None
    for a0 in range(p):
        for a1 in range(p):
            for a2 in range(p):
                Q = [a0, a1, a2]; Q2 = [0] * 5
                for i in range(3):
                    for j in range(3): Q2[i + j] += Q[i] * Q[j]
                if all((Q2[k] - D[k]) % p == 0 for k in range(5)): sq = Q
    print('D a square of a binary quadratic over F_p:', sq)
    # elliptic quotient E': v^2 = D(x,y); count its points over F_p (weighted P(1,1,2))
    def Dval(x, y): return sum(D[k] * pow(x, 4 - k, p) * pow(y, k, p) for k in range(5)) % p
    sqs = Counter(v * v % p for v in range(p))
    nEp = sum(sqs[Dval(1, t)] for t in range(p)) + sqs[Dval(0, 1)]
    print('#E\'(F_p) for v^2 = D(x,y) (affine charts, weighted):', nEp, ' Hasse interval', p + 1 - 2 * math.isqrt(p) - 1, p + 1 + 2 * math.isqrt(p) + 1)
    # points of F: (x:y:z) with z^2 = (v - B)/2 ... count by fibres
    zero_z = [tuple(x) for x in X if x[2] == 0]
    print('points of S cap E on z = 0:', len(zero_z))
    # image of X in P^1 (x:y) and the fibre structure
    imgs = Counter(tuple(norm(np.array([x[0], x[1], 0]), p)[0][:2].tolist()) for x in X if (x[0] or x[1]))
    print('fibres of (x:y) over S cap E: sizes', sorted(Counter(imgs.values()).items()), ' #base points', len(imgs))
    allE = pl.P[(eval_monos(pl.P, p, 4) @ F) % p == 0]
    imgE = Counter(tuple(norm(np.array([x[0], x[1], 0]), p)[0][:2].tolist()) for x in allE if (x[0] or x[1]))
    print('fibres over all of E(F_p): sizes', sorted(Counter(imgE.values()).items()), ' #base points', len(imgE))
    print('fraction of base points of E(F_p) whose full fibre is in S:', sum(1 for k, v in imgE.items() if imgs.get(k, 0) == v), '/', len(imgE))
