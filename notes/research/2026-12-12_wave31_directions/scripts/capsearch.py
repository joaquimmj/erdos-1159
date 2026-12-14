"""Simple local search for (1..C)-sets (blocking sets with cap C) in PG(2,q).
Usage: python3 capsearch.py q C seed [fixed-points-file]
Writes the set (point indices) to stdout as one line.  Optional 'fixed' points
are forced into S (used to test completions of a prescribed graph)."""
import random, sys
from plane import Plane


def search(P, C, seed, fixed=(), iters=400000):
    rnd = random.Random(seed)
    N, lines, ptl = P.N, P.lines, P.pt_lines
    fixed = set(fixed)
    inS = [False] * N
    load = [0] * len(lines)

    def cost_line(x):
        return 3 if x == 0 else max(0, x - C)

    def toggle(i):
        d = -1 if inS[i] else 1
        inS[i] = not inS[i]
        for j in ptl[i]:
            load[j] += d

    def delta(i):
        d = -1 if inS[i] else 1
        return sum(cost_line(load[j] + d) - cost_line(load[j]) for j in ptl[i])

    for i in fixed:
        toggle(i)
    for i in range(N):
        if not inS[i] and rnd.random() < 2.2 / P.q:
            toggle(i)
    cost = sum(cost_line(x) for x in load)
    free = [i for i in range(N) if i not in fixed]
    tabu = {}
    for it in range(iters):
        if cost == 0:
            return [i for i in range(N) if inS[i]]
        bad = [j for j in range(len(lines)) if cost_line(load[j])]
        j = rnd.choice(bad)
        cand = [i for i in lines[j] if i not in fixed and tabu.get(i, -1) < it]
        if load[j] == 0:
            cand = [i for i in cand if not inS[i]]
        else:
            cand = [i for i in cand if inS[i]]
        if not cand:
            continue
        best = min(cand, key=lambda i: (delta(i), rnd.random()))
        dl = delta(best)
        if dl <= 0 or rnd.random() < 0.15:
            cost += dl
            toggle(best)
            tabu[best] = it + rnd.randint(2, 8)
    return None


if __name__ == '__main__':
    q, C, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    P = Plane(q)
    fixed = []
    if len(sys.argv) > 4:
        fixed = [int(x) for x in open(sys.argv[4]).read().split()]
    S = search(P, C, seed, fixed)
    if S is None:
        print("FAIL")
    else:
        l = P.loads(S)
        assert min(l) >= 1 and max(l) <= C
        print(' '.join(map(str, S)))
