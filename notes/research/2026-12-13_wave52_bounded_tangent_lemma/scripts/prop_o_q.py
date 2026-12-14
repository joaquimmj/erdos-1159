"""Prop O on the fixed-characteristic YES families (prime powers q = 2 mod 3):
   S_B (q = 2^r, r odd): three graphs y = c_i x^2, c1+c2+c3 = 0, plus (0:1:0); loads {1,2,3,4,6}.
   S_A (q = p^r, Q = p): {(x,x^Q)} u {(x, nu x^Q)} u {(0:1:0)}, nu not a (Q-1)-th power; loads <= Q+1.
Move the point of maximal tangent degree to the outer Galois point O = (0:0:1) of the smooth Fermat
cubic x^3+y^3+z^3 (q = 2 mod 3: every line through O meets it in exactly one point), delete it,
add the Fermat points, prune to a minimal set, count essential Fermat points.
Usage: python3 prop_o_q.py > ../out/prop_o_q.txt"""
import random
import sys

from gfq import *

rng = random.Random(4242)


def mat_inv(F, B):
    M = [list(B[i]) + [int(i == j) for j in range(3)] for i in range(3)]
    for c in range(3):
        r = next((i for i in range(c, 3) if M[i][c]), None)
        if r is None:
            return None
        M[c], M[r] = M[r], M[c]
        iv = int(F.inv[M[c][c]])
        M[c] = [int(F.mul[x, iv]) for x in M[c]]
        for i in range(3):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [int(F.sub[a, F.mul[f, b]]) for a, b in zip(M[i], M[c])]
    return [row[3:] for row in M]


def SB(F):
    q = F.q
    m, a = F.mul, F.add
    c1, c2 = 1, 2 if q > 2 else 1
    c3 = int(a[c1, c2])
    P = PlaneQ(F)
    S = {(0, 1, 0)}
    for x in range(q):
        x2 = int(m[x, x])
        for c in (c1, c2, c3):
            S.add(P.norm((1, x, int(m[c, x2]))))
    return P, sorted(S)


def SA(F, Q=None):
    q, p = F.q, F.p
    m = F.mul
    Q = Q or p
    powQ1 = set(F.pw(x, Q - 1) for x in range(1, q))
    nu = next(x for x in range(1, q) if x not in powQ1)
    P = PlaneQ(F)
    S = {(0, 1, 0)}
    for x in range(q):
        xq = F.pw(x, Q) if x else 0
        S.add(P.norm((1, x, xq)))
        S.add(P.norm((1, x, int(m[nu, xq]))))
    return P, sorted(S)


def experiment(F, P, T, name):
    q = F.q
    L = P.loads(T)
    C = int(L.max())
    k = {t: int(np.sum(L[P.lines_through(t)] == 1)) for t in T}
    kv = np.array(list(k.values()))
    t0 = max(T, key=lambda t: k[t])
    a, m = F.add, F.mul
    cube = lambda x: int(m[m[x, x], x])
    E = [pt for pt in (P.unindex(i) for i in range(P.N)) if a[a[cube(pt[0]), cube(pt[1])], cube(pt[2])] == 0]
    Es = set(E)
    O = (0, 0, 1)
    while True:
        w1 = [rng.randrange(q) for _ in range(3)]
        w2 = [rng.randrange(q) for _ in range(3)]
        B = [[w1[i], w2[i], t0[i]] for i in range(3)]
        Bi = mat_inv(F, B)
        if Bi is None:
            continue
        gT = P.apply(Bi, T)
        assert gT[T.index(t0)] == O
        S = (set(gT) | Es) - {O}
        L2 = P.loads(sorted(S))
        if L2.min() >= 1:
            break
    ess = sum(1 for e in E if np.any(L2[P.lines_through(e)] == 1))
    Sset = set(S)
    order = list(S)
    rng.shuffle(order)
    for x in order:
        ls = P.lines_through(x)
        if L2[ls].min() >= 2:
            L2[ls] -= 1
            Sset.discard(x)
    kk = [int(np.sum(L2[P.lines_through(e)] == 1)) for e in E if e in Sset]
    kk = [x for x in kk if x > 0]
    ess2 = len(kk)
    print('%-4s q=%4d |T|=%4d cap %d, tangent degrees min %d mean %.1f max %d (%.3f q) | |E|=%d, S\' loads %d..%d, '
          'ess E = %d | minimal |S|=%d, loads %d..%d, ess E = %d (%.3f q), their tangent degrees mean %.2f max %d' % (
              name, q, len(T), C, kv.min(), kv.mean(), kv.max(), kv.max() / q, len(E), P.loads(sorted(S)).min(),
              P.loads(sorted(S)).max(), ess, len(Sset), L2.min(), L2.max(), ess2, ess2 / q, np.mean(kk), max(kk)))
    sys.stdout.flush()


if __name__ == '__main__':
  for (p, r, fam) in [(2, 3, 'SB'), (2, 5, 'SB'), (2, 7, 'SB'), (5, 3, 'SA'), (2, 9, 'SA8'), (11, 3, 'SA')]:
      if p ** r > 1400:
          continue
      F = GF(p, r)
      P, T = SB(F) if fam == 'SB' else (SA(F, 8) if fam == 'SA8' else SA(F))
      experiment(F, P, T, fam)
