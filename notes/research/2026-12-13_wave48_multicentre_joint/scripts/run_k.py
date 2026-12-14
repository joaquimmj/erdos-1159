"""Centre-count ladder: for configuration family `conf` ('arc' or 'line'), tier d, profile prof at O,
solve the k-centre relaxation for k = k0..k1 (CP-SAT, one worker). usage: run_k.py q d conf k0 k1 timeout [prof] [B]"""
import sys
import json
from itertools import combinations
from plane import Plane
from mc import profiles
from mc_cp import solve_cp


def collinear(P, a, b, c):
    return any(a in P.L[j] and b in P.L[j] and c in P.L[j] for j in P.through[a])


def centres_for(P, conf, k):
    q = P.q
    O = P.idx[(0, 1, 0)]
    if conf == "arc":
        seq = [O, P.idx[(0, 0, 1)], P.idx[(1, 0, 0)], P.idx[(1, 1, 1)]]
        cand = list(range(P.N))
        while len(seq) < k:
            for c in cand:
                if c in seq:
                    continue
                if all(not collinear(P, a, b, c) for a, b in combinations(seq, 2)):
                    seq.append(c)
                    break
            else:
                return None
        return seq[:k]
    if conf == "line":  # O and further points of l_inf
        linf = [j for j in P.through[O] if P.idx[(1, 0, 0)] in P.L[j]][0]
        pts = [O, P.idx[(1, 0, 0)]] + [i for i in P.L[linf] if i not in (O, P.idx[(1, 0, 0)])]
        return pts[:k] if k <= len(pts) else None
    if conf == "tri+line":  # triangle O, A, B then further points on the side AB (z-axis... line y=0)
        A, B = P.idx[(0, 0, 1)], P.idx[(1, 0, 0)]
        side = [j for j in P.through[A] if B in P.L[j]][0]
        return ([O, A, B] + [i for i in P.L[side] if i not in (A, B)])[:k]


if __name__ == "__main__":
    q, d, conf, k0, k1, to = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
    prof = sys.argv[7] if len(sys.argv) > 7 else "U2"
    B = len(sys.argv) > 8 and sys.argv[8] == "B"
    P = Plane(q)
    other = [(s, a) for s, a, _, V in profiles(q, 2)] if B else None
    for k in range(k0, k1 + 1):
        C = centres_for(P, conf, k)
        if C is None:
            break
        r = solve_cp(q, C, prof, d, other_prof=other, timeout=to, P=P)
        r["conf"] = conf
        r["prof"] = prof
        r["variantB"] = B
        print(json.dumps(r), flush=True)
