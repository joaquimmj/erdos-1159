"""Builders: two-additive-graph sets S_A (q = 3^r), Baer subplane, Hermitian unital, local search (1..C)-sets."""
import numpy as np, random, plane

def S_A(P, Q=3):
    F = P.F; q = P.q
    # nu: not a (Q-1)-th power
    pows = {F.pw(a, Q - 1) for a in range(1, q)}
    nu = next(a for a in range(1, q) if a not in pows)
    S = {P.index((x, F.pw(x, Q), 1)) for x in range(q)} | {P.index((x, int(F.mul[nu, F.pw(x, Q)]), 1)) for x in range(q)}
    S.add(P.index((0, 1, 0)))
    return sorted(S)

def baer(P):
    p = P.F.p
    sub = [v for v in P.pts if all(c < p for c in v)]   # base-p digit 0 only => prime subfield
    return sorted(P.idx[v] for v in sub)

def unital(P):
    F = P.F; m = int(round(P.q ** .5)) + 1
    return sorted(i for i, (a, b, c) in enumerate(P.pts)
                  if F.add[F.add[F.pw(a, m), F.pw(b, m)], F.pw(c, m)] == 0)

def local_search(P, C, seed, steps=400000, target=None):
    rng = random.Random(seed); N = P.N; inc = P.inc.astype(np.int8)
    ptl = P.ptlines
    S = np.zeros(N, dtype=bool)
    for i in rng.sample(range(N), int(1.9 * P.q)): S[i] = True
    x = inc[:, S].sum(1).astype(int)
    def cost_line(v): return (1 if v == 0 else 0) + max(0, v - C)
    cost = sum(cost_line(v) for v in x)
    T0 = 0.6
    for it in range(steps):
        if cost == 0: return sorted(np.nonzero(S)[0].tolist())
        i = rng.randrange(N); d = -1 if S[i] else 1
        delta = 0
        for L in ptl[i]:
            delta += cost_line(x[L] + d) - cost_line(x[L])
        if d == 1: delta += 0.02   # slight pressure to small sets
        temp = T0 * (1 - it / steps) + 0.02
        if delta <= 0 or rng.random() < np.exp(-delta / temp):
            S[i] = not S[i]
            for L in ptl[i]: x[L] += d
            cost += round(delta - (0.02 if d == 1 else 0))
    return None
