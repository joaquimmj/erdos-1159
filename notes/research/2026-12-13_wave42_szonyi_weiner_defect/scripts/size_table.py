"""Arithmetic consequences of the ternary-codeword structure for (1..4)-sets in PG(2,3^h).

For |S| = 2q + u the moments fix F = t2 + t3 = (6q + 5u - 4 - u^2)/2.  The mod-3 defect vector has weight F and is
a combination of c lines (dual), c = ceil(F/(q+1)) when Szonyi-Weiner Thm 4.3 applies (q = 3^h, h >= 4, F below
(floor(sqrt q)+1)(q+1-floor(sqrt q))).  Supports of c-line combinations over F_3 with c <= 3:
c=0: 0; c=1: q+1; c=2: 2q, 2q+1; c=3: 3q-2, 3q (triangle), 3q, 3q+1 (concurrent).
The moment window: sizes s for which some integer t3 in [0,F] gives t1,t2,t4 >= 0.
"""
import json, math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'data' / 'size_table.json'


def tvec(q, s, t3):
    N = q * q + q + 1
    F2 = 6 * q + 5 * (s - 2 * q) - 4 - (s - 2 * q) ** 2
    if F2 % 2:
        return None
    F = F2 // 2
    t2 = F - t3
    # sum x t = s(q+1), sum t = N:  t1 + 2t2 + 3t3 + 4t4 = s(q+1); t1 + t2 + t3 + t4 = N
    # => 3 t4 = s(q+1) - N - t2 - 2 t3
    a = s * (q + 1) - N - t2 - 2 * t3
    if a % 3:
        return None
    t4 = a // 3
    t1 = N - t2 - t3 - t4
    if min(t1, t2, t3, t4) < 0:
        return None
    return (t1, t2, t3, t4)


def window(q):
    out = []
    for s in range(1, 4 * q + 2):
        u = s - 2 * q
        F2 = 6 * q + 5 * u - 4 - u * u
        if F2 < 0 or F2 % 2:
            continue
        F = F2 // 2
        if any(tvec(q, s, t3) for t3 in range(0, F + 1)):
            out.append((s, u, F))
    return out


def allowed_supports(q):
    return {0: 0, q + 1: 1, 2 * q: 2, 2 * q + 1: 2, 3 * q - 2: 3, 3 * q: 3, 3 * q + 1: 3}


def main():
    res = []
    for h in range(2, 13):
        q = 3 ** h
        W = window(q)
        sq = math.isqrt(q)
        thr = (sq + 1) * (q + 1 - sq)
        sw_applies = (h >= 4)          # Thm 4.3: q > 27, h > 2
        allowed = allowed_supports(q)
        keep = [(s, u, F) for (s, u, F) in W if F in allowed]
        below_thr = all(F < thr for (_, _, F) in W)
        rec = dict(q=q, h=h, window=[W[0][0], W[-1][0]], n_window=len(W),
                   kept=[(s, u, F, allowed[F]) for (s, u, F) in keep], n_kept=len(keep),
                   sw_threshold=thr, max_F=max(F for _, _, F in W), all_F_below_threshold=below_thr,
                   theorem_applies=sw_applies and below_thr)
        res.append(rec)
        print(f"q={q:7d} window s in [{W[0][0]},{W[-1][0]}] ({len(W)} sizes)  allowed: "
              f"{[(s, u) for s, u, F in keep]}  maxF={rec['max_F']} thr={thr} applies={rec['theorem_applies']}")
    json.dump(res, open(OUT, 'w'), indent=1)


if __name__ == '__main__':
    main()
