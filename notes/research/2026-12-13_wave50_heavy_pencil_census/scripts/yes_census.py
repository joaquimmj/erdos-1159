"""YES side: two-graph sets at q = 9, 27, 81 (cap 4), 25 (cap 6), 49 (cap 8); checkers A and B; controls."""
import sys, json
import numpy as np
from pg import Field, Plane, checker_A, checker_B
from yes_sets import find
from census import run

out = open(sys.argv[1], 'w')
nc = int(sys.argv[2]) if len(sys.argv) > 2 else 10
rng = np.random.default_rng(51)
for q, cap in [(9, 4), (27, 4), (81, 4), (25, 6), (49, 8)]:
    PL, nu, S = find(q, cap)
    ld, HA = checker_A(PL, S, 9)
    C = int(ld.max())
    rec = run(PL, S, C, 'twograph_q%d_nu%d' % (q, nu), rng, nc)
    vinf = int(PL.index_of([(0, 0, 1)])[0])
    rec['h3_Vinf'] = int(HA[3][vinf]); rec['h4_Vinf'] = int(HA[4][vinf])
    out.write(json.dumps(rec) + '\n'); out.flush()
    print(q, C, rec['s'], 'min_h3', rec['min_h3'], 'min_h4', rec['min_h4'], 'h4(Vinf)', rec['h4_Vinf'],
          'mean_h4', round(rec['mean_h4'], 2), 'R1', rec['R1_min_h4'], 'R2', rec['R2_min_h4'], 'B', rec['B_agree'])
