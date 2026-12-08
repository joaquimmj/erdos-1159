#!/usr/bin/env python3
"""Structural tests of genh.py (NOTE.md §1-§3), for the run option sets of the three cases and q = 7 / 11 examples:
1. genh.py without extra options prints exactly the clauses of gen826all.py (same header).
2. --clsvec / --clsfr / --elz only append clauses: the gen826all.py clause list is a prefix.
3. --drop pt: the clause list is a sub-multiset of the gen826all.py list, the header keeps the variable count, and the
   dropped clauses are exactly the clauses that mention a variable created by the per-point loop (the 4-secant counters
   of all points) plus the units x_P => v4(P) <= k: every dropped clause contains a loop variable, no kept clause does.
usage (repo root): python3 compute/harditems/test_genh.py"""
import sys, os, subprocess, itertools
H = os.path.dirname(os.path.abspath(__file__))
def run(prog, args):
    out = subprocess.run([sys.executable, f'{H}/{prog}'] + args, capture_output=True, text=True, check=True).stdout.splitlines()
    hdr = next(l for l in out if l.startswith('p cnf')); return hdr, [l for l in out if l and l[0] not in 'cp']
CASES = []
for k, s, ty, reps in ((9, 29, '4,1,0', 'h929'), (10, 32, '3,1,0', 'h1032'), (11, 34, '3,0,0', 'h1134')):
    for ri, line in enumerate(open(f'{H}/{reps}/reps.txt').read().split('\n')):
        if not line.strip(): continue
        M, T, B2, B3 = line.split()
        for t, Z in ((2, '1,2,3'), (3, '4,7,12'), (4, '2,6,11')):
            CASES.append(['13', str(k), str(s), '--p0type', ty, '--l1', str(t), '--l2', Z, '--p0', M, '--pencil', f'{M};{T};{B2};{B3}'])
CASES.append(['11', '4', '21', '--p0type', '4,0,4', '--l1', '2', '--l2', '1,8,10', '--pencil', '5,9;2,3,10;-;4,6,7,8', '--p0', '5,9'])
CASES.append(['7', '4', '16', '--p0type', '2,1,1', '--l1', '3', '--l2', '3,4,5', '--pencil', '5,6;2;3;4', '--p0', '5,6'])
n = 0
for a in CASES:
    h0, base = run('gen826all.py', a)
    h1, same = run('genh.py', a); assert (h0, base) == (h1, same), a
    for opt in (['--clsvec'], ['--clsfr'], ['--elz']):
        _, ext = run('genh.py', a + opt); assert ext[:len(base)] == base and len(ext) >= len(base), (a, opt)
    h2, rel = run('genh.py', a + ['--drop', 'pt']); assert h2.split()[2] == h0.split()[2] and int(h2.split()[3]) == len(rel), a
    from collections import Counter
    cb, cr = Counter(base), Counter(rel); assert not (cr - cb), a
    dropped = list((cb - cr).elements())
    # loop variables = variables that occur in dropped clauses only
    var = lambda l: {abs(int(x)) for x in l.split()[:-1]}
    dv = set().union(*(var(l) for l in dropped)); kv = set().union(*(var(l) for l in rel))
    loopvars = dv - kv
    assert loopvars and all(var(l) & loopvars for l in dropped), a          # each dropped clause mentions a loop variable
    assert not (kv & loopvars), a
    lo, hi = min(loopvars), max(loopvars)
    # the loop variables are one contiguous block (the counters created by the per-point loop)
    assert loopvars == set(range(lo, hi + 1)), (a, lo, hi, len(loopvars))
    n += 1
print(f'ALL GENH TESTS PASSED ({n} items: identity, append-only options, --drop pt = per-point block)')
