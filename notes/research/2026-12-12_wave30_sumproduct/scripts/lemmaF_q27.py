"""Lemma F fails in characteristic 3: H = {(x, x^3) : x in GF(27)} is an additive subgroup of AG(2,27)
(|H+H| = |H| = 27) with at most 3 points on every line (x^3 - m x - b has <= 3 roots)."""
from gf import GF
import numpy as np
F = GF(3, 3); q = F.q
H = {(x, int(F.pw(x, 3))) for x in range(q)}
closed = all((int(F.add[a[0], b[0]]), int(F.add[a[1], b[1]])) in H for a in H for b in H)
mx = 0
for m in range(q):
    for b in range(q):
        mx = max(mx, sum(1 for (x, y) in H if y == F.add[F.mul[m, x], b]))
mx = max(mx, 1)  # vertical lines meet H once
print('|H| =', len(H), ' H+H = H:', closed, ' max points of H on a line:', mx)
