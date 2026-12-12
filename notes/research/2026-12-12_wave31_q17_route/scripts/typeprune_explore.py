#!/usr/bin/env python3
"""Solver-only exploration (HiGHS MILP, NOT a certificate) of P0-type pruning (compute/typeprune logic) at prime p.
For case (k,s) and its certified t4 window W, grow U (types dropped from the split) greedily, most expensive types
first: a type set U can be dropped iff level 1 (E0)-(E2) has no integer solution with some S-point of v4 = k and every
such point of a type in U, for every spectrum t with t4 in W.  Reports kept pencils/items before and after.
usage: typeprune_explore.py p statusfile [cases like 8-33,9-36]"""
import sys, re
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import itemcount_exact as IC
p = int(sys.argv[1]); N = p*p+p+1
st = {(int(a), int(b)): [int(x) for x in w.split(',')] for a, b, w in re.findall(r'k=(\d+) s=(\d+): open, t4 in \[([\d, ]+)\]', open(sys.argv[2]).read())}
want = [tuple(map(int, c.split('-'))) for c in sys.argv[3].split(',')] if len(sys.argv) > 3 else sorted(st, key=lambda c: c[1])
def tv(s, W):
    out = []
    for t4 in W:
        for t3 in range(N+1):
            r = s*(s-1) - 6*t3 - 12*t4
            if r < 0 or r % 2: continue
            t2 = r//2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
            if t1 >= 0 and t1+t2+t3+t4 == N: out.append((t1, t2, t3, t4))
    return out
def typs(total, w, lo1):
    return [(p+1-c2-c3-c4, c2, c3, c4) for c4 in range(p+2) for c3 in range(p+2-c4) for c2 in range(p+2-c4-c3)
            if p+1-c2-c3-c4 >= lo1 and sum(a*b for a, b in zip(w, (p+1-c2-c3-c4, c2, c3, c4))) == total]
def feas(k, s, t, U):
    A = [a for a in typs(s-1, (0, 1, 2, 3), 1) if a[3] < k or (a[3] == k and a[:3] in U)]
    B = typs(s, (1, 2, 3, 4), 0); V = A + B; nA = len(A)
    if not any(a[3] == k for a in A): return False
    rows, rhs = [], []
    rows.append([1]*nA + [0]*len(B)); rhs.append(s); rows.append([0]*nA + [1]*len(B)); rhs.append(N-s)
    for i in range(4):
        rows.append([v[i] for v in V]); rhs.append((p+1)*t[i]); rows.append([a[i] for a in A] + [0]*len(B)); rhs.append((i+1)*t[i])
    for i in range(4):
        for j in range(i, 4):
            rows.append([v[i]*(v[i]-1)//2 if i == j else v[i]*v[j] for v in V]); rhs.append(t[i]*(t[i]-1)//2 if i == j else t[i]*t[j])
    M = np.array(rows, float); r = np.array(rhs, float)
    g = np.array([[1 if (q < nA and V[q][3] == k) else 0 for q in range(len(V))]], float)
    res = milp(np.zeros(len(V)), constraints=[LinearConstraint(M, r, r), LinearConstraint(g, 1, np.inf)],
               integrality=np.ones(len(V)), bounds=Bounds(0, np.inf), options={'time_limit': 60})
    return res.status != 2   # 2 = infeasible; time limit counts as feasible (conservative)
tot0 = tot1 = 0
for k, s in want:
    W = st[(k, s)]; T = tv(s, W)
    ty = IC.types(p, k, s); cost = {x: IC.orbits(p, (*x, k)) for x in ty}
    U = set()
    for x in sorted(ty, key=lambda x: -cost[x]):
        if not any(feas(k, s, t, U | {x}) for t in T): U.add(x)
    kept = [x for x in ty if x not in U]
    f = IC.nt(p)*IC.comb(p-1, 3)
    b, a = sum(cost.values())*f, sum(cost[x] for x in kept)*f; tot0 += b; tot1 += a
    print(f'{k}-{s} t4={W[0]}..{W[-1]} spectra={len(T)} types={len(ty)} dropped={sorted(U)} items {b:,} -> {a:,}', flush=True)
print(f'total items {tot0:,} -> {tot1:,} [solver-only]')
