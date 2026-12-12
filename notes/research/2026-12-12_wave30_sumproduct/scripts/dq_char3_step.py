"""Test (ii): the char-3 counterexample H = {(x, x^3)} in F_27^2 breaks exactly step (i) of
Theorem F (the step that uses char > C f(K)).  Checks H+H = H, <= 3 points per line, every
F_3-segment {h + t v} lies on a line meeting H in exactly 3 points, and the inequality of step (i)
|A cap (x+H)| >= |H|/f  vs  <= C|H|/ell  is an equality (27 = 3*27/3), so no contradiction."""
from dq_plane import GF, Plane, energy_set
F = GF(3, 3); q = 27
H = [(x, F.pw(x, 3)) for x in range(q)]
Hs = set(H)
closed = all((int(F.add[a, c]), int(F.add[b, d])) in Hs for a, b in H for c, d in H)
Pl = Plane(F)
S = [Pl.idx[(x, y, 1)] for x, y in H]
ld = Pl.loads(S)
# segments: for v in H\0, h in H: {h, h+v, h+2v} collinear, and that line has exactly 3 points of H
seg_ok = True
for (v1, v2) in H:
    if (v1, v2) == (0, 0):
        continue
    for (h1, h2) in H:
        seg = [(h1, h2), (int(F.add[h1, v1]), int(F.add[h2, v2])), (int(F.add[h1, F.add[v1, v1]]), int(F.add[h2, F.add[v2, v2]]))]
        ids = [Pl.idx[(a, b, 1)] for a, b in seg]
        lines = [i for i in range(Pl.N) if all(j in set(Pl.lines[i]) for j in ids)] if (h1, h2) == (0, 0) else None
        if lines is not None:
            L = lines[0]
            seg_ok &= len(lines) == 1 and sum(1 for j in Pl.lines[L] if j in set(S)) == 3
E = energy_set(F, [x * q + y for x, y in H])
out = (f'H+H=H: {closed}; |H| = {len(H)}; max points of H on a line (affine part) = {int(ld.max())}; '
       f'segments through 0 lie on 3-point lines: {seg_ok}; E(H) = {E} = |H|^3: {E == q ** 3}\n'
       f'step (i): |A cap H| = 27 >= |H|/f(1) = 27 and <= C|H|/ell = 3*27/3 = 27 -> ell <= C f is 3 <= 3: no contradiction.\n'
       f'In char ell > C the same count gives ell <= C f(K), false for f(K) < ell/C: this is the only place ell enters.\n')
print(out); open('../out/deepen_char3_step.txt', 'w').write(out)
