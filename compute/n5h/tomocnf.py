#!/usr/bin/env python3
"""DIMACS for h5 candidate lines 'CAND T=0,1,a,b,c R=x,y,z/.../...' read from stdin: point (a,b) of AG(2,13) ->
var a*13+b+1; for each slope m in T and intercept c: |A cap {y = m x + c}| = 4 if c in R_m else 1 (pysat seqcounter).
usage: tomocnf.py OUTDIR < list   -> OUTDIR/<n>.cnf for the n-th input line (0-based)"""
import sys, os
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
p = 13
for n, ln in enumerate(sys.stdin):
    f = ln.split()[1:]
    T = list(map(int, f[0][2:].split(','))); R = [set(map(int, r.split(','))) for r in f[1][2:].split('/')]
    pool = IDPool(start_from=p * p + 1); cl = []
    for m, rs in zip(T, R):
        for c in range(p):
            L = [a * p + (m * a + c) % p + 1 for a in range(p)]
            cl.extend(CardEnc.equals(L, bound=4 if c in rs else 1, vpool=pool, encoding=EncType.seqcounter).clauses)
    with open(os.path.join(sys.argv[1], f'{n}.cnf'), 'w') as o:
        o.write(f'c {" ".join(f)}\np cnf {pool.top} {len(cl)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
