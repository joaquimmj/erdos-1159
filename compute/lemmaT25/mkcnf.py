#!/usr/bin/env python3
"""Write the CNF that run4s.py builds for candidate line 'CAND T=.. R=..' (env SSIZE) to stdout (same bytes/hash)."""
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '../n4h'))
from cnf4 import build, spec_units
S_SIZE = int(os.environ['SSIZE']); NQ = S_SIZE - 23; p = 13
Tt, Rt = sys.argv[1].split()[-2:]
T = tuple(map(int, Tt[2:].split(','))); R = [set(map(int, r.split(','))) for r in Rt[2:].split('/')]
cnf, _, _ = build(p, S_SIZE, {m: None for m in T}, [m for m in range(p) if m not in T], NQ, lean=True)
txt = ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl)
u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
sys.stdout.write(f'c {Tt} {Rt}\np cnf {cnf.n} {len(cnf.cl) + len(u)}\n' + txt + ''.join(' '.join(map(str, c)) + ' 0\n' for c in u))
