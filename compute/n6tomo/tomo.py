#!/usr/bin/env python3
"""Discrete-tomography core of the n = 6 configuration (no cap-4 condition used).
Instance (Q, T): Q = three distinct affine points, T = set of directions (no direction of a line Q_iQ_j in T).
Question: is there A in AG(2,p) with Q in A such that for every d in T each line of direction d meets A in exactly
4 points if it contains a Q_i and in exactly 1 point otherwise?
Instances (exhaustive for |T| = K, p = 13, up to AGL(2,p) which fixes l and maps such configurations to such):
  nc:<i>   Q = (0,0),(1,0),(0,1); T = i-th K-subset of the p-2 directions other than (1,0),(0,1),(1,-1)
           (AGL(2,p) is transitive on ordered non-collinear triples)
  col:<t>:<i>  Q = (0,0),(1,0),(t,0), 2 <= t <= p-1; T contains (0,1) and (1,1) plus the i-th (K-2)-subset of the
           other p-2 directions != (1,0).  (a,b) -> (a + beta b, gamma b) fixes Q and acts on the direction
           (u,1) as u -> (u + beta)/gamma, sharply 2-transitive on the p non-horizontal directions.
usage: tomo.py p K list            -> instance names
       tomo.py p K cnf NAME        -> DIMACS on stdout (variables 1..p*p: point (a,b) -> a*p + b + 1)"""
import sys, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def setup(p):
    nd = lambda x, y: (1, y * pow(x, p - 2, p) % p) if x % p else (0, 1)
    return nd
def instances(p, K):
    nd = setup(p)
    dirs = [(1, m) for m in range(p)] + [(0, 1)]
    out = []
    cand = [d for d in dirs if d not in {(1, 0), (0, 1), nd(1, -1)}]
    for i, T in enumerate(itertools.combinations(cand, K)): out.append((f'nc:{i}', [(0, 0), (1, 0), (0, 1)], list(T)))
    cand = [d for d in dirs if d not in {(1, 0), (0, 1), (1, 1)}]
    for t in range(2, p):
        for i, T in enumerate(itertools.combinations(cand, K - 2)):
            out.append((f'col:{t}:{i}', [(0, 0), (1, 0), (t, 0)], [(0, 1), (1, 1)] + list(T)))
    return out
def lines_of(p, d):
    cls = {}
    for a in range(p):
        for b in range(p): cls.setdefault((d[0] * b - d[1] * a) % p, []).append((a, b))
    return list(cls.values())
def cnf(p, Q, T):
    var = lambda P: P[0] * p + P[1] + 1
    pool = IDPool(start_from=p * p + 1); cl = [[var(q)] for q in Q]
    for d in T:
        for L in lines_of(p, d):
            k = 4 if any(q in L for q in Q) else 1
            cl.extend(CardEnc.equals([var(x) for x in L], bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)
    return pool.top, cl
if __name__ == '__main__':
    p, K, cmd = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    inst = instances(p, K)
    if cmd == 'list':
        for n, Q, T in inst: print(n)
    else:
        n, Q, T = next(x for x in inst if x[0] == sys.argv[4])
        top, cl = cnf(p, Q, T)
        sys.stdout.write(f'c {n} Q={Q} T={T}\np cnf {top} {len(cl)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
