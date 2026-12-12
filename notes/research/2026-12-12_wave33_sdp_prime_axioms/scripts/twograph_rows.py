"""Do the two-graph sets S_q (q = 3^r, r odd) satisfy every Ball row and the Blokhuis row of the
augmented moment LP (moment_lp.py) at s = 2q, for C = 4..8?  Uses the closed-form line type
t = (2q(q-1)/3 + 2, q, 2(q-1), (q-1)(q-3)/3, 0, ..., 0) (twograph_symbolic.py) and the same rows
(fold floors, applicability tests) as the LP, with q in place of p."""
from fractions import Fraction as Fr
from moment_lp import axioms

for r in (3, 5, 7, 9, 11, 13, 15):
    q = 3 ** r; s = 2 * q
    t = {1: 2 * q * (q - 1) // 3 + 2, 2: q, 3: 2 * (q - 1), 4: (q - 1) * (q - 3) // 3}
    assert sum(t.values()) == q * q + q + 1
    out = []
    for C in (4, 5, 6, 7, 8):
        rows = axioms(C, q, s)
        worst = None
        for W, tW in rows:
            size = sum(t.get(j, 0) for j in W)
            m = Fr(size, q + 1) - tW - Fr(1, 2)
            if worst is None or m < worst[0]:
                worst = (m, W, tW)
        out.append(f'C={C}: {len(rows)} rows, min margin ' +
                   (f'{float(worst[0]):+.3f}(q+1) at W={worst[1]}' if worst else 'n/a'))
    print(f'q=3^{r}: Blokhuis margin {s - 1.5*(q+1):+.1f};  ' + ';  '.join(out))
