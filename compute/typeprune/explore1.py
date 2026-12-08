"""Exploration: level-1 LP (E0-E2) with k-types restricted to a subset U (some k-point in U, none outside U)."""
import sys, os, itertools
sys.path.insert(0, '../../results/counting')
import numpy as np
from scipy.optimize import linprog
import ilp_pairs as I
p, N = 13, 183
def system(s, t, k, U):
    A = [a for a in I.types(s-1, (0,1,2,3), 1) if a[3] < k or (a[3] == k and a[:3] in U)]
    B = I.types(s, (1,2,3,4), 0)
    V = A+B; nA = len(A)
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
    g = [1 if (q < nA and V[q][3] == k) else 0 for q in range(len(V))]
    return V, nA, rows, rhs, g
def lpfeas(s, t, k, U):
    V, nA, M, r, g = system(s, t, k, U)
    res = linprog(np.zeros(len(V)), A_eq=np.array(M, float), b_eq=np.array(r, float), A_ub=-np.array([g], float), b_ub=[-1.0], bounds=[(0, None)]*len(V), method='highs')
    return res.status == 0
def p0types(k, s):
    out = []
    for v3 in range(15):
        for v2 in range(15):
            v1 = 14-k-v2-v3
            if v2+2*v3 == s-1-3*k and v1 >= 1: out.append((v1, v2, v3))
    return out
if __name__ == '__main__':
    k, s = int(sys.argv[1]), int(sys.argv[2])
    T = p0types(k, s)
    ts = [t for t in I.tvecs(s) if 4*t[3] <= k*s]
    print(k, s, 'types', T)
    for t in ts:
        if not lpfeas(s, t, k, set(T)): continue
        feas = [u for r in range(1, len(T)+1) for u in itertools.combinations(T, r) if lpfeas(s, t, k, set(u))]
        minimal = [u for u in feas if not any(set(w) < set(u) for w in feas)]
        print('t', t, 'minimal feasible U:', minimal)
