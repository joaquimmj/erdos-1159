"""Min-conflicts / tabu search for (1..C)-sets of PG(2,q).  Usage: python3 search.py q C seconds seed"""
import sys, time, random, json
import numpy as np
from ff import Plane


def search(PL, C, secs, seed):
    rng = random.Random(seed)
    n, q = PL.n, PL.q
    inc = [list(map(int, r)) for r in PL.inc]
    pinc = [[] for _ in range(n)]
    for l, r in enumerate(inc):
        for P in r:
            pinc[P].append(l)
    N0 = int((C + 1) / 2 * q)
    S = [False] * n
    for P in rng.sample(range(n), N0):
        S[P] = True
    load = [sum(S[P] for P in r) for r in inc]
    def lcost(k):
        return (1 if k == 0 else 0) + max(0, k - C)
    cost = sum(lcost(k) for k in load)
    tabu = [0] * n
    it = 0
    t0 = time.time()
    best = cost
    while cost > 0 and time.time() - t0 < secs:
        it += 1
        bad = [l for l in range(n) if load[l] == 0 or load[l] > C] if it % 1 == 0 else None
        l = rng.choice(bad)
        add = load[l] == 0
        bestd, cands = None, []
        for P in inc[l]:
            if S[P] == add:
                continue
            if tabu[P] > it and rng.random() > 0.02:
                continue
            d = 0
            for m in pinc[P]:
                k = load[m]
                d += lcost(k + (1 if add else -1)) - lcost(k)
            if bestd is None or d < bestd:
                bestd, cands = d, [P]
            elif d == bestd:
                cands.append(P)
        if not cands:
            continue
        P = rng.choice(cands)
        S[P] = add
        for m in pinc[P]:
            load[m] += 1 if add else -1
        cost += bestd
        tabu[P] = it + 5 + rng.randrange(5)
        best = min(best, cost)
    return [i for i in range(n) if S[i]], cost, it


if __name__ == "__main__":
    q, C, secs, seed = map(int, sys.argv[1:5])
    PL = Plane(q)
    S, cost, it = search(PL, C, secs, seed)
    L = PL.loads(np.array([i in set(S) for i in range(PL.n)]))
    print(q, C, "cost", cost, "iters", it, "N", len(S), "loads", L.min(), L.max())
    if cost == 0:
        with open(f"../data/set_q{q}_C{C}_s{seed}.json", "w") as f:
            json.dump({"q": q, "C": C, "points": S}, f)
