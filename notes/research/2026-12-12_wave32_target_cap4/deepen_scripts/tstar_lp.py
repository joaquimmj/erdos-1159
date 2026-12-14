"""Test (A): add Cor T* (n_cube <= floor((p+2f)/3) on every w-line with s-w-p = 3f, 1 <= f <= p-2) as linear cuts
to the level-1 type LP of results/counting (E0)-(E2) + minimality (v1 >= 1 on S) + case row (some S-point has v4 = k),
for every (k,s,t4) still open in results/counting/final_status_p{p}.txt.
Cube-direction incidence of an outside type b = (u1,u2,u3,u4) with a w-line through it:
  b clean (u2 = u3 = 0): b is a cube direction of each of its u1 tangents and u4 4-lines   (needs s = p+1 mod 3)
  u2 = 1, u3 = 0: cube direction of its single 2-line                                       (s = p+2 mod 3)
  u3 = 1, u2 = 0: cube direction of its single 3-line                                       (s = p   mod 3)
Cut_w:  sum_b x_b * inc_w(b) <= floor((p+2f_w)/3) * t_w.
Reports, per (k,s,t4): baseline feasibility (should be feasible), feasibility with cuts, and the LP maximum of
rho_w = sum_b x_b inc_w(b) / (floor((p+2f_w)/3) t_w) over the baseline polytope (rho <= 1 means the cut is redundant).
usage: python3 tstar_lp.py p [all]   (default: only s = p+1 mod 3; 'all' also the single-defect residues)"""
import sys, re, os, itertools, time, json
import numpy as np
from scipy.optimize import linprog
p = int(sys.argv[1]); ALL = len(sys.argv) > 2 and sys.argv[2] == 'all'
N = p*p + p + 1
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../../..'))
txt = open(os.path.join(REPO, 'results/counting/final_status_p%d.txt' % p)).read()
open_cases = [(int(k), int(s), [int(x) for x in t.split(',')]) for k, s, t in re.findall(r'k=(\d+) s=(\d+): open, t4 in \[([\d, ]+)\]', txt)]

def tvec(s, t4):
    for t3 in range(N+1):
        r = s*(s-1) - 6*t3 - 12*t4
        if r < 0 or r % 2: continue
        t2 = r//2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
        if t1 >= 0 and t1+t2+t3+t4 == N: return (t1, t2, t3, t4)

def comps():
    for v in itertools.product(range(p+2), repeat=3):
        if sum(v) <= p+1: yield (p+1-sum(v),) + v
def stypes(s, k): return [v for v in comps() if v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1 and v[3] <= k]
def otypes(s): return [v for v in comps() if v[0]+2*v[1]+3*v[2]+4*v[3] == s]

def rows_of(inS, v):
    R = [inS, 1-inS]
    for i in range(4): R += [v[i], v[i]*inS]
    for i in range(4):
        for j in range(i, 4): R.append(v[i]*(v[i]-1)//2 if i == j else v[i]*v[j])
    return R
def rhs(s, t):
    R = [s, N-s]
    for i in range(4): R += [(p+1)*t[i], (i+1)*t[i]]
    for i in range(4):
        for j in range(i, 4): R.append(t[i]*(t[i]-1)//2 if i == j else t[i]*t[j])
    return R

def inc(b):
    """dict w -> number of w-lines through outside type b of which it is a cube direction"""
    u1, u2, u3, u4 = b
    if u2 == 0 and u3 == 0: return {1: u1, 4: u4}
    if u2 == 1 and u3 == 0: return {2: 1}
    if u3 == 1 and u2 == 0: return {3: 1}
    return {}

def ws_for(s):
    out = {}
    for w in (1, 2, 3, 4):
        r = s - w - p
        if r >= 3 and r % 3 == 0 and r//3 <= p-2: out[w] = r//3
    return out

def solve(s, k, t, cuts):
    A = stypes(s, k); B = otypes(s); V = [(1, a) for a in A] + [(0, b) for b in B]
    Aeq = np.array([rows_of(i, v) for i, v in V], float).T; beq = np.array(rhs(s, t), float)
    krow = np.array([[-(1 if (i and v[3] == k) else 0) for i, v in V]], float)
    W = ws_for(s); I = {w: np.array([inc(v).get(w, 0) if not i else 0 for i, v in V], float) for w in W}
    bnd = {w: ((p + 2*W[w])//3) * t[w-1] for w in W}
    base = linprog(np.zeros(len(V)), A_ub=krow, b_ub=[-1], A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
    out = dict(k=k, s=s, t4=t[3], base=base.status == 0, ws={w: W[w] for w in W if I[w].any()})
    if base.status != 0: return out
    rho = {}
    for w in W:
        if not I[w].any() or t[w-1] == 0: continue
        r = linprog(-I[w], A_ub=krow, b_ub=[-1], A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
        rho[w] = round(-r.fun / bnd[w], 4) if bnd[w] else float('inf')
    out['rho_max'] = rho
    Aub = [krow[0]] + [I[w] for w in rho]; bub = [-1] + [bnd[w] for w in rho]
    cut = linprog(np.zeros(len(V)), A_ub=np.array(Aub), b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
    out['with_Tstar'] = cut.status == 0
    return out

t0 = time.time(); res = []
for k, s, t4s in open_cases:
    if not ALL and (s - p - 1) % 3: continue
    for t4 in t4s:
        t = tvec(s, t4); r = solve(s, k, t, True); res.append(r); print(json.dumps(r), flush=True)
killed = [r for r in res if r['base'] and not r.get('with_Tstar', True)]
print('p=%d: %d (k,s,t4) tested, %d baseline-feasible, %d killed by Cor T*, %.1fs' % (p, len(res), sum(r['base'] for r in res), len(killed), time.time()-t0))
