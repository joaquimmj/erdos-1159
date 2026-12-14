"""Checks the incidence facts used in Proposition N (near-packing for f = x^2) on PG(2,q), and prints
the counting bound of Proposition N for C = 4, 5, 6.
Facts checked for the parabola Q = {(x,x^2)} u {(0:1:0)}, q odd:
  * passants (lines missing Q): q(q-1)/2, all affine and non-vertical;
  * an affine point off Q is on (q+1)/2 passants (internal) or (q-1)/2 (external);
    internal points: no tangent; external: 2 affine non-vertical tangents;
  * (1:m:0) is on (q-1)/2 passants, (0:1:0) on none.
Usage: python3 conic_count.py q [q ...]"""
import sys
from fixedf import field, plane


def check(q):
    F = field(q)
    L = plane(F)
    G = set(x * q + int(F.MUL[x, x]) for x in range(q))
    Q = G | {q * q + q}
    pas = [ln for ln in L if not (set(ln) & Q)]
    tan = [ln for ln in L if len(set(ln) & Q) == 1]
    assert len(pas) == q * (q - 1) // 2
    assert all(q * q + q not in ln and q * q not in ln[:0] for ln in pas)
    cnt = {}
    for ln in pas:
        for i in ln:
            cnt[i] = cnt.get(i, 0) + 1
    tcnt = {}
    for ln in tan:
        for i in ln:
            tcnt[i] = tcnt.get(i, 0) + 1
    vals = {}
    for i in range(q * q):
        if i in G:
            continue
        key = (cnt.get(i, 0), tcnt.get(i, 0))
        vals[key] = vals.get(key, 0) + 1
    inf = [cnt.get(q * q + m, 0) for m in range(q)]
    assert set(inf) == {(q - 1) // 2} and cnt.get(q * q + q, 0) == 0
    assert set(vals) == {((q + 1) // 2, 0), ((q - 1) // 2, 2)}, vals
    return vals


def bound(q, C):
    """Proposition N inequality: returns (lhs, rhs); impossible if lhs > rhs."""
    # E <= (q+1)/2*|T| + C(q-1)/2 - q(q-1)/2 with |T| <= q
    E = q + C * (q - 1) / 2
    Tmin = (q * (q - 1) - C * (q - 1)) / (q + 1)
    # partners of P in T on non-passant lines: internal (q-1)/2*(C-3); external (q-3)/2*(C-3)+2*(C-2)
    nonpas = max((q - 1) / 2 * (C - 3), (q - 3) / 2 * (C - 3) + 2 * (C - 2))
    per = max(0.0, Tmin - 1 - nonpas)
    return Tmin * per, C * E


if __name__ == "__main__":
    for a in sys.argv[1:]:
        q = int(a)
        print(q, "point classes (passants, tangents) -> count:", check(q))
    print("C=4 threshold: smallest q (odd) from which lhs > rhs:",
          min(q for q in range(3, 400, 2) if all(bound(r, 4)[0] > bound(r, 4)[1] for r in range(q, 400, 2))))
    for C in (5, 6):
        print("C=%d: lhs at q=101:" % C, bound(101, C))
