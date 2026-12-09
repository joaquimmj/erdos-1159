#!/usr/bin/env python3
"""Tamper suite for accept929.py (the review of the harditems cube-and-conquer pipeline; NOTE.md).
Fixtures (test/): cnc_smoke.log = job log of a local run of compute/c929_cnc/run.sh on todo "1235 593 1235" (idx 1235
solved whole: s_trivial; idx 593: 292 la cubes, every leaf and the cover drat-trim s VERIFIED); q_fixture.log = the
c929_q (allt4q run_case.sh) steps for idx 1235 plus a synthetic no-verdict line for idx 593.
Every tamper is applied the way a forger would: ITEM counts, digest and cover_sha are recomputed after the edit, so only
the checks of accept929.py (cover DPLL, full item and leaf rehash, case binding, ...) can reject it.
usage: python3 compute/c929_cnc/test_accept929.py   (about 1 min; rebuilds the two item CNFs once per acceptance run)"""
import hashlib, itertools, os, re, shutil, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); ACC = os.path.join(HERE, 'accept929.py')
CNC = open(os.path.join(HERE, 'test', 'cnc_smoke.log')).read().split('\n')
QF = open(os.path.join(HERE, 'test', 'q_fixture.log')).read().split('\n')
SUB = '593,1235'; TMP = tempfile.mkdtemp(prefix='acc929_'); n_ok = n_fail = 0
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
sys.path.insert(0, HERE); import accept929
EXP = accept929.case_binding()[0]
NV = {i: int(next(l for l in accept929.genh(EXP[i]).split(b'\n') if l.startswith(b'p cnf')).split()[2]) for i in (593, 1235)}


def run(logs, subset=SUB, extra=()):
    files = []
    for k, lines in enumerate(logs):
        fn = os.path.join(TMP, f'log{k}.txt'); open(fn, 'w').write('\n'.join(lines)); files.append(fn)
    args = [sys.executable, ACC, '--jobs', '2'] + (['--subset', subset] if subset else []) + list(extra) + files
    p = subprocess.run(args, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def check(name, logs, accept, subset=SUB, must=None, extra=()):
    global n_ok, n_fail
    rc, out = run(logs, subset, extra)
    good = (rc == 0) == accept and (must is None or re.search(must, out))
    n_ok += bool(good); n_fail += not good
    last = [l for l in out.splitlines() if l.startswith(('BAD', 'SUBSET', 'ACCEPTED', 'NOT ACCEPTED'))]
    print(f"{'ok  ' if good else 'FAIL'} {name}: {'accepted' if rc == 0 else 'rejected'} | {last[0][:110] if last else out[-200:]}")
    if not good: print(out)


def block(lines, idx):
    """indices of the LEAF rows and of the ITEM line of idx"""
    rows = [k for k, l in enumerate(lines) if l.startswith(f'LEAF\t{idx}\t')]
    it = [k for k, l in enumerate(lines) if l.startswith(f'ITEM\t{idx}\t')]
    return rows, it[0]


def forge(lines, idx, edit, item_edit=None):
    """apply edit(list of rows (tab-split)) -> rows to the block of idx; renumber j, fix counts, digest, cover_sha"""
    lines = list(lines); rk, ik = block(lines, idx)
    rows = edit([lines[k].split('\t')[2:] for k in rk])
    for j, r in enumerate(rows): r[1] = str(j)
    rs = ['\t'.join(r) for r in rows]
    c = lines[ik].split('\t'); c[7] = c[8] = str(len(rs)); c[15] = sha(''.join(r + '\n' for r in rs))
    if c[10] == 's_VERIFIED':
        c[16] = sha(f'p cnf {NV[idx]} {len(rs)}\n' + ''.join((' '.join(str(-int(t)) for t in r[2].split()) + ' 0' if r[2] else '0') + '\n' for r in rows))
    if item_edit: item_edit(c)
    new = [f'LEAF\t{idx}\t{r}' for r in rs] + ['\t'.join(c)]
    out = [l for k, l in enumerate(lines) if k not in rk and k != ik]
    return out[:rk[0] if rk else ik] + new + out[rk[0] if rk else ik:]


def sub(lines, pat, rep):
    return [re.sub(pat, rep, l) for l in lines]


def cube_set(r, lits): r = list(r); r[2] = lits; return r


print('== honest logs')
check('honest CnC log, subset 593,1235', [CNC], True, must='SUBSET OK')
check('honest CnC log, closure mode (all 4,620 required)', [CNC], False, subset=None, must=r'missing 4618.*\n(.*\n)*NOT ACCEPTED')
check('GitHub timestamp prefixes', [[f'2026-12-09T05:00:00.1234567Z {l}' for l in CNC]], True)
mid = block(CNC, 593)[0][10]
check('another item printed inside the 593 block', [CNC[:mid] + [l for l in CNC if '\t1235\t' in l] + CNC[mid:]], True)
check('duplicate todo idx deduplicated (one 1235 block)', [CNC], True, must=r'cnc claims 2')

print('== c929_q lines mixed with CnC lines')
check('c929_q 1235 + CnC 593 + CnC 1235 (both kinds, equal sha_cnf)', [QF, CNC], True, must=r'both 1')
rk, ik = block(CNC, 1235)
no1235 = [l for k, l in enumerate(CNC) if k not in rk and k != ik]
check('c929_q 1235 alone + CnC 593', [QF, no1235], True, must=r'c929_q 1, c929_cnc 1')
check('c929_q no-verdict 593 only: 593 missing', [QF], False, must='first missing \\[593\\]')
check('c929_q sha_cnf changed', [sub(QF, '\tc444cf845d5bf022\t', '\tc444cf845d5bf023\t'), CNC], False, must='c929_q')
check('c929_q line SAT', [sub(QF, 's UNSATISFIABLE\ts VERIFIED', 's SATISFIABLE\t-'), CNC], False, must='SAT')
check('c929_q line without items header', [[l for l in QF if not l.startswith('items')], no1235], False, must='header')
check('c929_q fields differ from mkcaseq (Z)', [sub(QF, '\t3,11,12\ts UNSAT', '\t3,11,11\ts UNSAT'), no1235], False)

print('== review tampers on idx 593 (292 leaves)')
check('forge() with no edit (helper sanity: recomputed digest/cover_sha equal the logged ones)', [forge(CNC, 593, lambda R: R)], True)
check('deleted leaf', [forge(CNC, 593, lambda R: R[:17] + R[18:])], False, must=r'\A(?![\s\S]*cover_sha)[\s\S]*leaves do not cover')
check('flipped polarity', [forge(CNC, 593, lambda R: R[:4] + [cube_set(R[4], ' '.join(R[4][2].split()[:-1] + [str(-int(R[4][2].split()[-1]))]))] + R[5:])], False)
def dup_sibling(R):
    a = [r[2].split() for r in R]
    for k in range(len(a) - 1):
        if a[k][:-1] == a[k + 1][:-1] and a[k][-1] == str(-int(a[k + 1][-1])): return R[:k + 1] + [list(R[k])] + R[k + 2:]
    raise SystemExit('no sibling pair')
check('duplicated sibling', [forge(CNC, 593, dup_sibling)], False, must=r'\A(?![\s\S]*cover_sha)[\s\S]*leaves do not cover')
def parent(R):
    a = [r[2].split() for r in R]
    for k in range(len(a) - 1):
        if a[k][:-1] == a[k + 1][:-1] and a[k][-1] == str(-int(a[k + 1][-1])): return R[:k] + [cube_set(R[k], ' '.join(a[k][:-1]))] + R[k + 2:]
check('parent replacing child (sibling deleted, leaf hash kept)', [forge(CNC, 593, parent)], False, must='leaf CNF hash mismatch')
check('shortened cube', [forge(CNC, 593, lambda R: R[:4] + [cube_set(R[4], ' '.join(R[4][2].split()[:-1]))] + R[5:])], False, must='leaf CNF hash')
def foreign(R): R = [list(r) for r in R]; R[5][7] = R[6][7]; return R
check('foreign leaf hash', [forge(CNC, 593, foreign)], False, must='leaf CNF hash mismatch')
check('ITEM-only (no LEAF rows)', [[l for l in CNC if not l.startswith('LEAF\t593\t')]], False, must='no LEAF rows')
check('s_trivial with a non-empty cube (593 -> one row)', [forge(CNC, 593, lambda R: R[:1], lambda c: c.__setitem__(slice(10, 17, 6), ['s_trivial', '-']))], False, must='s_trivial')
check('s_trivial with a non-empty cube (1235)', [forge(CNC, 1235, lambda R: [cube_set(R[0], '5')])], False)
check('literal 0', [forge(CNC, 593, lambda R: R[:4] + [cube_set(R[4], R[4][2] + ' 0')] + R[5:])], False, must='bad literal')
check('out-of-range literal', [forge(CNC, 593, lambda R: R[:4] + [cube_set(R[4], R[4][2] + ' 99999')] + R[5:])], False, must='beyond nv')
check('wrong case header', [sub(CNC, 'case=9-29', 'case=10-32')], False, must='without a valid CNCRUN')
check('wrong flags', [sub(CNC, 'flags=--clsvec --drop pt', 'flags=--clsvec')], False, must='without a valid CNCRUN')
check('wrong items sha in header', [sub(CNC, 'items=149700b205897b43', 'items=149700b205897b44')], False)
check('no run header', [[l for l in CNC if not l.startswith('CNCRUN')]], False)
def reuse(lines):                                  # 1235's block and digest under idx 1236 (its own index-map fields, CNF hash of 1236)
    rk, ik = block(lines, 1235); c = lines[ik].split('\t')
    e = EXP[1236]; c[1] = '1236'; c[3:6] = [str(1236 // 660 + 1), e[6], e[7]]; c[14] = accept929.sha(accept929.genh(e))
    return lines + [l.replace('LEAF\t1235\t', 'LEAF\t1236\t') for l in (lines[k] for k in rk)] + ['\t'.join(c)]
check('digest reuse (1235 leaf log under 1236)', [reuse(CNC)], False, subset='593,1235,1236', must='digest reused')
check('MODEL line', [CNC[:-2] + ['MODEL\t593\t1 2 3'] + CNC[-2:]], False, must='MODEL')
print('== further tampers')
check('SAT leaf row', [forge(CNC, 593, lambda R: R[:3] + [R[3][:3] + ['s SATISFIABLE', '-'] + R[3][5:]] + R[4:])], False, must='SAT leaf')
check('item verdict SAT', [sub(CNC, '\tUNSAT-VERIFIED\t', '\tSAT\t')], False, must='SAT')
check('leaf NOT VERIFIED (digest fixed)', [forge(CNC, 593, lambda R: R[:3] + [R[3][:4] + ['s NOT VERIFIED'] + R[3][5:]] + R[4:])], False)
check('cover_sha changed', [forge(CNC, 593, lambda R: R, lambda c: c.__setitem__(16, '0' * 64))], False, must='cover_sha')
check('ITEM Z changed', [forge(CNC, 593, lambda R: R, lambda c: c.__setitem__(5, '4,7,11'))], False, must='index map')
check('ITEM sha_cnf changed', [forge(CNC, 593, lambda R: R, lambda c: c.__setitem__(14, '0' * 64))], False, must='sha_cnf')
check('digest not recomputed after a deleted leaf', [[l for l in CNC if not l.startswith('LEAF\t593\tCUBE\t17\t')]], False, must='leaves/verified|digest')
check('item verdict OPEN: not evidence', [sub(CNC, '(ITEM\t593\t.*)\tUNSAT-VERIFIED\t', r'\1\tOPEN\t')], False, must='first missing \\[593\\]')
check('extra contradictory cube', [forge(CNC, 593, lambda R: R + [cube_set(R[0], R[0][2] + ' ' + str(-int(R[0][2].split()[0])))])], False, must='variable twice')

print('== second review: scopes, idx form, damaged honest logs')
HDR = next(l for l in CNC if l.startswith('CNCRUN')); QH = next(l for l in QF if l.startswith('items'))
B593 = [l for l in CNC if l.startswith(('LEAF\t593\t', 'ITEM\t593\t'))]; B1235 = [l for l in CNC if l.startswith(('LEAF\t1235\t', 'ITEM\t1235\t'))]
fw = str.maketrans('0123456789', '０１２３４５６７８９')
check('fullwidth digits as idx', [[HDR] + [re.sub(r'^(LEAF|ITEM)\t593\t', lambda m: m.group(1) + '\t' + '593'.translate(fw) + '\t', l) for l in B593] + B1235], False, must='damaged')
check('leading-zero idx 0593', [[HDR] + [re.sub(r'^(LEAF|ITEM)\t593\t', r'\1\t0593\t', l) for l in B593] + B1235], False, must='damaged')
check('rejected CNCRUN, then valid c929_q header, then CnC blocks', [[HDR.replace('flags=--clsvec --drop pt', 'flags=--clsvec'), QH] + B593 + B1235], False, must='without a valid CNCRUN')
check('valid CNCRUN, then rejected c929_q header, then CnC blocks', [[HDR, QH.replace('4620', '4621')] + B593 + B1235], False, must='without a valid CNCRUN')
check('valid c929_q header, then rejected CNCRUN, then c929_q line', [[QH, HDR.replace('items=149700b205897b43', 'items=0000000000000000')] + [l for l in QF if l.startswith('ITEM\t1235')], no1235], False, must='without a valid items header')
check('LEAF rows in one file, ITEM line in another', [[HDR] + B593[:-1] + B1235, [HDR, B593[-1]]], False, must='no LEAF rows')
check('c929_q line after a CNCRUN header only', [[HDR] + [l for l in QF if l.startswith('ITEM\t1235')] + B593], False, must='without a valid items header')
check('rejected header inside the 593 block', [[HDR] + B593[:50] + [HDR.replace('items=149700b205897b43', 'items=0000000000000000')] + B593[50:] + B1235], False)
check('header with a duplicate key', [[HDR + '\tcase=9-29'] + B593 + B1235], False, must='without a valid CNCRUN')
check('CRLF line endings', [[l + '\r' for l in CNC]], True)
check('UTF-8 BOM at the start of the file (GitHub log download)', [['﻿' + HDR] + B593 + B1235], True)
check('same log twice', [CNC, CNC], True)
check('accepted block, then an OPEN block for 593', [[HDR] + B593 + B593[:-1] + [B593[-1].replace('\tUNSAT-VERIFIED\t', '\tOPEN\t')] + B1235], True)
check('c929_q UNSAT + NOT VERIFIED: WARN, not evidence', [[QH] + [l.replace('s UNSATISFIABLE\ts VERIFIED', 's UNSATISFIABLE\ts NOT VERIFIED') for l in QF if l.startswith('ITEM\t1235')], no1235], False, must=r'WARN .*NOT VERIFIED[\s\S]*first missing \[1235\]')
check('c929_q UNSAT + NOT VERIFIED next to CnC evidence: accepted, WARN', [[QH] + [l.replace('s UNSATISFIABLE\ts VERIFIED', 's UNSATISFIABLE\ts NOT VERIFIED') for l in QF if l.startswith('ITEM\t1235')], CNC], True, must='WARN .*NOT VERIFIED')
trunc = CNC[:-2] + [B593[3][:40]]                     # job cancelled while printing: last line cut (LEAF and ITEM variants)
check('truncated last LEAF line + a complete log: accepted, orphan row', [trunc, CNC], True, must='orphan LEAF rows 1')
check('truncated last ITEM line + a complete log: accepted, WARN', [[HDR] + B593[:-1] + [B593[-1][:200]], CNC], True, must='WARN .*fields')
check('truncated last ITEM line alone: 593 missing', [[HDR] + B593[:-1] + [B593[-1][:200]] + B1235], False, must=r'first missing \[593\]')
k = CNC.index(next(l for l in CNC if l.startswith('LEAF\t1235\t'))); L = CNC[k]
split = CNC[:k] + [L[:30], 'xargs: bash: terminated by signal 9' + L[30:]] + CNC[k + 1:]   # stray stderr line splits a LEAF row
check('stray stderr splits a LEAF row + a clean log: accepted, WARN', [split, CNC], True, must='WARN .*digest')
check('stray stderr splits a LEAF row alone: 1235 missing', [split], False, must=r'first missing \[1235\]')
check('SAT leaf in a damaged line is still BAD', [CNC[:-2] + ['LEAF\t593\tCUBE\t0\t1\ts SATISFIABLE'], CNC], False, must='SAT')
check('MODEL after stray text is still BAD', [CNC[:-2] + ['xargs: MODEL\t593\t1 2 3'], CNC], False, must='MODEL')

print('== todo mode')
todo = os.path.join(TMP, 'todo.txt')
rc, out = run([CNC], subset=None, extra=('--todo', todo, '--no-rehash'))
t = open(todo).read().split(); ok = t == ['0-592', '594-1234', '1236-4619']
n_ok += ok; n_fail += not ok; print(f"{'ok  ' if ok else 'FAIL'} todo (no rehash): {' '.join(t)} | {out.splitlines()[-2]}")

print('== cover DPLL speed (path-order branching)')
import random
rnd = random.Random(5); cubes = [()]
for depth in range(12): cubes = [q + (s * (depth + 1),) for q in cubes for s in (1, -1)]
big = []
for q in cubes:                                    # re-cube 35% of the leaves 4 levels deeper, as cnc_item.sh flattens them
    if rnd.random() < 0.35: big += [q + tuple(s * v for s, v in zip(signs, range(100, 104))) for signs in itertools.product((1, -1), repeat=4)]
    else: big.append(q)
t0 = time.time(); okc = accept929.covers(big); t1 = time.time() - t0
del big[rnd.randrange(len(big))]; okd = not accept929.covers(big)
ok = okc and okd and t1 < 10; n_ok += ok; n_fail += not ok
print(f"{'ok  ' if ok else 'FAIL'} {len(big) + 1} leaves: covers {okc} in {t1:.2f} s; one leaf deleted: rejected {okd}")

shutil.rmtree(TMP)
print(f'{n_ok} passed, {n_fail} failed'); sys.exit(1 if n_fail else 0)
