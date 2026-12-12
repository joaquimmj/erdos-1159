"""Range [min, max] of the number of clean off-S points (types (u1,0,0,u4)) over the level-1 LP polytope
(E0)-(E2) + minimality + case row, for the open (k,s,t4) at s = p+1 (mod 3). Also the LP range of the max over lines
of cube directions is not linear; we report the per-line average  sum_clean x u_w / t_w  against (p+2f_w)/3.
usage: python3 clean_lp.py p"""
import sys, os, json
import numpy as np
from scipy.optimize import linprog
p = int(sys.argv[1]); sys.argv = [sys.argv[0], str(p)]
HERE = os.path.dirname(os.path.abspath(__file__)); fn = os.path.join(HERE, 'tstar_lp.py')
g = {'__file__': fn}; exec(compile(open(fn).read().split('t0 = time.time()')[0], fn, 'exec'), g)
for k, s, t4s in g['open_cases']:
    if (s - p - 1) % 3: continue
    lo, hi = [], []
    for t4 in t4s:
        t = g['tvec'](s, t4); A = g['stypes'](s, k); B = g['otypes'](s); V = [(1, a) for a in A] + [(0, b) for b in B]
        Aeq = np.array([g['rows_of'](i, v) for i, v in V], float).T; beq = np.array(g['rhs'](s, t), float)
        krow = np.array([[-(1 if (i and v[3] == k) else 0) for i, v in V]], float)
        c = np.array([1.0 if (not i and v[1] == 0 and v[2] == 0) else 0.0 for i, v in V])
        a = linprog(c, A_ub=krow, b_ub=[-1], A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
        b = linprog(-c, A_ub=krow, b_ub=[-1], A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
        lo.append(round(a.fun, 2)); hi.append(round(-b.fun, 2))
    print(json.dumps(dict(p=p, k=k, s=s, D_range=[t[1]+t[2] for t in [g['tvec'](s, x) for x in (t4s[0], t4s[-1])]], clean_min=min(lo), clean_max=max(hi), lines=p*p+p+1)), flush=True)
