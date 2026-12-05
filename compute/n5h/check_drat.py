#!/usr/bin/env python3
"""usage: check_drat.py h5_out.txt drat_output... : every UNSAT has 's VERIFIED', every SAT model equals the h5 solution
of the same (T, R), all 69,375 candidates present exactly once."""
import sys
sol = {}
for ln in open(sys.argv[1]):
    if ln.startswith('SOL'):
        f = ln.split(); sol[(f[1], f[2])] = frozenset(x for x in f[3].split(';') if x)
seen = set(); st = {}
for fn in sys.argv[2:]:
    for ln in open(fn):
        f = ln.split(); key = (f[0], f[1]); assert key not in seen, key; seen.add(key)
        if f[2] == 'UNSATISFIABLE': assert f[4:6] == ['s', 'VERIFIED'], ln; st['UNSAT verified'] = st.get('UNSAT verified', 0) + 1
        else:
            assert f[2] == 'SATISFIABLE' and frozenset(x for x in f[4][6:].split(';') if x) == sol[key], ln
            st['SAT = h5 solution'] = st.get('SAT = h5 solution', 0) + 1
print(len(seen), 'candidates', st); assert len(seen) == 69375 and st.get('SAT = h5 solution') == len(sol) == 72
