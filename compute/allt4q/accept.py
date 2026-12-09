#!/usr/bin/env python3
"""Acceptance for the allt4q split of case (k, s) (compute/allt4q/NOTE.md). (1) Plan cases (compute/typeprune/plan_t4.txt):
`check_ranges.py plan_t4.txt k-s` must print PLAN VERIFIED (justifies the dropped P0 types). (2) Every idx of `mkcaseq.py k s` appears in the
ITEM lines with the same (type, M, T, B2, B3, t, Z), 's UNSATISFIABLE' and 's VERIFIED'. Timeout / NOT-STARTED / no-verdict
lines are skipped (re-run through todo.txt). Two verified lines for one idx are BAD unless their CNF hashes agree.
usage: python3 compute/allt4q/accept.py k s <files with ITEM lines>"""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); TP = os.path.join(D, '..', 'typeprune')
sys.path.insert(0, os.path.join(D, '..', 'allt4p')); from mkcasep import plan
k, s = sys.argv[1], sys.argv[2]
_, src = plan(int(k), int(s)); planok = True
if src == 'plan':
    out = subprocess.run([sys.executable, os.path.join(TP, 'check_ranges.py'), os.path.join(TP, 'plan_t4.txt'), f'{k}-{s}'],
                         capture_output=True, text=True).stdout.strip().splitlines()
    planok = bool(out) and out[0].endswith('PLAN VERIFIED') and out[-1] == 'ALL PLANS VERIFIED'
    print('plan:', out[0] if out else 'no output')
else:
    print('plan: none (all P0 types kept)')
exp = [l.split('\t') for l in subprocess.run([sys.executable, os.path.join(D, 'mkcaseq.py'), k, s], capture_output=True, text=True, check=True).stdout.split('\n') if l]
N = len(exp); seen, bad = {}, []
for f in sys.argv[3:]:
    for ln in open(f):
        c = ln.rstrip('\n').split('\t')
        if not c or c[0] != 'ITEM' or (len(c) > 2 and c[2] == 'NOT-STARTED'): continue
        if len(c) > 10 and (c[9] in ('s NO VERDICT', 's UNKNOWN') or (c[9] == 's UNSATISFIABLE' and c[10] in ('-', ''))): continue
        i = int(c[1])
        if not 0 <= i < N: bad.append('index out of range ' + ln.strip()); continue
        if len(c) != 15 or c[1:9] != exp[i] or c[9] != 's UNSATISFIABLE' or c[10] != 's VERIFIED': bad.append(ln.strip()); continue
        if i in seen and seen[i][13] != c[13]: bad.append('duplicate with different CNF hash ' + str(i))
        seen[i] = c
miss = [i for i in range(N) if i not in seen]
ok = planok and not miss and not bad
print(f'case {k}-{s}: items {len(seen)}/{N}, missing {len(miss)}, bad {len(bad)}')
for b in bad[:10]: print('BAD', b)
if miss: print('first missing', miss[:10])
print(f'ACCEPTED: all {N:,} items UNSAT, DRAT-verified' if ok else 'NOT ACCEPTED')
sys.exit(0 if ok else 1)
