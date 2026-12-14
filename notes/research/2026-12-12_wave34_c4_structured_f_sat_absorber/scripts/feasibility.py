"""Counting feasibility of the hybrid shape for a fixed f (any q).
z      = number of lines missing graph(f)  (all must be hit by graph(g) u I)
lower  = q(q-1)/cap_f, the moment lower bound for z (Lemma M)
mdeg(P)= number of f-missing lines through a point P off graph(f)
cover  = sum over columns of max_y mdeg(x,y)  +  sum of the C largest mdeg at infinity
slack  = cover - z  (must be >= 0; it bounds the total excess sum_{missing L} (|L n (g u I)| - 1))
avg    = mean mdeg over affine points off graph(f) (z(q+1)/(#points off graph) up to the infinity part)
usage: python3 feasibility.py C q1 q2 ...   (prints one row per (q, f))"""
import sys
from fixedf import field, plane, make_f


def row(F, name, C, fseed=1):
    q = F.q
    f = make_f(F, name, fseed)
    L = plane(F)
    G = set(x * q + f[x] for x in range(q))
    loads = [sum(1 for i in ln if i in G) for ln in L]
    cap = max(loads)
    miss = [ln for ln, a in zip(L, loads) if a == 0]
    z = len(miss)
    md = [0] * (q * q + q + 1)
    for ln in miss:
        for i in ln:
            md[i] += 1
    colmax = sum(max(md[x * q + y] for y in range(q) if x * q + y not in G) for x in range(q))
    infb = sum(sorted(md[q * q:], reverse=True)[:C])
    off = [md[i] for i in range(q * q) if i not in G]
    hist2 = sum(1 for a in loads if a == 2)
    return dict(q=q, f=name, cap=cap, z=z, lower=round(q * (q - 1) / cap, 1), n2=hist2,
                avg=round(sum(off) / len(off), 2), colmax=colmax, inf=infb, slack=colmax + infb - z)


if __name__ == "__main__":
    C = int(sys.argv[1])
    for a in sys.argv[2:]:
        q = int(a)
        F = field(q)
        names = ["sq", "inv", "cube", "D3", "D5", "rand3", "rand4", "rand5"]
        if F.r == 1:
            names += ["pow%d" % d for d in (3, 4, 5, 6) if (q - 1) % d == 0][:1]
        for n in names:
            try:
                print(row(F, n, C))
            except AssertionError:
                print({"q": q, "f": n, "note": "no random f of that cap found"})
