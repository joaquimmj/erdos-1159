"""Lift a single-centre witness to many centres: given S (U2 at O) satisfying tier d at O, find large centre sets
C containing O such that S satisfies the k-centre relaxation (all lines through C in [1,4], per-point tier-d
aggregates over the remaining far lines).  Greedy over random orders, then report the largest k found and
whether C contains a triangle (3 non-collinear centres).  Every reported set is re-checked by mc.check."""
import json
import random
import sys
from plane import Plane
from mc import check


def ok_set(P, x, C, d, prof="U2"):
    exact = set()
    for c in C:
        exact.update(P.through[c])
    far = [j for j in range(P.N) if j not in exact]
    return check(P, x, C, prof, d, exact, far)


def grow(P, x, d, O, tries=200, seed=0, prof="U2"):
    rng = random.Random(seed)
    load = [sum(x[i] for i in P.L[j]) for j in range(P.N)]
    good_pt = [i for i in range(P.N) if i != O and all(1 <= load[j] <= 4 for j in P.through[i])]
    best = [O]
    for _ in range(tries):
        order = good_pt[:]
        rng.shuffle(order)
        C = [O]
        for c in order:
            if ok_set(P, x, C + [c], d, prof)[0]:
                C.append(c)
        if len(C) > len(best):
            best = C
    return best, good_pt


if __name__ == "__main__":
    fn, d = sys.argv[1], int(sys.argv[2])
    for line in open(fn):
        r = json.loads(line)
        if "S" not in r:
            continue
        q = r["q"]
        P = Plane(q)
        O = P.idx[(0, 1, 0)]
        x = [0] * P.N
        for i in r["S"]:
            x[i] = 1
        C, good = grow(P, x, d, O)
        ok, info = ok_set(P, x, C, d)
        noncol = any(not any(a in P.L[j] and b in P.L[j] and c in P.L[j] for j in P.through[a])
                     for a in C for b in C for c in C if len({a, b, c}) == 3)
        print(json.dumps({"q": q, "d": d, "src_far_bad": r["info"]["far_bad_loads"], "good_centres": len(good),
                          "k_max_found": len(C), "C": C, "ok": ok, "has_triangle": noncol,
                          "exact_lines": len(set(j for c in C for j in P.through[c])), "info": info}), flush=True)
