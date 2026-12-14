"""Characteristic-3 control for cubic_gap.md / cubic_joint.md.

Builds the char-3 two-graph  S = {(x, x^3)} u {(x, a x^3 + b)} u {(0:1:0)} u I  (I on the line z=0)
in PG(2,q), q = 3^r, searching (a,b,I) for a (1..4)-set.  Both cuspidal cubics y z^2 = x^3 and
y z^2 = a x^3 + b z^3 then lie (almost) entirely in S, so
  * cubic_joint Theorem 2 (k=2: M <= 2q/3 + o(q)) fails in char 3 (M ~ 2q),
  * cubic_joint Theorem 1 (O(d^2 sqrt q) residual points on any curve) fails (residual on a cubic),
and the failing step is located: every tangent line of y z^2 = x^3 is a flex tangent (Gauss map
inseparable), and split events on the two cubics are correlated through the slope.
Usage: python3 char3.py 9 27 > ../out/char3.txt
"""
import sys
from itertools import product

IRR = {9: [2, 2, 1], 27: [1, 2, 0, 1], 81: [2, 0, 0, 2, 1]}   # monic irreducible over F_3, low degree first


def field(q):
    r = {9: 2, 27: 3, 81: 4}[q]
    poly = IRR[q]
    def to_vec(n):
        return [(n // 3**i) % 3 for i in range(r)]
    def to_int(v):
        return sum(c * 3**i for i, c in enumerate(v))
    add = [[to_int([(x + y) % 3 for x, y in zip(to_vec(a), to_vec(b))]) for b in range(q)] for a in range(q)]
    def pmul(u, v):
        res = [0] * (2 * r - 1)
        for i, x in enumerate(u):
            for j, y in enumerate(v):
                res[i + j] = (res[i + j] + x * y) % 3
        for d in range(2 * r - 2, r - 1, -1):
            c = res[d]
            if c:
                for i in range(r + 1):
                    res[d - r + i] = (res[d - r + i] - c * poly[i]) % 3
        return res[:r]
    mul = [[to_int(pmul(to_vec(a), to_vec(b))) for b in range(q)] for a in range(q)]
    # check field: every nonzero element invertible
    for a in range(1, q):
        assert any(mul[a][b] == 1 for b in range(1, q)), 'not a field'
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    inv = [None] + [next(b for b in range(1, q) if mul[a][b] == 1) for a in range(1, q)]
    return add, mul, neg, inv


def run(q, out):
    add, mul, neg, inv = field(q)
    cube = [mul[mul[x][x]][x] for x in range(q)]
    sq = {mul[x][x] for x in range(1, q)}
    # lines: y = m x + c (index ('a',m,c)), x = c (('v',c)), z = 0 ('inf')
    def solve_count(A, m, c):
        """#x with A x^3 = m x + c, i.e. affine points of the graph y = A x^3 + B shifted."""
        return [x for x in range(q) if cube[x] is not None and mul[A][cube[x]] == add[mul[m][x]][c]]
    found = None
    for a, b in product(range(2, q), range(q)):
        if a == 1:
            continue
        # loads of non-vertical lines y = m x + c from the two graphs
        need_in, need_out = set(), set()
        ok = True
        loads = {}
        for m in range(q):
            for c in range(q):
                n1 = len(solve_count(1, m, c))
                xs2 = solve_count(a, m, add[c][neg[b]])
                n2 = len(xs2)
                # shared points of the graphs on this line
                sh = len(set(solve_count(1, m, c)) & set(xs2))
                L = n1 + n2 - sh
                loads[m, c] = L
                if L == 0:
                    need_in.add(m)
                if L >= 4:
                    need_out.add(m)
                if L > 4:
                    ok = False
        if not ok or need_in & need_out:
            continue
        I = sorted(need_in)
        if len(I) > 3:
            continue
        # verify fully: vertical lines contain (0:1:0); line at infinity has (0:1:0) + I
        Sinf = len(I) + 1
        if not (1 <= Sinf <= 4):
            continue
        good = all(1 <= loads[m, c] + (m in I) <= 4 for m in range(q) for c in range(q))
        # vertical: x=c has (c,c^3),(c,a c^3+b) (maybe equal) + (0:1:0)
        good &= all(2 <= 1 + len({cube[c], add[mul[a][cube[c]]][b]}) <= 4 for c in range(q))
        if good:
            found = (a, b, I, loads)
            break
    if not found:
        out.write(f"q={q}: no two-graph (1..4)-set of this shape found\n")
        return
    a, b, I, loads = found
    s = 2 * q - sum(1 for x in range(q) if cube[x] == add[mul[a][cube[x]]][b]) + 1 + len(I)
    out.write(f"q={q}: (1..4)-set found: a={a}, b={b} (field ints), I={I} on z=0, |S|={s}\n")
    out.write(f"   cubic 1 y z^2 = x^3: all {q} smooth rational points in S (h=0); cubic 2: all {q} smooth points in S\n")
    out.write(f"   M = a1 + a2 = {2*q} vs cubic_joint (2) bound k p/(2k-1) = 2q/3 = {2*q/3:.1f}  -> Theorem 2 fails in char 3\n")
    out.write(f"   residual set off cubic 1 lies on cubic 2: {q - 1} points vs O(d^2 sqrt q) claim -> Theorem 1 fails in char 3\n")
    # flex check: tangent at (x0, x0^3) has slope 3 x0^2 = 0; line y = x0^3 meets the cubic only at x0 (triple root)
    trip = all(len(solve_count(1, 0, c)) == 1 for c in range(q))
    out.write(f"   every horizontal line y=c meets y=x^3 in exactly one point (triple contact): {trip}"
              f" -> every rational centre lies on a flex tangent; 'discard O(1) flex-tangent centres' (cubic_gap §1) fails\n")
    # correlation of split events by slope: P(both split) vs product, over all non-vertical lines
    split1 = {(m, c): len(solve_count(1, m, c)) == 3 for m in range(q) for c in range(q)}
    split2 = {(m, c): len(solve_count(a, m, add[c][neg[b]])) == 3 for m in range(q) for c in range(q)}
    n = q * q
    p1 = sum(split1.values()) / n
    p2 = sum(split2.values()) / n
    p12 = sum(split1[k] and split2[k] for k in split1) / n
    out.write(f"   over all non-vertical lines: P(split1)={p1:.4f}, P(split2)={p2:.4f}, P(both)={p12:.4f},"
              f" product={p1*p2:.4f}, 1/36={1/36:.4f}; a is {'a square' if a in sq else 'a non-square'}\n")


if __name__ == '__main__':
    for q in map(int, sys.argv[1:]):
        run(q, sys.stdout)
