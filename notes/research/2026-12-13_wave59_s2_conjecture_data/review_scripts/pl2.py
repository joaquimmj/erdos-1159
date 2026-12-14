#!/usr/bin/env python3
"""Counting relaxation of the violation cost: point-profile ILP ("P level", as in W6-arith) with line types.
Variables: t_i (lines of load i, i = 0..M), n_a (points of S with profile a = #lines of each load through them),
m_b (points off S with profile b). Exact constraints valid in every projective plane of order q:
  sum_a n_a = s, sum_b m_b = N - s, sum_i t_i = N,
  for S-points: sum_i a_i = q+1, sum_i (i-1) a_i = s-1, a_0 = 0;
  for off-points: sum_i b_i = q+1, sum_i i b_i = s;
  incidence counts: sum_a n_a a_i = i t_i, sum_b m_b b_i = (q+1-i) t_i.
Objective: min sum_i g(i) t_i. Loads restricted to 0..M. A returned integer solution is re-checked exactly.
Usage: plevel_ilp.py q M s_lo s_hi"""
import sys, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def g(y): return (y % 3 != 1) + (y-1)*(y-4)//2

def profiles(n_parts, total, weights, wsum, lo):
    # nonnegative integer vectors over loads lo..M with sum = total and sum w*a = wsum
    res = []
    def rec(k, rem, remw, cur):
        if k == n_parts - 1:
            w = weights[k]
            if w == 0:
                if remw == 0: res.append(cur + [rem])
            elif remw == w*rem: res.append(cur + [rem])
            return
        for v in range(rem+1):
            if weights[k]*v > remw: break
            rec(k+1, rem-v, remw - weights[k]*v, cur+[v])
    rec(0, total, wsum, [])
    return res

def solve(q, M, s):
    N = q*q+q+1; loads = list(range(M+1))
    A = profiles(M, q+1, [i-1 for i in range(1, M+1)], s-1, 1)   # loads 1..M
    A = [[0]+a for a in A]
    B = profiles(M+1, q+1, loads, s, 0)
    if not A or not B: return None, 'no profiles'
    nv = (M+1) + len(A) + len(B)
    rows = []; lb = []; ub = []
    def row(): return np.zeros(nv)
    r = row(); r[M+1:M+1+len(A)] = 1; rows.append(r); lb.append(s); ub.append(s)
    r = row(); r[M+1+len(A):] = 1; rows.append(r); lb.append(N-s); ub.append(N-s)
    r = row(); r[:M+1] = 1; rows.append(r); lb.append(N); ub.append(N)
    for i in loads:
        r = row(); r[i] = -i
        for k, a in enumerate(A): r[M+1+k] = a[i]
        rows.append(r); lb.append(0); ub.append(0)
        r = row(); r[i] = -(q+1-i)
        for k, b in enumerate(B): r[M+1+len(A)+k] = b[i]
        rows.append(r); lb.append(0); ub.append(0)
    c = np.zeros(nv); c[:M+1] = [g(i) for i in loads]
    res = milp(c, constraints=LinearConstraint(np.array(rows), lb, ub), integrality=np.ones(nv),
               bounds=Bounds(0, np.inf), options={'time_limit': 60})
    print('status',res.status,res.message[:40],file=sys.stderr)
    if res.x is None: return None, res.message
    x = np.rint(res.x).astype(int)
    # exact re-check
    t = x[:M+1]; nA = x[M+1:M+1+len(A)]; nB = x[M+1+len(A):]
    assert nA.sum() == s and nB.sum() == N-s and t.sum() == N
    for i in loads:
        assert sum(nA[k]*A[k][i] for k in range(len(A))) == i*t[i]
        assert sum(nB[k]*B[k][i] for k in range(len(B))) == (q+1-i)*t[i]
    return int(sum(g(i)*t[i] for i in loads)), dict(t=t.tolist(), nprofA=len(A), nprofB=len(B))

if __name__ == '__main__':
    q, M, lo, hi = map(int, sys.argv[1:5])
    for s in range(lo, hi+1):
        v, info = solve(q, M, s)
        print(q, M, s, v, info, flush=True)
