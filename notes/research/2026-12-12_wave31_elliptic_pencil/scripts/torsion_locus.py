"""Check: on the Hesse pencil with origin O = (1,-1,0) (a common flex), the union over smooth members
of the 2-torsion points (minus base points) equals the non-base rational points of the quintic
Q = G*(grad F . O) - F*(grad G . O) lying on smooth members, and print how many lines it misses.
Usage: python3 torsion_locus.py p"""
import sys
from pencil import Field, Plane, Pencil, Group, hesse_pair

p = int(sys.argv[1])
F = Field(p)
pl = Plane(F)
Fc, Gc = hesse_pair(F)
pen = Pencil(pl, Fc, Gc)
O = pl.idx[pl.norm((1, p - 1, 0))]
assert pen.t[O] == -1
base = sorted(int(b) for b in pen.base)
tors, quint = set(), set()
for tt in range(p + 1):
    if not pen.smooth[tt]:
        continue
    pts = [int(i) for i in pen.members[tt]]
    G = Group(pl, pen.member_cubic(tt), pts + base, origin=O)
    for X in pts:
        if G.add(X, X) == O:
            tors.add(X)
        v = pl.pts[X]
        val = F.sub(F.M[Gc(v)][pl.dot(Fc.grad(v), pl.pts[O])], F.M[Fc(v)][pl.dot(Gc.grad(v), pl.pts[O])])
        if val == 0:
            quint.add(X)
miss = sum(1 for L in pl.line_pts if not any(int(i) in tors for i in L))
mx = max(sum(1 for i in L if int(i) in tors) for L in pl.line_pts)
print({"p": p, "2-torsion pts": len(tors), "quintic pts": len(quint), "equal": tors == quint,
       "lines missed": miss, "lines": pl.n, "max load": mx})
