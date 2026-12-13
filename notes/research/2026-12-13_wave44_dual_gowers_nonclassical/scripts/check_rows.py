"""Check: for the two-graph set at q = 3^r (r odd), every row m != 0 of the affine dual load is
h(m,b) = 1 + 3*[Tr(beta_m b) = 0], beta_m = s^e with s the square among {m,-m}, e = -3(q+1)/4 mod q-1
(up to the overlap correction at b = 0 from the common point (0,0)); row m = 0 is constant 2 (b != 0)."""
import sys
import numpy as np
sys.dont_write_bytecode = True
from gf import GF, loads, twograph

for r in (3, 5):
    F = GF(3, r)
    q = F.q
    A, I = twograph(F)
    _, cls = loads(F, A, I)
    e = (-3 * (q + 1) // 4) % (q - 1)
    sq = set(F.mul[a, a] for a in range(1, q))
    bad = 0
    for m in range(1, q):
        s = m if m in sq else F.neg[m]
        beta = F.pw(s, e)
        for b in range(1, q):  # b = 0: line through the common point (0,0)
            pred = 1 + 3 * (F.tr[F.mul[beta, b]] == 0)
            bad += int(cls[m, b] != pred)
    row0 = set(cls[0, 1:].tolist())
    print(f'q={q}: e={e}, mismatches (m != 0, b != 0) = {bad}; row m=0 loads (b != 0) = {row0}; '
          f'b=0 column loads = {sorted(set(cls[1:, 0].tolist()))}')
