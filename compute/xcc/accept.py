#!/usr/bin/env python3
"""Acceptance of case (k, s) by the xcc route (compute/xcc/NOTE.md).
 (1) Plan cases (compute/typeprune/plan_t4.txt): check_ranges.py must print PLAN VERIFIED (the dropped P0 types), as in
     compute/allt4q/accept.py.
 (2) Every log file with XITEM lines carries the line 'TOOLS lrat-check <DRAT_PIN> src <sha16 of lrat-check.c>' of
     tools.sh (the pinned checker).
 (3) Every idx of `compute/allt4q/mkcaseq.py k s` has an XITEM line with the row's (type, M;T;B2;B3, t, Z), verdict
     UNSAT and lrat-check verdict 'c VERIFIED', and its CNF sha equals the sha of the CNF rebuilt here by dcnf.py.
 (4) Rejected outright: any MODEL / RSOL line or RELAXED-SAT / ANOMALY verdict for the case; two verified lines for one idx
     with different data or CNF sha; malformed XITEM lines.  TIMEOUT / ERROR / NOT-STARTED lines are skipped (re-run them
     through todo.txt) and counted.
usage: python3 compute/xcc/accept.py k s <log files> [--subset a-b,c,...]
  --subset: only the listed indices must be present (for tests); the verdict then reads 'ACCEPTED (SUBSET ...)' and does
  NOT close the case."""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); TP = os.path.join(D, '..', 'typeprune')
sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, '..', 'allt4p'))
import dcnf
from mkcasep import plan

DRAT_PIN = '2e3b2dc0ecf938addbd779d42877b6ed69d9a985'
LRAT_SRC16 = 'bf07c2ac96b9035d'


def main(argv):
    subset = None
    if '--subset' in argv:
        j = argv.index('--subset'); spec = argv[j + 1]; argv = argv[:j] + argv[j + 2:]
        subset = set()
        for t in spec.split(','):
            a, _, b = t.partition('-'); subset |= set(range(int(a), int(b or a) + 1))
    k, s, files = argv[0], argv[1], argv[2:]
    case = f'{k}-{s}'
    _, src = plan(int(k), int(s)); planok = True
    if src == 'plan':
        out = subprocess.run([sys.executable, os.path.join(TP, 'check_ranges.py'), os.path.join(TP, 'plan_t4.txt'), case],
                             capture_output=True, text=True).stdout.strip().splitlines()
        planok = bool(out) and out[0].endswith('PLAN VERIFIED') and out[-1] == 'ALL PLANS VERIFIED'
        print('plan:', out[0] if out else 'no output')
    else:
        print('plan: none (all P0 types kept)')
    exp = [r[1:] for r in dcnf.rows(int(k), int(s))]
    N = len(exp); want = set(range(N)) if subset is None else subset
    seen, bad, skipped = {}, [], {}
    for f in files:
        lines = open(f).read().split('\n')
        has_x = any(l.startswith('XITEM\t' + case + '\t') for l in lines)
        if has_x and not any(l.split()[:6] == ['TOOLS', 'lrat-check', DRAT_PIN, 'src', LRAT_SRC16, 'bin'] for l in lines if l.startswith('TOOLS')):
            bad.append(f'{f}: no TOOLS line of the pinned lrat-check')
        for ln in lines:
            c = ln.split('\t')
            if c[0] in ('MODEL', 'RSOL', 'RSOL-VERIFY') and len(c) > 1 and c[1] == case:
                bad.append('model line: ' + ln); continue
            if c[0] != 'XITEM' or len(c) < 2 or c[1] != case: continue
            if len(c) >= 4 and c[3] == 'NOT-STARTED': skipped['NOT-STARTED'] = skipped.get('NOT-STARTED', 0) + 1; continue
            if len(c) != 13: bad.append('malformed: ' + ln); continue
            try: i = int(c[2])
            except ValueError: bad.append('bad index: ' + ln); continue
            v = c[7]
            if v in ('RELAXED-SAT',) or v.startswith('ANOMALY'): bad.append(ln); continue
            if v == 'TIMEOUT' or v.startswith('ERROR'): skipped[v] = skipped.get(v, 0) + 1; continue
            if not 0 <= i < N: bad.append('index out of range: ' + ln); continue
            M, T, B2, B3 = exp[i][1:5]
            row = [exp[i][0], f'{M};{T};{B2};{B3}', exp[i][5], exp[i][6]]
            if c[3:7] != row or v != 'UNSAT' or c[10] != 'c VERIFIED': bad.append('mismatch: ' + ln); continue
            if i in seen:
                if seen[i] != c[3:9]: bad.append(f'duplicate with different data or CNF sha: {i}')
                continue
            seen[i] = c[3:9]
    # rebuild the CNF of every verified item of interest and compare the sha
    shabad = 0
    for i in sorted(seen):
        if i not in want: continue
        h = dcnf.sha16(dcnf.build(13, int(k), int(s), *exp[i]))
        if h != seen[i][5]:
            shabad += 1; bad.append(f'CNF sha mismatch at {i}: log {seen[i][5]} rebuilt {h}')
    if subset is not None and not subset <= set(range(N)): bad.append('subset index out of range')
    miss = sorted(want - set(seen))
    ok = planok and not miss and not bad
    print(f'case {case}: verified items {len(set(seen) & want)}/{len(want)}'
          f'{" (subset of " + str(N) + ")" if subset is not None else ""}, missing {len(miss)}, bad {len(bad)}, '
          f'CNF rebuilt {len(set(seen) & want)} (sha mismatches {shabad}), skipped {skipped or 0}')
    for b in bad[:10]: print('BAD', b)
    if miss: print('first missing', miss[:10])
    if not ok: print('NOT ACCEPTED')
    elif subset is not None: print(f'ACCEPTED (SUBSET of {len(want)} indices; not a case closure): all UNSAT, lrat-check c VERIFIED, CNF sha rebuilt')
    else: print(f'ACCEPTED: all {N:,} items UNSAT, lrat-check c VERIFIED, CNF sha rebuilt by dcnf.py')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
