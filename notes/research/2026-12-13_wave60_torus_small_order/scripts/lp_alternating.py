"""Alternating one-sided pattern: m_1 = mu, m_2 = mu^2, m_j <= (1+eta)mu^j (j odd), m_j >= (1-eta)mu^j (j even),
3 <= j <= J.  For each C report the least J for which it is infeasible on [1, C] (with the margin eta), and
whether dropping the upper bound on the top odd moment J-1 (resp. the lower bound on M_J) keeps it infeasible.
Numerical LP scan (grid step 2e-3), as lp_patterns.py."""
import numpy as np
from lp_patterns import margin

if __name__ == '__main__':
    print("C   least J (alternating)  margin   without upper M_{J-1}   without lower M_J")
    for C in range(4, 15):
        grid = np.arange(1.0, C + 1e-9, 2e-3 if C <= 9 else 4e-3)
        for J in range(4, 11, 2):
            pat = [(j, '<' if j % 2 else '>') for j in range(3, J + 1)]
            mg = margin(C, pat, grid)
            if mg is not None:
                no_up = margin(C, [x for x in pat if x[0] != J - 1], grid)
                no_lo = margin(C, [x for x in pat if x[0] != J], grid)
                print(f"{C:<4d}{J:<23d}{mg:<9}{str(no_up):<24s}{no_lo}", flush=True)
                break
