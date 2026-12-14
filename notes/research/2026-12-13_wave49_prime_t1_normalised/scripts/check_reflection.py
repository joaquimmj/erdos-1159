"""Check which witnesses have a dual load symmetric under z -> -z on G (homology diag(1,-1,1), centre V_inf),
the source of the +1 in N3 (W44 Prop 2). usage: python3 check_reflection.py"""
import numpy as np
from gowers_engine import dual_load
from identify_groups import witnesses, read
for p, path, K in witnesses():
    h = dual_load(np.array(sorted(read(path, p))), p)
    i = (-np.arange(p)) % p
    print(p, 'h(-z) == h(z):', bool((h[i][:, i] == h).all()))
