"""Exact Farkas certificates for the LP-infeasible (k,s,t) systems of ilp_pairs.py (p=13).
System: M x = r, g x >= 1 (case k only: some S-point has a4 = k; all S-points have a4 <= k), x >= 0.
Certificate (y, z>=0): w = M^T y + z g <= 0 entrywise and y.r + z > 0  ==> no x >= 0 exists.
Writes certs.json; verify with verify_certs.py (exact integer arithmetic, rebuilds M itself)."""
import sys, json, os
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ilp_pairs as I
import os
p = int(os.environ.get('P', 13)); N = p*p+p+1
I.p, I.N = p, N

def system(s, t, k):
    A = [a for a in I.types(s-1, (0, 1, 2, 3), 1) if k is None or a[3] <= k]
    B = I.types(s, (1, 2, 3, 4), 0)
    V = A + B; nA = len(A)
    rows, rhs = [], []
    rows.append([1 if q < nA else 0 for q in range(len(V))]); rhs.append(s)
    rows.append([0 if q < nA else 1 for q in range(len(V))]); rhs.append(N-s)
    for i in range(4):
        rows.append([v[i] for v in V]); rhs.append((p+1)*t[i])
        rows.append([V[q][i] if q < nA else 0 for q in range(len(V))]); rhs.append((i+1)*t[i])
    for i in range(4):
        for j in range(i, 4):
            if i == j: rows.append([v[i]*(v[i]-1)//2 for v in V]); rhs.append(t[i]*(t[i]-1)//2)
            else: rows.append([v[i]*v[j] for v in V]); rhs.append(t[i]*t[j])
    g = [1 if (k is not None and q < nA and V[q][3] == k) else 0 for q in range(len(V))]
    return V, nA, rows, rhs, g

def farkas(s, t, k):
    V, nA, M, r, g = system(s, t, k)
    m, n = len(M), len(V)
    Mt = np.array(M, float).T
    # variables (y_1..y_m, z); constraints Mt y + z g <= 0, r.y + z = 1, z >= 0
    use_z = k is not None
    nv = m + (1 if use_z else 0)
    Aub = np.hstack([Mt, np.array(g, float)[:, None]]) if use_z else Mt
    Aeq = np.array([list(map(float, r)) + ([1.0] if use_z else [])])
    bounds = [(None, None)]*m + ([(0, None)] if use_z else [])
    # small objective keeps y bounded
    res = linprog(np.zeros(nv), A_ub=Aub, b_ub=np.zeros(n), A_eq=Aeq, b_eq=[1.0], bounds=bounds, method='highs')
    if res.status != 0: return None
    for D in (10**3, 10**5, 10**7, 10**9):
        y = [F(v).limit_denominator(D) for v in res.x]
        if use_z and y[-1] < 0: y[-1] = F(0)
        z = y[-1] if use_z else F(0)
        yy = y[:m]
        w = [sum(yy[a]*M[a][q] for a in range(m)) + z*g[q] for q in range(n)]
        val = sum(yy[a]*r[a] for a in range(m)) + z
        if max(w) <= 0 and val > 0: return [str(v) for v in yy], str(z)
    return 'round-fail'

if __name__ == '__main__':
    out, fails = [], []
    cases = [tuple(int(w[2:]) for w in l.split()[:2]) for l in os.popen(f'python3 {os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "gen_cube.py")} {p} --list') if l.startswith('k=')]
    for s in range(1, N):
        for t in I.tvecs(s):
            if not I.feasible(s, t)[0]:
                c = farkas(s, t, None)
                (out.append({'s': s, 't': t, 'k': None, 'y': c[0], 'z': c[1]}) if isinstance(c, tuple) else fails.append((s, t, None, c)))
    for k, s in cases:
        for t in I.tvecs(s):
            if 4*t[3] > k*s: continue
            if any(o['s'] == s and tuple(o['t']) == t and o['k'] is None for o in out): continue
            if not I.feasible(s, t, k)[0]:
                c = farkas(s, t, k)
                (out.append({'s': s, 't': t, 'k': k, 'y': c[0], 'z': c[1]}) if isinstance(c, tuple) else fails.append((s, t, k, c)))
    json.dump(out, open(f'certs_p{p}.json', 'w'), indent=0)
    print(len(out), 'certificates;', 'fails:', fails)
