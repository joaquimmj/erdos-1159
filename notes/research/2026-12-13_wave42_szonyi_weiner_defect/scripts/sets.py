"""Set builders: S_A(q) (two additive graphs, q = 3^r), Baer subplane, Hermitian unital, and a
simulated-annealing search for (1..C)-sets of a prescribed size (adapted from the wave-39 helper)."""
import random
import numpy as np


def S_A(P, Q=3):
    """{(x, x^Q)} u {(x, nu x^Q)} u {(0,1,0)}, nu not a (Q-1)-th power; |S| = 2q."""
    F, q = P.F, P.q
    pows = {F.pw(a, Q - 1) for a in range(1, q)}
    nu = next(a for a in range(1, q) if a not in pows)
    S = {P.index((x, F.pw(x, Q), 1)) for x in range(q)}
    S |= {P.index((x, int(F.mul[nu, F.pw(x, Q)]), 1)) for x in range(q)}
    S.add(P.index((0, 1, 0)))
    return sorted(S)


def baer(P):
    p = P.F.p
    return sorted(P.idx[v] for v in P.pts if all(c < p for c in v))


def unital(P):
    F = P.F; m = int(round(P.q ** .5)) + 1
    return sorted(i for i, (a, b, c) in enumerate(P.pts)
                  if F.add[F.add[F.pw(a, m), F.pw(b, m)], F.pw(c, m)] == 0)


def anneal(P, C, size, seed, steps=300000):
    """Swap moves at fixed |S| = size; cost = #empty lines + sum of overloads. Returns set or None."""
    rng = random.Random(seed)
    N = P.N; ptl = P.ptlines
    S = np.zeros(N, dtype=bool)
    S[rng.sample(range(N), size)] = True
    x = P.inc[:, S].sum(1).astype(int)
    cl = lambda v: (1 if v == 0 else 0) + max(0, v - C)
    cost = int(sum(cl(v) for v in x))
    ins = list(np.nonzero(S)[0]); outs = list(np.nonzero(~S)[0])
    pos_in = {v: i for i, v in enumerate(ins)}; pos_out = {v: i for i, v in enumerate(outs)}
    T0 = 0.8
    for it in range(steps):
        if cost == 0:
            return sorted(int(v) for v in ins)
        a = ins[rng.randrange(len(ins))]; b = outs[rng.randrange(len(outs))]
        La, Lb = set(ptl[a].tolist()), set(ptl[b].tolist())
        delta = 0
        for L in La - Lb:
            delta += cl(x[L] - 1) - cl(x[L])
        for L in Lb - La:
            delta += cl(x[L] + 1) - cl(x[L])
        temp = T0 * (1 - it / steps) + 0.05
        if delta <= 0 or rng.random() < np.exp(-delta / temp):
            for L in La - Lb: x[L] -= 1
            for L in Lb - La: x[L] += 1
            cost += delta
            ia, ib = pos_in.pop(a), pos_out.pop(b)
            ins[ia] = b; pos_in[b] = ia; outs[ib] = a; pos_out[a] = ib
    return None
