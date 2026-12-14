"""Exact Farkas certificates for the (k,s,t4) that the Cor T* / Lemma T cut removes in tstar_lp.py.
Certificate: y (free, one per equation row), mu_k >= 0 (case row), mu_w >= 0 (cut rows) with, for every type column c,
  y.c_eq - mu_k [S-type with v4=k] + mu_w inc_w(c) >= 0   and   y.beq - mu_k + mu_w bnd_w < 0.
Then no x >= 0 satisfies Aeq x = beq, sum_{v4=k} x >= 1, inc_w.x <= bnd_w. Checked in exact rationals.
usage: python3 tstar_cert.py p k s t4"""
import sys, json
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
p, k, s, t4 = map(int, sys.argv[1:5])
sys.argv = [sys.argv[0], str(p)]
import importlib.util
spec = importlib.util.spec_from_file_location('tl', __file__.replace('tstar_cert.py', 'tstar_lp.py'))
src = open(spec.origin).read().split('t0 = time.time()')[0]   # reuse definitions only
g = {'__file__': spec.origin}; exec(compile(src, spec.origin, 'exec'), g)
t = g['tvec'](s, t4); A = g['stypes'](s, k); B = g['otypes'](s); V = [(1, a) for a in A] + [(0, b) for b in B]
Ceq = [g['rows_of'](i, v) for i, v in V]; beq = g['rhs'](s, t)
W = g['ws_for'](s); ws = [w for w in W if any(g['inc'](v).get(w, 0) for i, v in V if not i)]
bnd = {w: ((p + 2*W[w])//3) * t[w-1] for w in ws}
kcol = [1 if (i and v[3] == k) else 0 for i, v in V]
inc = {w: [0 if i else g['inc'](v).get(w, 0) for i, v in V] for w in ws}
m = len(beq); nv = m + 1 + len(ws)
# variables z = (y, mu_k, mu_w); constraints: -(col . z) <= 0 ; normalisation  obj <= -1 ; minimise obj
Aub = [[-c for c in Ceq[j]] + [kcol[j]] + [-inc[w][j] for w in ws] for j in range(len(V))]
obj = list(beq) + [-1] + [bnd[w] for w in ws]
Aub.append(obj); bub = [0]*len(V) + [-1]
bounds = [(None, None)]*m + [(0, None)]*(1+len(ws))
r = linprog(np.zeros(nv), A_ub=np.array(Aub, float), b_ub=bub, bounds=bounds, method='highs')
assert r.status == 0, r.message
import sympy as sp
x = r.x; act = [j for j in range(len(V)) if abs(np.dot(Aub[j], x)) < 1e-7]
free = list(range(m)) + [m+i for i in range(1+len(ws)) if x[m+i] > 1e-10]
rows = [[Aub[j][c] for c in free] for j in act] + [[obj[c] for c in free]]
M = sp.Matrix(rows); rh = sp.Matrix([0]*len(act) + [-1])
sol, params = M.gauss_jordan_solve(rh)
if params.shape[0]:
    # choose parameters to match the float solution (rationalised)
    zf = sp.Matrix([sp.Rational(Fr(x[c]).limit_denominator(10**6)) for c in free])
    P = sol.jacobian(params); c0 = sol.subs({q: 0 for q in params})
    tau = (P.T*P).LUsolve(P.T*(zf - c0)); sol = c0 + P*tau
z = [Fr(0)]*nv
for c, v in zip(free, sol): z[c] = Fr(int(sp.fraction(sp.nsimplify(v))[0]), int(sp.fraction(sp.nsimplify(v))[1]))
ok = all(sum(Fr(a)*b for a, b in zip(row, z)) <= 0 for row in Aub[:-1]) and sum(Fr(a)*b for a, b in zip(obj, z)) < 0 and all(x >= 0 for x in z[m:])
print(json.dumps(dict(p=p, k=k, s=s, t=t, cut_lines={w: W[w] for w in ws}, bnd=bnd, exact_ok=ok, value=str(sum(Fr(a)*b for a, b in zip(obj, z))), y=[str(x) for x in z])))
