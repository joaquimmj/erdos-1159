"""Check Lemma W (memo section 2.2): for a blocking set S of PG(2,p), the dual multiset
W = sum_L (x_L - 1) [L] meets every dual line (= pencil of a point Q) in T (Q not in S) or T + p (Q in S),
T = s - p - 1, and has total weight T(p+1) + p.  Also reports whether the hypotheses of
Blazsik-Heger-Szonyi Thm 2.9 (t <= 3p/8 + 1, |W| <= (t+1)(p+1) + p - 2, weights < p) hold.
Usage (from the repo root): python3 <this> p FILE [FILE ...]   (FILE: lines 'a b c', '#' comments)
With FILE = 'triangle' the projective triangle of PG(2,p) is used.
"""
import sys


def norm(v, p):
    for c in v:
        if c % p:
            inv = pow(c, p - 2, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError


def points(p):
    pts = set()
    for a in range(p):
        for b in range(p):
            pts.add(norm((a, b, 1), p))
        pts.add(norm((a, 1, 0), p))
    pts.add((1, 0, 0))
    return sorted(pts)


def triangle(p):
    sq = {(x * x) % p for x in range(1, p)}
    S = set()
    for t in range(p):
        if t == 0 or (-t) % p in sq:
            S.add(norm((0, 1, t), p)); S.add(norm((t, 0, 1), p)); S.add(norm((1, t, 0), p))
    return S


def main():
    p = int(sys.argv[1])
    P = points(p)
    for f in sys.argv[2:]:
        if f == "triangle":
            S = triangle(p)
        else:
            S = {norm(tuple(int(x) for x in l.split()[:3]), p) for l in open(f) if l.strip() and not l.startswith("#")}
        load = {L: sum(1 for Q in S if sum(a * b for a, b in zip(L, Q)) % p == 0) for L in P}
        assert min(load.values()) >= 1, "not blocking"
        s = len(S); T = s - p - 1
        vals = set()
        for Q in P:
            w = sum(load[L] - 1 for L in P if sum(a * b for a, b in zip(L, Q)) % p == 0)
            vals.add((Q in S, w))
        W = sum(x - 1 for x in load.values())
        hyp = T <= 3 * p / 8 + 1 and W <= (T + 1) * (p + 1) + p - 2 and max(load.values()) - 1 < p
        print(p, f, "s", s, "T", T, "cap", max(load.values()), "dual-line weights", sorted(vals),
              "|W|", W, "T(p+1)+p", T * (p + 1) + p, "BHSz2.9-hyp", hyp)


if __name__ == "__main__":
    main()
