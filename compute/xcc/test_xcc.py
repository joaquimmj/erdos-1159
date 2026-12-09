#!/usr/bin/env python3
"""Tests of the xcc route (compute/xcc/NOTE.md).  Run from the repo root:  python3 compute/xcc/test_xcc.py [--skip-long]
  (0) item index map: mkcaseq.py 9 29 sha = compute/x929/items.sha = compute/c929_q/items.sha
  (a) dcnf.py CNF == the CNF xccl writes from an independently built xcc input (byte-identical), == an independent
      clause SET built here; xccl's own check accepts the dcnf file and rejects mutated files (exit 5); dcnf rejects
      rows inconsistent with (k, s); items: 8-26 #0, 9-29 #0, #2417, #4619, middle items of 7-25, 8-27, 11-34
  (e) relaxation, mechanically: every clause of the dcnf CNF of 8-26 #0, and every unit and column clause plus 3,000 random
      line clauses of 9-29 #2417, is refuted by unit propagation in the allt4q item CNF (harditems/genh.py ... --clsvec
      --drop pt), i.e. is a consequence of it (the line block is the same in every item);
      control: clauses that are not consequences are not refuted
  (b) positive control, Klein's PG(2,11) set: q = 11 case (k, s) = (4, 21), P0 type 4,0,4, pencil rep 6 (0-based) of the
      wave-2 split = M 5,9 / T 2,3,10 / B2 - / B3 4,6,7,8, t = 2, Z in {1,8,10}, {2,4,6}, {4,6,8}, {6,8,10} (the four
      kissat models of that split): run_item.sh gives RELAXED-SAT and a MODEL line, src/verify.py OK
  (c) negative controls on a small LRAT refutation (q = 11 item with Z = 1,2,3): intact proof c VERIFIED, without
      deletions c VERIFIED; dropped hint, flipped literal, truncated proof, CNF of another item, CNF with one clause
      removed: all c NOT VERIFIED
  (d) end to end: run_item.sh on 8-26 #0 and 9-29 #2417 (--skip-long: 8-26 #0 only), run.sh with a todo.txt and with
      BUDGET < 0, accept.py --subset ACCEPTED on that output; tampered logs NOT ACCEPTED"""
import hashlib, itertools, os, random, re, subprocess, sys, tempfile
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(R)
sys.path.insert(0, 'compute/xcc'); import dcnf
SKIP_LONG = '--skip-long' in sys.argv
W = tempfile.mkdtemp(prefix='test_xcc_')
XB = os.environ.get('XB') or os.path.join(W, 'bin')
fails = []

def check(cond, msg):
    print(('ok   ' if cond else 'FAIL ') + msg, flush=True)
    if not cond: fails.append(msg)

def sh(cmd, **kw):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, executable='/bin/bash', **kw)

# ---------------- tools ----------------
env = dict(os.environ, XB=XB)
r = sh('source compute/xcc/tools.sh && echo "XCCL=$XCCL" && echo "LRAT=$LRAT"', env=env)
TOOLS = [l for l in r.stdout.splitlines() if l.startswith('TOOLS')]
XCCL = re.search(r'XCCL=(\S+)', r.stdout).group(1); LRAT = re.search(r'LRAT=(\S+)', r.stdout).group(1)
for l in TOOLS: print(l)
check(r.returncode == 0 and len(TOOLS) == 3, 'tools.sh builds xccl and the pinned lrat-check')
env.update(XCCL=XCCL, LRAT=LRAT)

# ---------------- (0) index map ----------------
h = hashlib.sha256(sh('python3 compute/allt4q/mkcaseq.py 9 29').stdout.encode()).hexdigest()[:16]
check(h == open('compute/x929/items.sha').read().strip() == open('compute/c929_q/items.sha').read().strip(),
      f'(0) 9-29 item map sha {h} = x929/items.sha = c929_q/items.sha')

# ---------------- (a) CNF identity ----------------
def xcc_input(p, k, row):
    """xcc input format, written here from the row (as wave2 mkcol2.py)"""
    ty, M, T, B2, B3, t, Z = row
    c = [None] * p; c[0] = c[1] = 3
    for sz, part in ((3, M), (0, T), (1, B2), (2, B3)):
        for m in ([] if part == '-' else part.split(',')): c[int(m)] = sz
    fin = [(0, 0), (0, 1), (0, int(t))] + [(1, int(z)) for z in Z.split(',')]
    forb = [(mu, 0) for mu in range(1, p)]
    return '\n'.join([f'{p} {k}', ' '.join(map(str, c)), str(len(fin))] + [f'{a} {b}' for a, b in fin] +
                     [str(len(forb))] + [f'{a} {b}' for a, b in forb] + ['1']) + '\n', c, fin, forb

def clause_set(p, c, fin, forb):
    """the direct CNF as a set of sorted clauses (independent of both builders: itertools lex order, sets)"""
    X = lambda mu, z: mu * p + z + 1; cl = set()
    for a in fin: cl.add((X(*a),))
    for a in forb: cl.add((-X(*a),))
    for a in range(p):
        for b in range(p):
            pts = [X(mu, (a * mu + b) % p) for mu in range(p)]
            cl.add(tuple(sorted(pts)))
            for s in itertools.combinations(pts, 5): cl.add(tuple(sorted(-v for v in s)))
    for mu in range(p):
        col = [X(mu, z) for z in range(p)]
        for s in itertools.combinations(col, c[mu] + 1): cl.add(tuple(sorted(-v for v in s)))
        for s in itertools.combinations(col, p + 1 - c[mu]): cl.add(tuple(sorted(s)))
    return cl

def parse(text):
    out = []
    for l in text.split('\n'):
        if l and l[0] not in 'cp': out.append(tuple(sorted(map(int, l.split()[:-1]))))
    return out

items_a = [(8, 26, 0), (9, 29, 0), (9, 29, 2417), (9, 29, 4619)]
for k, s in ((7, 25), (8, 27), (11, 34)):
    items_a.append((k, s, len(dcnf.rows(k, s)) // 2))
ROWS = {}
for k, s, i in items_a:
    row = dcnf.rows(k, s)[i]; assert int(row[0]) == i; row = row[1:]; ROWS[(k, s, i)] = row
    text = dcnf.build(13, k, s, *row)
    f = os.path.join(W, f'd_{k}{s}_{i}.cnf'); open(f, 'w').write(text)
    inp, c, fin, forb = xcc_input(13, k, row)
    g = os.path.join(W, f'x_{k}{s}_{i}.cnf')
    rx = subprocess.run([XCCL, '-w', g, '-n'], input=inp, capture_output=True, text=True)
    same = rx.returncode == 0 and open(g).read() == text
    cls = parse(text); E = clause_set(13, c, fin, forb)
    rn = subprocess.run([XCCL, '-n', f], capture_output=True, text=True)
    check(same and set(cls) == E and rn.returncode == 0,
          f'(a) {k}-{s} #{i} {row}: dcnf == xccl -w (bytes), == clause set ({len(cls)} clauses, {len(E)} distinct: forbidden units repeat the AtMost-0 units of tangent columns), xccl -n accepts; sha {dcnf.sha16(text)}')
# mutations of one dcnf file are rejected by xccl's check
k, s, i = 9, 29, 2417; text = open(os.path.join(W, f'd_{k}{s}_{i}.cnf')).read(); L = text.split('\n')
muts = {'one literal changed': L[:500] + [L[500].replace('-', '', 1)] + L[501:],
        'two clauses swapped': L[:2] + [L[3], L[2]] + L[4:],
        'clause dropped': L[:2] + L[3:],
        'header column size changed': [L[0].replace('c=3,3,0', 'c=3,3,1', 1)] + L[1:],
        'clause appended': L[:-1] + ['1 2 0', '']}
for name, ml in muts.items():
    f = os.path.join(W, 'mut.cnf'); open(f, 'w').write('\n'.join(ml))
    rc = subprocess.run([XCCL, '-n', f], capture_output=True, text=True).returncode
    check(rc in (1, 5), f'(a) xccl -n rejects a CNF with {name} (exit {rc})')
for bad in [('4,1,0', '5,6,7,9,10,11,12', '2,3,8', '4', '-', '3', '9,10,12', 30),      # wrong s
            ('4,1,0', '5,6,7,9,10,11', '2,3,8,12', '4', '-', '3', '9,10,12', 29),      # wrong pencil sizes
            ('4,1,0', '5,6,7,9,10,11,12', '2,3,8', '4', '-', '1', '9,10,12', 29),      # t = 1
            ('4,1,0', '5,6,7,9,10,11,12', '2,3,8', '4', '-', '3', '10,9,12', 29)]:     # Z not sorted
    try: dcnf.build(13, 9, bad[7], *bad[:7]); rej = False
    except AssertionError: rej = True
    check(rej, f'(a) dcnf rejects inconsistent row {bad}')

# ---------------- (e) relaxation by unit propagation in the item CNF ----------------
class UP:
    def __init__(s, nv, cls):
        s.val = [0] * (nv + 1); s.trail = []; s.cls = [list(c) for c in cls]; s.watch = {}
        units = []
        for ci, c in enumerate(s.cls):
            if len(c) == 1: units.append(c[0]); continue
            for l in c[:2]: s.watch.setdefault(l, []).append(ci)
        s.ok = all(s.assign(u) for u in units) and s.prop(0)
        s.base = len(s.trail)
    def lv(s, l):
        v = s.val[abs(l)]; return v if l > 0 else -v
    def assign(s, l):
        v = s.lv(l)
        if v: return v == 1
        s.val[abs(l)] = 1 if l > 0 else -1; s.trail.append(l); return True
    def prop(s, qh):
        tr = s.trail
        while qh < len(tr):
            nl = -tr[qh]; qh += 1
            ws = s.watch.get(nl)
            if not ws: continue
            keep = []; i = 0
            while i < len(ws):
                ci = ws[i]; i += 1; c = s.cls[ci]
                if c[0] == nl: c[0], c[1] = c[1], c[0]
                if s.lv(c[0]) == 1: keep.append(ci); continue
                for j in range(2, len(c)):
                    if s.lv(c[j]) != -1:
                        c[1], c[j] = c[j], c[1]; s.watch.setdefault(c[1], []).append(ci); break
                else:
                    keep.append(ci)
                    if s.lv(c[0]) == -1:
                        keep.extend(ws[i:]); s.watch[nl] = keep; return False
                    s.assign(c[0])
            s.watch[nl] = keep
        return True
    def refutes(s, lits):
        q = len(s.trail); res = None
        for l in lits:
            if not s.assign(l): res = True; break
        if res is None: res = not s.prop(q)
        for l in s.trail[s.base:]: s.val[abs(l)] = 0
        del s.trail[s.base:]
        return res

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x: inv = pow(x, -1, p); return tuple(y * inv % p for y in v)

PTS = sorted({norm(v, 13) for v in itertools.product(range(13), repeat=3) if any(v)})
GV = {P: j + 1 for j, P in enumerate(PTS)}                     # variable of a point in gen_cube / genh numbering
for k, s, i in [(8, 26, 0), (9, 29, 2417)]:
    ty, M, T, B2, B3, t, Z = ROWS[(k, s, i)]
    out = sh(f'python3 compute/harditems/genh.py 13 {k} {s} --p0type {ty} --l1 {t} --l2 {Z} --p0 {M} --pencil "{M};{T};{B2};{B3}" --clsvec --drop pt').stdout
    cls, nv = [], 0
    for l in out.split('\n'):
        if l.startswith('p '): nv = int(l.split()[2])
        elif l and l[0] != 'c': cls.append([int(x) for x in l.split()[:-1]])
    up = UP(nv, cls)
    m = lambda lit: (1 if lit > 0 else -1) * GV[(1, (abs(lit) - 1) // 13, (abs(lit) - 1) % 13)]
    dcls = [list(map(int, l.split()[:-1])) for l in open(os.path.join(W, f'd_{k}{s}_{i}.cnf')).read().split('\n')[2:] if l]
    nu = 18; nline = 169 * 1288
    sel = list(range(nu)) + list(range(nu + nline, len(dcls)))
    if (k, s, i) == (8, 26, 0): sel = list(range(len(dcls)))   # every clause (the line block is item-independent)
    else: random.seed(k * 100 + i); sel += random.sample(range(nu, nu + nline), 3000)
    good = all(up.refutes([-m(l) for l in dcls[j]]) for j in sel)
    ctrl = [[m(0 * 13 + 5 + 1)], [m(1 * 13 + 4 + 1)], [m(2 * 13 + 1 + 1)]]  # (1,0,5), (1,1,4), (1,2,1) in S
    ctrl_ok = not any(up.refutes([-l for l in c]) for c in ctrl)
    check(up.ok and good and ctrl_ok, f'(e) {k}-{s} #{i}: {len(sel)} of {len(dcls)} dcnf clauses (all units and columns; all or 3000 random line clauses) '
          f'refuted by UP in the genh item CNF ({nv} vars, {len(cls)} clauses); 3 non-consequences not refuted')

# ---------------- (b) Klein positive control ----------------
for Z in ('1,8,10', '2,4,6', '4,6,8', '6,8,10'):
    r = sh(f'P=11 bash compute/xcc/run_item.sh 4 21 K{Z} 4,0,4 5,9 2,3,10 - 4,6,7,8 2 {Z}', env=env)
    x = [l.split('\t') for l in r.stdout.splitlines() if l.startswith('XITEM')]
    mod = [l for l in r.stdout.splitlines() if l.startswith('MODEL')]
    ver = [l for l in r.stdout.splitlines() if l.startswith('RSOL-VERIFY')]
    pts = set(mod[0].split('\t')[3].strip(';').split(';')) if mod else set()
    nf = {'0 0 1', '1 0 0', '1 0 1', '1 0 2'} | {f'1 1 {z}' for z in Z.split(',')}
    check(len(x) == 1 and x[0][7] == 'RELAXED-SAT' and x[0][10] == 'c NOT VERIFIED' and len(mod) == 1 and ver and
          ver[0].rstrip().endswith('OK') and len(pts) == 21 and nf <= pts,
          f'(b) Klein q=11 (4,21) rep 6 t=2 Z={Z}: RELAXED-SAT, MODEL of 21 points in normal form, verify.py OK')

# ---------------- (c) negative controls ----------------
def lrat(cnf, proof):
    r = subprocess.run([LRAT, cnf, proof], capture_output=True, text=True)
    v = [l for l in r.stdout.splitlines() if l in ('c VERIFIED', 'c NOT VERIFIED')]
    return v[0] if v else '-'
cA, cB = os.path.join(W, 'k123.cnf'), os.path.join(W, 'k124.cnf')
open(cA, 'w').write(dcnf.build(11, 4, 21, '4,0,4', '5,9', '2,3,10', '-', '4,6,7,8', '2', '1,2,3'))
open(cB, 'w').write(dcnf.build(11, 4, 21, '4,0,4', '5,9', '2,3,10', '-', '4,6,7,8', '2', '1,2,4'))
pf = os.path.join(W, 'k123.lrat')
rc = subprocess.run([XCCL, cA], stdout=open(pf, 'w'), stderr=subprocess.DEVNULL).returncode
P = open(pf).read().split('\n')[:-1]
adds = [j for j, l in enumerate(P) if ' d ' not in l]
print(f'     small proof: {len(adds)} lemmas, {len(P)} lines, xccl exit {rc}')
def variant(lines, name):
    f = os.path.join(W, name); open(f, 'w').write('\n'.join(lines) + '\n'); return f
j = adds[len(adds) // 2]
while ' d ' in P[j] or len(P[j].split(' 0 ')[1].split()) < 3: j += 1                     # a lemma with >= 2 hints
lits, hints = P[j].split(' 0 ')[0].split()[1:], P[j].split(' 0 ')[1].split()
drop_hint = P[:j] + [P[j].split(' 0 ')[0] + ' 0 ' + ' '.join(hints[1:])] + P[j + 1:]
j2 = adds[len(adds) // 3]
while ' d ' in P[j2] or len(P[j2].split(' 0 ')[0].split()) < 3: j2 += 1                   # a lemma with >= 2 literals
f2 = P[j2].split(' 0 ')[0].split(); f2[1] = str(-int(f2[1]))
flip = P[:j2] + [' '.join(f2) + ' 0 ' + P[j2].split(' 0 ')[1]] + P[j2 + 1:]
L = open(cA).read().split('\n')
dropcl = L[:2] + L[3:]
cases = [('intact proof', cA, P, 'c VERIFIED'),
         ('proof without deletion lines', cA, [l for l in P if ' d ' not in l], 'c VERIFIED'),
         ('one hint dropped', cA, drop_hint, 'c NOT VERIFIED'),
         ('one literal flipped', cA, flip, 'c NOT VERIFIED'),
         ('truncated (last 10 lines removed)', cA, P[:-10], 'c NOT VERIFIED'),
         ('the empty-clause lemma removed (last addition line)', cA, P[:adds[-1]] + P[adds[-1] + 1:], 'c NOT VERIFIED'),
         ('CNF of another item (Z = 1,2,4)', cB, P, 'c NOT VERIFIED'),
         ('CNF with its first clause removed', variant(dropcl, 'drop.cnf'), P, 'c NOT VERIFIED')]
for name, cnf, lines, want in cases:
    got = lrat(cnf, variant(lines, 'v.lrat'))
    check(got == want, f'(c) {name}: {got}')

# ---------------- (d) end to end + acceptance ----------------
log = os.path.join(W, 'e2e.log')
with open(log, 'w') as fo:
    fo.write('\n'.join(TOOLS) + '\n')
    for k, s, i in [(8, 26, 0)] + ([] if SKIP_LONG else [(9, 29, 2417)]):
        row = ROWS[(k, s, i)]
        r = sh(f'bash compute/xcc/run_item.sh {k} {s} {i} ' + ' '.join(row), env=env)
        fo.write(r.stdout); print('     ' + r.stdout.strip().replace('\n', '\n     '))
        x = [l.split('\t') for l in r.stdout.splitlines() if l.startswith('XITEM')]
        check(len(x) == 1 and x[0][7] == 'UNSAT' and x[0][10] == 'c VERIFIED' and x[0][8] == dcnf.sha16(open(os.path.join(W, f'd_{k}{s}_{i}.cnf')).read()),
              f'(d) run_item.sh {k}-{s} #{i}: UNSAT, c VERIFIED, logged sha = dcnf sha')
def acc(k, s, files, extra=''):
    r = sh(f'python3 compute/xcc/accept.py {k} {s} {" ".join(files)} {extra}')
    return r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr
check(acc(8, 26, [log], '--subset 0').startswith('ACCEPTED (SUBSET'), '(d) accept.py 8 26 --subset 0: ACCEPTED (SUBSET ...)')
if not SKIP_LONG:
    check(acc(9, 29, [log], '--subset 2417').startswith('ACCEPTED (SUBSET'), '(d) accept.py 9 29 --subset 2417: ACCEPTED (SUBSET ...)')
check(acc(8, 26, [log]) == 'NOT ACCEPTED', '(d) accept.py 8 26 without --subset: NOT ACCEPTED (items missing)')
txt = open(log).read(); xl = [l for l in txt.splitlines() if l.startswith('XITEM\t8-26\t0\t')][0]; c = xl.split('\t')
def tamper(name, new):
    f = os.path.join(W, 'tam.log'); open(f, 'w').write(new)
    check(acc(8, 26, [f], '--subset 0') == 'NOT ACCEPTED', f'(d) tampered log ({name}): NOT ACCEPTED')
tamper('CNF sha changed', txt.replace(xl, '\t'.join(c[:8] + ['0' * 16] + c[9:])))
tamper('lrat verdict changed', txt.replace(xl, '\t'.join(c[:10] + ['c NOT VERIFIED'] + c[11:])))
tamper('Z changed', txt.replace(xl, '\t'.join(c[:6] + ['1,2,4'] + c[7:])))
tamper('no TOOLS line', '\n'.join(l for l in txt.splitlines() if not l.startswith('TOOLS')) + '\n')
tamper('extra RELAXED-SAT line', txt + '\t'.join(c[:7] + ['RELAXED-SAT'] + c[8:]) + '\n')
tamper('extra MODEL line', txt + 'MODEL\t8-26\t0\t0 0 1;\n')
tamper('duplicate with another sha', txt + '\t'.join(c[:8] + ['f' * 16] + c[9:]) + '\n')
tamper('verdict TIMEOUT only', '\n'.join(TOOLS) + '\n' + '\t'.join(c[:7] + ['TIMEOUT'] + c[8:]) + '\n')
# run.sh with a todo.txt (item 0 of 8-26) and with BUDGET < 0
d = os.path.join(W, 'x826'); os.makedirs(d)
open(os.path.join(d, 'items.sha'), 'w').write(hashlib.sha256(sh('python3 compute/allt4q/mkcaseq.py 8 26').stdout.encode()).hexdigest()[:16] + '\n')
open(os.path.join(d, 'todo.txt'), 'w').write('0\n')
r = sh(f'CASE=8-26 DIR={d} PAR=1 bash compute/xcc/run.sh 0 1', env=dict(env, XB=os.path.join(W, 'bin2')))
f = os.path.join(W, 'run.log'); open(f, 'w').write(r.stdout)
check('1 unsat-verified' in r.stdout and acc(8, 26, [f], '--subset 0').startswith('ACCEPTED (SUBSET'),
      '(d) run.sh 8-26 with todo.txt "0": 1 unsat-verified, accept.py --subset 0 ACCEPTED')
open(os.path.join(d, 'todo.txt'), 'w').write('0-3\n')
r = sh(f'CASE=8-26 DIR={d} PAR=2 BUDGET=-1 bash compute/xcc/run.sh 1 2', env=dict(env, XB=os.path.join(W, 'bin2')))
check(r.stdout.count('NOT-STARTED') == 2 and '2 not started' in r.stdout, '(d) run.sh BUDGET=-1, chunk 1/2 of todo 0-3: 2 NOT-STARTED lines')
open(os.path.join(d, 'items.sha'), 'w').write('0123456789abcdef\n')
r = sh(f'CASE=8-26 DIR={d} bash compute/xcc/run.sh 0 1', env=dict(env, XB=os.path.join(W, 'bin2')))
check('ITEM-LIST MISMATCH' in r.stdout and 'XITEM' not in r.stdout, '(d) run.sh aborts on a wrong items.sha')

print(f'work dir {W}')
print('ALL TESTS PASSED' if not fails else f'{len(fails)} TEST(S) FAILED')
sys.exit(1 if fails else 0)
