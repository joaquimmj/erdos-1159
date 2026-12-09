#!/usr/bin/env python3
"""Acceptance of case (k, s) by the xcc route (compute/xcc/NOTE.md).
 (1) Plan cases (compute/typeprune/plan_t4.txt): check_ranges.py must print PLAN VERIFIED (the dropped P0 types), as in
     compute/allt4q/accept.py.
 (2) Every log file with XITEM lines carries the tools.sh lines of both pinned checkers:
     'TOOLS lrat-check-strict <DRAT_PIN> src <sha16 of the patched lrat-check.c>' and
     'TOOLS lrat-trim <CADICAL_PIN> src <sha16 of lrat-trim.c>'.
 (3) Every idx of `compute/allt4q/mkcaseq.py k s` has an XITEM line (14 fields, run_item.sh) with the row's
     (type, M;T;B2;B3, t, Z), verdict UNSAT, lrat-check-strict verdict 'c VERIFIED' and lrat-trim verdict 's VERIFIED'
     (run_item.sh writes UNSAT only when all guards of NOTE.md §3 hold), and its CNF sha equals the sha of the CNF
     rebuilt here by dcnf.py.
 (4) Rejected outright: any MODEL / RSOL line or RELAXED-SAT / ANOMALY verdict for the case; two verified lines for one idx
     with different data or CNF sha; malformed XITEM lines (including the 13-field lines of the unpatched-checker
     version, which must be re-run).  TIMEOUT / ERROR / CHECK-FAIL / NOT-STARTED lines are skipped (re-run them through
     todo.txt) and counted.
usage: python3 compute/xcc/accept.py k s <log files> [--subset a-b,c,...] [--drop d1|d1m1|d1r11d|d1m1r11d|d1o|d1or11d]
  --drop: the items dropped by compute/allt4q/dropd1.py (rule D1 = Lemma R8g + tangent count, m = max(1, 2p+1-s) with
  Blokhuis-Brouwer 1986, or m = 1 with 'm1'; R11d with 'r11d'; proofs in its docstring) need no XITEM line; the drop set
  is recomputed here from the rows. Every other idx must be verified as in (3).
  --drop d1o / d1or11d: the drop set of rule D1o (compute/allt4q/dropd1o.py: D1 with the pinned per-t key table
  compute/allt4q/d1o_keys.tsv in place of the lex order; R11d with 'r11d'), computed from dropd1o.py ALONE (one pinned
  key, never unioned with the D1 drop set); the shas of dropd1o.py and of the key table are printed (dropd1o.py refuses
  a key table whose sha differs from its pin). m = max(1, 2p+1-s) as for d1 (m = 1 for s >= 26).
  --subset: only the listed indices must be present (for tests); the verdict then reads 'ACCEPTED (SUBSET ...)' and does
  NOT close the case."""
import hashlib, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); TP = os.path.join(D, '..', 'typeprune')
sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, '..', 'allt4p'))
import dcnf
from mkcasep import plan

DRAT_PIN = '2e3b2dc0ecf938addbd779d42877b6ed69d9a985'
STRICT_SRC16 = 'e22e60b14e4232d0'     # lrat-check.c at DRAT_PIN + lrat-check-strict.patch
CADICAL_PIN = 'e4d9bd93af444c6575a908a24da2c4130cb2a1c7'
TRIM_SRC16 = '16236d5af885f24a'       # test/cnf/lrat-trim.c at CADICAL_PIN


def main(argv):
    subset = None
    if '--subset' in argv:
        j = argv.index('--subset'); spec = argv[j + 1]; argv = argv[:j] + argv[j + 2:]
        subset = set()
        for t in spec.split(','):
            a, _, b = t.partition('-'); subset |= set(range(int(a), int(b or a) + 1))
    drop = None
    if '--drop' in argv:
        j = argv.index('--drop'); drop = argv[j + 1]; argv = argv[:j] + argv[j + 2:]
        if drop not in ('d1', 'd1m1', 'd1r11d', 'd1m1r11d', 'd1o', 'd1or11d'): print('bad --drop'); return 1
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
    DCNF16 = hashlib.sha256(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dcnf.py'), 'rb').read()).hexdigest()[:16]
    RUNITEM16 = hashlib.sha256(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run_item.sh'), 'rb').read()).hexdigest()[:16]
    exp = [r[1:] for r in dcnf.rows(int(k), int(s))]
    N = len(exp); want = set(range(N)) if subset is None else subset
    ndrop = 0
    if drop in ('d1o', 'd1or11d'):
        sys.path.insert(0, os.path.join(D, '..', 'allt4q')); import dropd1o
        rows = [[str(i)] + [str(x) for x in exp[i]] for i in range(N)]
        dropped = {int(r[0]) for r, d1o, r11 in dropd1o.keep_rows(rows, int(s), r11d=drop == 'd1or11d') if d1o or r11}
        ndrop = len(dropped & want); want = want - dropped
        print(f'drop {drop}: {ndrop} items dropped by compute/allt4q/dropd1o.py alone (dropd1o sha '
              f'{dropd1o.sha16(os.path.join(D, "..", "allt4q", "dropd1o.py"))}, key table d1o_keys.tsv sha '
              f'{dropd1o.sha16(dropd1o.KEYS_PATH)}, m = {dropd1o.m_of(13, int(s))})'
              + ('; uses Blokhuis-Brouwer 1986 since 2p+1-s >= 2' if dropd1o.m_of(13, int(s)) > 1 else ''))
    elif drop is not None:
        sys.path.insert(0, os.path.join(D, '..', 'allt4q')); import dropd1
        rows = [[str(i)] + [str(x) for x in exp[i]] for i in range(N)]
        dropped = {int(r[0]) for r, d1, r11 in dropd1.keep_rows(rows, int(s), r11d='r11d' in drop, bb='m1' not in drop) if d1 or r11}
        ndrop = len(dropped & want); want = want - dropped
        print(f'drop {drop}: {ndrop} items dropped by compute/allt4q/dropd1.py (dropd1 sha '
              f'{hashlib.sha256(open(os.path.join(D, "..", "allt4q", "dropd1.py"), "rb").read()).hexdigest()[:16]})'
              + ('' if 'm1' in drop else '; uses Blokhuis-Brouwer 1986 when 2p+1-s >= 2'))
    seen, bad, skipped = {}, [], {}
    for f in files:
        lines = open(f).read().split('\n')
        has_x = any(l.startswith('XITEM\t' + case + '\t') for l in lines)
        tl = [l.split()[:6] for l in lines if l.startswith('TOOLS')]
        if has_x and ['TOOLS', 'lrat-check-strict', DRAT_PIN, 'src', STRICT_SRC16, 'bin'] not in tl:
            bad.append(f'{f}: no TOOLS line of the pinned lrat-check-strict')
        if has_x and ['TOOLS', 'lrat-trim', CADICAL_PIN, 'src', TRIM_SRC16, 'bin'] not in tl:
            bad.append(f'{f}: no TOOLS line of the pinned lrat-trim')
        if has_x and ['TOOLS', 'dcnf', DCNF16, 'run_item', RUNITEM16] not in [t[:5] for t in tl]:
            bad.append(f'{f}: no TOOLS line with the current dcnf.py / run_item.sh shas')
        for ln in lines:
            c = ln.split('\t')
            if c[0] in ('MODEL', 'RSOL', 'RSOL-VERIFY') and len(c) > 1 and c[1] == case:
                bad.append('model line: ' + ln); continue
            if c[0] != 'XITEM' or len(c) < 2 or c[1] != case: continue
            if len(c) >= 4 and c[3] == 'NOT-STARTED': skipped['NOT-STARTED'] = skipped.get('NOT-STARTED', 0) + 1; continue
            if len(c) != 14: bad.append('malformed: ' + ln); continue
            try: i = int(c[2])
            except ValueError: bad.append('bad index: ' + ln); continue
            v = c[7]
            if v in ('RELAXED-SAT',) or v.startswith('ANOMALY'): bad.append(ln); continue
            if v == 'TIMEOUT' or v.startswith('ERROR') or v.startswith('CHECK-FAIL'): skipped[v] = skipped.get(v, 0) + 1; continue
            if not 0 <= i < N: bad.append('index out of range: ' + ln); continue
            M, T, B2, B3 = exp[i][1:5]
            row = [exp[i][0], f'{M};{T};{B2};{B3}', exp[i][5], exp[i][6]]
            if c[3:7] != row or v != 'UNSAT' or c[10] != 'c VERIFIED' or c[11] != 's VERIFIED': bad.append('mismatch: ' + ln); continue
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
    elif subset is not None: print(f'ACCEPTED (SUBSET of {len(want)} indices; not a case closure): all UNSAT, lrat-check-strict c VERIFIED, lrat-trim s VERIFIED, CNF sha rebuilt')
    elif drop is not None: print(f'ACCEPTED: all {len(want):,} items kept by --drop {drop} ({ndrop:,} of {N:,} dropped) UNSAT, lrat-check-strict c VERIFIED, lrat-trim s VERIFIED, CNF sha rebuilt by dcnf.py')
    else: print(f'ACCEPTED: all {N:,} items UNSAT, lrat-check-strict c VERIFIED, lrat-trim s VERIFIED, CNF sha rebuilt by dcnf.py')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
