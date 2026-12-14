"""YES probe: subset-sum images of the Boolean cube, S = {sum_{i in I} v_i : I subset [d]} in AG(2,p),
optionally plus points at infinity.  Hill-climb on (v_1..v_d) for min cost = #empty lines + sum excess over C.
Usage: python3 cube.py p d C seconds seed
"""
import sys, time, itertools
import numpy as np
from ff import Plane


def image(p, V):
    d = len(V)
    S = {(0, 0)}
    for v in V:
        S |= {((x + v[0]) % p, (y + v[1]) % p) for (x, y) in S}
    return S


def run(p, d, C, secs, seed):
    PL = Plane(p)
    rng = np.random.default_rng(seed)
    I = PL.Imat.astype(np.int32)
    def cost_of(V, with_inf):
        S = image(p, V)
        b = np.zeros(PL.n, dtype=np.int32)
        for (x, y) in S:
            b[PL.pidx[(x, y, 1)]] = 1
        L = I @ b
        if with_inf:
            # add at infinity a greedy set of points to block lines missed only... keep simple: add whole
            # set of infinite points that make line at infinity and other lines fine is not done here
            pass
        c = int(np.sum(L == 0) + np.sum(np.maximum(L - C, 0)))
        return c, len(S), int(L.max()), int(np.sum(L == 0))
    V = [tuple(int(t) for t in rng.integers(0, p, 2)) for _ in range(d)]
    cur = cost_of(V, False)
    best = (cur, list(V))
    t0 = time.time()
    it = 0
    while time.time() - t0 < secs:
        it += 1
        W = list(V)
        i = int(rng.integers(d))
        W[i] = tuple(int(t) for t in rng.integers(0, p, 2))
        c = cost_of(W, False)
        if c[0] <= cur[0] or rng.random() < 0.01:
            V, cur = W, c
            if c[0] < best[0][0]:
                best = (c, list(W))
    return best, it


if __name__ == "__main__":
    p, d, C, secs, seed = map(int, sys.argv[1:6])
    (c, V), it = run(p, d, C, secs, seed)
    print(f"p={p} d={d} C={C}: best cost={c[0]} |S|={c[1]} maxload={c[2]} empty_lines={c[3]} iters={it} V={V}")
