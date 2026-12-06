#!/usr/bin/env python3
"""Tests for compute/c826_all (NOTE.md §3).
(1) gen826all.py with --t4 T --t3 n is byte-identical to ../c826_t48/gen826.py with the same options, on items of the
    split (several reps, l1, Z) with the c826_t48 run.sh options (t4 = 48, t3 = 0, v4min 6).
(2) For the run.sh options of this directory (no --t4, no --t3, no --v4min), the clause list is a prefix of the clause
    list of ../c826_t48/gen826.py with the same options plus --t4 T --t3 n, for T = 36..48 (t3 = 144 - 3 T): the only
    clauses dropped are the two cardinality constraints (exactly T 4-secants, exactly n 3-secants), appended last.
    Dropping clauses only enlarges the solution set, so UNSAT here implies UNSAT of every t4 sub-case.
usage (repo root): python3 compute/c826_all/test826all.py"""
import sys, os, subprocess, itertools
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
A, B = os.path.join(REPO, 'compute/c826_all/gen826all.py'), os.path.join(REPO, 'compute/c826_t48/gen826.py')
reps = [l.split() for l in open(os.path.join(REPO, 'compute/c826_all/reps.txt'))]
Zs = list(itertools.combinations(range(1, 13), 3))
def gen(prog, extra, i):
    g, z = divmod(i, 220); r, j = divmod(g, 3); M, T, B2, B3 = reps[r]
    a = ['13', '8', '26', '--p0type', '5,1,0', '--l1', str((2, 3, 4)[j]), '--l2', ','.join(map(str, Zs[z])),
         '--p0', M, '--pencil', f'{M};{T};{B2};{B3}'] + extra
    out = subprocess.run([sys.executable, prog] + a, capture_output=True, text=True, check=True).stdout.split('\n')
    return [l for l in out[2:] if l]                         # clauses (drop comment and header)
ok = True
for i in (0, 2417, 4417, 6599):
    e = ['--t4', '48', '--t3', '0', '--v4min', '6']
    same = gen(A, e, i) == gen(B, e, i); ok &= same
    print(f'(1) idx {i}: gen826all == gen826 with t4 48 t3 0 v4min 6: {same}')
for i, T in ((0, 48), (2417, 47), (4417, 43), (6599, 39), (1234, 36)):
    a = gen(A, [], i); b = gen(B, ['--t4', str(T), '--t3', str(144 - 3 * T)], i)
    pre = b[:len(a)] == a and len(b) > len(a); ok &= pre
    print(f'(2) idx {i}: no-t4 clauses ({len(a)}) are a proper prefix of t4={T} clauses ({len(b)}): {pre}')
print('ALL TESTS PASSED' if ok else 'TEST FAILED'); sys.exit(0 if ok else 1)
