"""SAT encoding: (1..C)-set S in PG(2,p) with a point V = (0:1:0) whose lines have load <= A
(V not in S: mode out; V in S: mode in, loads <= A+1 there).  Optionally require |S| >= smin.
usage: python3 lp_sat.py p C A mode out.cnf [k_heavy_allowed]
k_heavy_allowed = number of pencil lines allowed to exceed A (default 0): implemented by selector vars.
"""
import sys
import numpy as np
from pg import Field, Plane, line_points

p, C, A, mode, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
K = int(sys.argv[6]) if len(sys.argv) > 6 else 0
PL = Plane(Field(p))
N = PL.N
LP = line_points(PL, PL.pts)  # (N, p+1)
V = int(PL.index_of([(0, 1, 0)])[0])
clauses = []
nv = N


def newvar():
    global nv
    nv += 1
    return nv


def atmost(lits, k):
    """sequential counter (Sinz) at most k of lits"""
    n = len(lits)
    if k >= n:
        return
    if k == 0:
        for l in lits:
            clauses.append([-l])
        return
    s = [[newvar() for j in range(k)] for i in range(n - 1)]
    clauses.append([-lits[0], s[0][0]])
    for j in range(1, k):
        clauses.append([-s[0][j]])
    for i in range(1, n - 1):
        clauses.append([-lits[i], s[i][0]])
        clauses.append([-s[i - 1][0], s[i][0]])
        for j in range(1, k):
            clauses.append([-lits[i], -s[i - 1][j - 1], s[i][j]])
            clauses.append([-s[i - 1][j], s[i][j]])
        clauses.append([-lits[i], -s[i - 1][k - 1]])
    clauses.append([-lits[n - 1], -s[n - 2][k - 1]])


x = lambda i: int(i) + 1
if mode == 'out':
    clauses.append([-x(V)])
else:
    clauses.append([x(V)])
pencil = set(int(L) for L in range(N) if V in set(LP[L].tolist()))
sel = []
for L in range(N):
    lits = [x(P) for P in LP[L]]
    clauses.append(lits)
    if L in pencil:
        cap = A + (1 if mode == 'in' else 0)
        if K > 0:
            b = newvar(); sel.append(b)
            # if not b: at most cap ; always at most C
            n0 = len(clauses)
            atmost(lits, C)
            # relaxed: at most cap unless b
            aux = [newvar() for _ in lits]
            for l, a in zip(lits, aux):
                clauses.append([-l, b, a])  # l & ~b -> a
            atmost(aux, cap)
        else:
            atmost(lits, min(cap, C))
    else:
        atmost(lits, C)
if K > 0:
    atmost(sel, K)
# WLOG (0:0:1) in S (translations x->x+a, y->y+b fix V and the pencil setwise)
clauses.append([x(int(PL.index_of([(0, 0, 1)])[0]))])
with open(out, 'w') as fh:
    fh.write('p cnf %d %d\n' % (nv, len(clauses)))
    for c in clauses:
        fh.write(' '.join(map(str, c)) + ' 0\n')
print('vars', nv, 'clauses', len(clauses), 'V', V)
