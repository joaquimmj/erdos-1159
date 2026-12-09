#!/usr/bin/env python3
"""Merged acceptance of case 9-29 (all t4, kept P0 types, --clsvec --drop pt) over the job logs of BOTH runs:
  c929_q   (compute/allt4q/run_case.sh: one kissat run + drat-trim per item; 15-field ITEM lines) and
  c929_cnc (compute/harditems/run_cnc.sh: cube-and-conquer; LEAF rows + 17-field ITEM lines).
Stdlib only. Job logs may carry the GitHub timestamp prefix ("2026-...Z "), which is stripped.

Index map: `compute/allt4q/mkcaseq.py 9 29` (4,620 rows) must have sha256/16 = items.sha (= ../c929_q/items.sha), and
reps.txt must agree with it (rep r = idx // 660 + 1 has the (M, T, B2, B3) of the row). An idx is ACCEPTED by either
  (Q) a c929_q line `ITEM idx type M T B2 B3 t Z 's UNSATISFIABLE' 's VERIFIED' solve check sha_cnf sha_proof` whose
      fields 1..8 equal the mkcaseq row, after an `items 9-29: 4620 lines, sha <items.sha> (expected <items.sha>)` header;
  (C) a c929_cnc line `ITEM idx 9-29 rep l1 Z UNSAT-VERIFIED leaves verified recubed cover solve check wasted sha_cnf
      digest cover_sha` after a `CNCRUN case=9-29 type=4,1,0 flags=--clsvec --drop pt items=<items.sha> reps=<sha16 of
      reps.txt> ...` header, with its LEAF rows (the `LEAF idx <row>` lines of that idx since the previous ITEM line of
      that idx or the previous header) such that: rep, l1, Z match the row; leaves = verified = number of rows; digest =
      sha256 of exactly those rows (each + "\\n") and used by no other idx; every row `CUBE j lits 's UNSATISFIABLE'
      's VERIFIED' ms ms sha256`, j = 0, 1, ..., lits canonical nonzero integers with |l| <= nv, no variable twice;
      cover s_trivial: one row with the empty cube; cover s_VERIFIED: cover_sha = sha256 of the cover CNF rebuilt from
      the rows ("p cnf nv n" + negated cubes) and the cubes cover the whole space (independent complete DPLL, branching
      in path order); and, after the rebuild below, every leaf sha256 = sha256("p cnf nv nc+k" + body + units).
Every item with evidence is rebuilt with genh.py (args of the mkcaseq row, --clsvec --drop pt): (Q) sha_cnf = its
sha256/16, (C) sha_cnf = its sha256; leaf hashes use the body of the rebuilt CNF (lines that are not comments, header or
empty), hashed once per cube length k. If both kinds exist for an idx their sha_cnf must agree.
BAD (blocks acceptance): any MODEL/MODELCHECK line, any SAT verdict (c929_q 's SATISFIABLE', CnC verdict SAT, a LEAF row
's SATISFIABLE'), a claim outside a valid run header (any header line closes the scope of both kinds), and any check of a
well-formed claim failing: index map fields, and for CnC, once the digest binds the rows to the ITEM line, every check
of the rows, the cover and the rebuilt hashes.
Damaged (WARN, not evidence, not BAD; e.g. a line cut by a cancelled job or split by stray stderr): a LEAF/ITEM line with
a non-canonical idx (ASCII digits, no leading zero), an ITEM line with the wrong number of fields, an unrecognised ITEM
line, a CnC claim whose LEAF rows do not match its counts and digest, or whose hash fields are not hex.
Not evidence (the idx stays to do): NOT-STARTED, OPEN, no verdict, drat-trim '-' / NOT VERIFIED / timeout; a c929_q line
's UNSATISFIABLE' + 's NOT VERIFIED' is counted separately and printed as WARN (proof rejected: tool fault).
Prints ACCEPTED only if all 4,620 idx are accepted and nothing is BAD.

usage: python3 compute/c929_cnc/accept929.py [--jobs n] [--todo FILE [--no-rehash]] [--subset LIST] <job logs...>
  --todo FILE  write the idx without accepted evidence (ranges a-b, for compute/c929_cnc/todo.txt) to FILE;
               --no-rehash (only with --todo) skips the CNF rebuild (faster, for re-dispatch only)
  --subset L   TESTING ONLY: require only the idx in L (comma-separated idx / ranges a-b); never prints ACCEPTED"""
import hashlib, itertools, os, re, subprocess, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__)); COMP = os.path.dirname(HERE)
K, S, CASE, TYPE, FLAGS = 9, 29, '9-29', '4,1,0', '--clsvec --drop pt'
GENH = os.path.join(COMP, 'harditems', 'genh.py'); MKCASEQ = os.path.join(COMP, 'allt4q', 'mkcaseq.py')
TS = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z ')
LIT = re.compile(r'-?[1-9][0-9]*\Z'); IDX = re.compile(r'(?:0|[1-9][0-9]*)\Z'); HEX16 = re.compile(r'[0-9a-f]{16}\Z'); HEX64 = re.compile(r'[0-9a-f]{64}\Z')
QHDR = re.compile(r'items (\d+-\d+): (\d+) lines, sha ([0-9a-f]+) \(expected ([0-9a-f]+)\)\Z')
DPLL_BUDGET = 20_000_000
sha = lambda b: hashlib.sha256(b).hexdigest()


def parse_list(s):
    out = set()
    for t in s.replace(',', ' ').split():
        a, _, b = t.partition('-'); out.update(range(int(a), int(b or a) + 1))
    return out


def ranges(xs):
    xs = sorted(xs); out = []; k = 0
    while k < len(xs):
        m = k
        while m + 1 < len(xs) and xs[m + 1] == xs[m] + 1: m += 1
        out.append(str(xs[k]) if m == k else f'{xs[k]}-{xs[m]}'); k = m + 1
    return out


def case_binding():
    """(rows of mkcaseq 9 29, items sha16, reps sha16, problems)"""
    probs = []
    txt = subprocess.run([sys.executable, MKCASEQ, str(K), str(S)], capture_output=True, check=True).stdout
    h = sha(txt)[:16]; want = open(os.path.join(HERE, 'items.sha')).read().strip()
    if h != want: probs.append(f'mkcaseq {K} {S} sha {h} != items.sha {want}')
    sys.path.insert(0, os.path.join(COMP, 'allt4p')); from mkcasep import plan
    if plan(K, S)[1] == 'plan':                                    # dropped P0 types need PLAN VERIFIED (allt4q/accept.py)
        tp = os.path.join(COMP, 'typeprune')
        out = subprocess.run([sys.executable, os.path.join(tp, 'check_ranges.py'), os.path.join(tp, 'plan_t4.txt'), CASE],
                             capture_output=True, text=True).stdout.strip().splitlines()
        if not (out and out[0].endswith('PLAN VERIFIED') and out[-1] == 'ALL PLANS VERIFIED'): probs.append('t4 plan not verified')
    q = os.path.join(COMP, 'c929_q', 'items.sha')
    if not os.path.exists(q): probs.append('c929_q/items.sha missing')
    elif open(q).read().strip() != want: probs.append('c929_q/items.sha differs from c929_cnc/items.sha')
    rows = [l.split('\t') for l in txt.decode().split('\n') if l]
    rb = open(os.path.join(HERE, 'reps.txt'), 'rb').read()
    reps = [l.split() for l in rb.decode().split('\n') if l.strip()]
    Zs = [','.join(map(str, z)) for z in itertools.combinations(range(1, 13), 3)]
    if len(rows) != len(reps) * 660: probs.append(f'{len(rows)} mkcaseq rows != 660 * {len(reps)} reps')
    for r in rows:
        i = int(r[0]); g, z = divmod(i, 220); rp, j = divmod(g, 3)
        if r[0] != str(i) or r[1] != TYPE or rp >= len(reps) or r[2:6] != reps[rp] or r[6] != str((2, 3, 4)[j]) or r[7] != Zs[z]:
            probs.append(f'mkcaseq row {i} does not match reps.txt / the run_cnc index formula'); break
    return rows, want, sha(rb)[:16], probs


class Bad(Exception): pass


def covers(cubes):
    """True iff every total assignment satisfies some cube, i.e. the negated cubes alone are UNSAT (complete DPLL;
    branches on the first literal of the first cube: the root-to-leaf order of the logged cubes)."""
    st, budget = [cubes], DPLL_BUDGET
    while st:
        cs = st.pop(); budget -= 1
        if budget < 0: raise Bad('cover check budget exceeded')
        if not cs: return False
        if any(not q for q in cs): continue
        v = abs(cs[0][0])
        st.append([tuple(l for l in q if l != v) for q in cs if -v not in q])
        st.append([tuple(l for l in q if l != -v) for q in cs if v not in q])
    return True


def genh(row):
    i, ty, M, T, B2, B3, t, Z = row
    return subprocess.run([sys.executable, GENH, '13', str(K), str(S), '--p0type', ty, '--l1', t, '--l2', Z, '--p0', M,
                           '--pencil', f'{M};{T};{B2};{B3}'] + FLAGS.split(), check=True, capture_output=True).stdout


def check_item(args):
    """Rebuild the CNF of one idx and check every claim on it. Returns (idx, list of BAD messages)."""
    i, row, qs, cs = args; bad = []
    cnf = genh(row); full = sha(cnf)
    lines = cnf.split(b'\n')
    if cnf.endswith(b'\n'): lines = lines[:-1]
    hdr = next(l for l in lines if l.startswith(b'p cnf')).split(); nv, nc = int(hdr[2]), int(hdr[3])
    body = b''.join(l + b'\n' for l in lines if l and l[:1] not in (b'c', b'p'))
    pre = {}
    for q in qs:
        if q != full[:16]: bad.append(f'{i}: c929_q sha_cnf {q} != rebuilt {full[:16]}')
    for c, rows in cs:
        if c[14] != full: bad.append(f'{i}: CnC sha_cnf != rebuilt CNF'); continue
        cubes = []
        for r in rows:
            toks = r[2].split()
            if any(abs(int(t)) > nv for t in toks): bad.append(f'{i}: literal beyond nv={nv} in cube {r[1]}'); break
            k = len(toks)
            if k not in pre: pre[k] = hashlib.sha256(f'p cnf {nv} {nc + k}\n'.encode() + body)
            h = pre[k].copy(); h.update(''.join(f'{t} 0\n' for t in toks).encode())
            if h.hexdigest() != r[7]: bad.append(f'{i}: leaf CNF hash mismatch, cube {r[1]}'); break
            cubes.append(tuple(int(t) for t in toks))
        else:
            if c[10] == 's_VERIFIED':
                cov = f'p cnf {nv} {len(cubes)}\n' + ''.join((' '.join(str(-l) for l in q) + ' 0' if q else '0') + '\n' for q in cubes)
                if sha(cov.encode()) != c[16]: bad.append(f'{i}: cover_sha != sha256 of the cover CNF of the LEAF rows')
                try:
                    if not covers(cubes): bad.append(f'{i}: leaves do not cover')
                except Bad as e: bad.append(f'{i}: {e}')
    return i, bad


def main():
    a = sys.argv[1:]
    def opt(n, d=None, flag=False):
        if n not in a: return d
        k = a.index(n)
        if flag: del a[k]; return True
        v = a[k + 1]; del a[k:k + 2]; return v
    jobs = int(opt('--jobs', os.cpu_count() or 1)); todo = opt('--todo'); norehash = opt('--no-rehash', False, True)
    sub = opt('--subset'); files = a
    if norehash and not todo: sys.exit('--no-rehash only with --todo')
    if not files: sys.exit(__doc__)
    exp, ISHA, RSHA, bad = case_binding()
    N = len(exp); want = set(range(N)) if sub is None else parse_list(sub) & set(range(N))
    Q = defaultdict(list); C = defaultdict(list); digests = defaultdict(set)
    stat = defaultdict(int); notev = defaultdict(list); warn = []
    def damaged(where, msg):                   # shape/integrity failure (truncated or split line): not evidence, not BAD
        notev['damaged'].append(where); warn.append(f'{where}: damaged, not evidence: {msg}')
    for f in files:
        cnc_scope = None; q_scope = None; pending = defaultdict(list)
        for no, ln in enumerate(open(f, encoding='utf-8-sig', errors='replace'), 1):
            ln = TS.sub('', ln.rstrip('\n').rstrip('\r')); where = f'{os.path.basename(f)}:{no}'
            fl = ln.split('\t')
            if re.search(r'MODEL(CHECK)?\t', ln) or ln.startswith('MODEL'): bad.append(f'{where}: {ln[:80]}'); continue
            if ('ITEM\t' in ln or 'LEAF\t' in ln) and ('s SATISFIABLE' in fl or (ln.startswith('ITEM\t') and 'SAT' in fl)):
                bad.append(f'{where}: SAT leaf/verdict: {ln[:80]}'); continue
            if ln.startswith('CNCRUN\t'):                                        # any header closes both scopes
                kv = [x.split('=', 1) for x in fl[1:] if '=' in x]; d = dict(kv)
                ok = len(d) == len(kv) and d.get('case') == CASE and d.get('type') == TYPE and d.get('flags') == FLAGS and d.get('items') == ISHA and d.get('reps') == RSHA
                cnc_scope = ok; q_scope = False; pending.clear(); stat['cnc headers'] += 1
                if not ok: stat['cnc headers rejected'] += 1; notev['rejected header'].append(where)
                continue
            m = QHDR.match(ln)
            if m:
                q_scope = m.groups() == (CASE, str(N), ISHA, ISHA); cnc_scope = False; pending.clear(); stat['q headers'] += 1
                if not q_scope: notev['rejected header'].append(where)
                continue
            if ln.startswith('LEAF\t'):
                p = ln.split('\t', 2)
                if len(p) < 3 or not IDX.match(p[1]): damaged(where, 'LEAF line'); continue
                pending[int(p[1])].append(p[2]); continue
            if not ln.startswith('ITEM\t'): continue
            c = fl
            if len(c) < 3 or not IDX.match(c[1]): damaged(where, 'ITEM line'); continue
            i = int(c[1])
            if c[2] == 'NOT-STARTED': pending.pop(i, None); stat['not started'] += 1; continue
            if not 0 <= i < N: bad.append(f'{where}: index out of range {i}'); continue
            if re.fullmatch(r'[0-9]+-[0-9]+', c[2]):                             # c929_cnc line
                rows = pending.pop(i, [])
                if len(c) != 17: damaged(where, f'CnC ITEM line of idx {i} with {len(c)} fields'); continue
                if c[2] != CASE: bad.append(f'{where}: CnC ITEM line of case {c[2]}'); continue
                if c[6] == 'OPEN': notev['cnc OPEN'].append(i); continue
                if c[6] != 'UNSAT-VERIFIED': damaged(where, f'CnC verdict {c[6]!r} of idx {i}'); continue
                if cnc_scope is not True: bad.append(f'{where}: CnC claim for {i} without a valid CNCRUN header'); continue
                # integrity of the claim (rows bound to the ITEM line by the digest); a failure here is damage, not BAD
                why = None
                if not rows: why = 'no LEAF rows'
                elif not (c[7] == c[8] == str(len(rows))): why = f'leaves/verified {c[7]}/{c[8]} != {len(rows)} LEAF rows'
                elif not IDX.match(c[9]): why = 'recubed not an integer'
                elif not (HEX64.match(c[14]) and HEX64.match(c[15]) and (HEX64.match(c[16]) or c[16] == '-')): why = 'sha_cnf/digest/cover_sha not sha256'
                elif sha(''.join(r + '\n' for r in rows).encode()) != c[15]: why = 'digest != sha256 of its LEAF rows'
                if why: damaged(where, f'CnC idx {i}: {why}'); continue
                # the rows are exactly the ones the run hashed: from here on every failure is BAD
                e = exp[i]
                if [c[3], c[4], c[5]] != [str(i // 660 + 1), e[6], e[7]]: why = 'rep/l1/Z differ from the index map'
                rr = [r.split('\t') for r in rows]
                for j, r in enumerate(rr):
                    if why: break
                    if len(r) != 8 or r[0] != 'CUBE' or r[1] != str(j): why = f'malformed leaf row {j}'; break
                    toks = r[2].split()
                    if r[2] != ' '.join(toks) or not all(LIT.match(t) for t in toks): why = f'bad literal in cube {j}'; break
                    if len({abs(int(t)) for t in toks}) != len(toks): why = f'variable twice in cube {j}'; break
                    if r[3] != 's UNSATISFIABLE' or r[4] != 's VERIFIED': why = f'leaf {j} not UNSAT + VERIFIED'; break
                    if not HEX64.match(r[7]): why = f'leaf hash {j} not sha256'; break
                if why is None:
                    if c[10] == 's_trivial':
                        if len(rr) != 1 or rr[0][2] != '' or c[16] != '-': why = 's_trivial needs exactly one empty cube'
                    elif c[10] == 's_VERIFIED':
                        if not HEX64.match(c[16]): why = 'cover_sha not sha256'
                    else: why = f'cover {c[10]!r}'
                if why: bad.append(f'{where}: CnC idx {i}: {why}'); continue
                digests[c[15]].add(i); C[i].append((c, rr)); stat['cnc claims'] += 1
            elif re.fullmatch(r'[0-9]+,[0-9]+,[0-9]+', c[2]):                    # c929_q line
                if len(c) != 15: damaged(where, f'c929_q ITEM line of idx {i} with {len(c)} fields'); continue
                if c[9] == 's UNSATISFIABLE' and c[10] == 's NOT VERIFIED':     # drat-trim rejected kissat's proof: tool fault
                    notev['q UNSAT but NOT VERIFIED'].append(i); warn.append(f'{where}: c929_q idx {i}: s UNSATISFIABLE but drat-trim s NOT VERIFIED'); continue
                if c[9] != 's UNSATISFIABLE' or c[10] != 's VERIFIED': notev['q not UNSAT+VERIFIED'].append(i); continue
                if q_scope is not True: bad.append(f'{where}: c929_q claim for {i} without a valid items header'); continue
                if c[1:9] != exp[i]: bad.append(f'{where}: c929_q idx {i}: fields differ from mkcaseq'); continue
                if not HEX16.match(c[13]): damaged(where, f'c929_q idx {i}: sha_cnf not sha256/16'); continue
                Q[i].append(c[13]); stat['q claims'] += 1
            else: damaged(where, 'unrecognised ITEM line')
        stat['orphan LEAF rows'] += sum(len(v) for v in pending.values())
    reused = set()
    for d, ids in digests.items():
        if len(ids) > 1: bad.append(f'digest reused by idx {sorted(ids)}'); reused |= ids
    for i in set(Q) & set(C):
        for c, _ in C[i]:
            if any(q != c[14][:16] for q in Q[i]): bad.append(f'{i}: c929_q and c929_cnc sha_cnf differ')
    for i in Q:
        if len(set(Q[i])) > 1: bad.append(f'{i}: two c929_q lines with different sha_cnf')
    cand = sorted(i for i in set(Q) | set(C) if i in want)
    badidx = reused | {int(m) for b in bad for m in re.findall(r'idx (\d+)', b)} | {int(b.split(':')[0]) for b in bad if b.split(':')[0].isdigit()}
    if norehash: rebuilt = {i: [] for i in cand}
    else:
        with ProcessPoolExecutor(max(1, jobs)) as ex:
            rebuilt = dict(ex.map(check_item, [(i, exp[i], Q.get(i, []), C.get(i, [])) for i in cand], chunksize=4))
        for i, bb in rebuilt.items(): bad += bb; badidx |= {i} if bb else set()
    ok_idx = {i for i in rebuilt if not rebuilt[i] and i not in badidx}
    miss = sorted(want - ok_idx)
    nq = sum(1 for i in ok_idx if i in Q); nc_ = sum(1 for i in ok_idx if i in C); both = sum(1 for i in ok_idx if i in Q and i in C)
    print(f'case {CASE}: index map {N} rows (sha {ISHA}), reps {RSHA}; required {len(want)}' + (' (SUBSET, testing only)' if sub is not None else ''))
    print('lines: ' + ', '.join(f'{k} {v}' for k, v in sorted(stat.items())) + '; ' + ', '.join(f'{k} {len(v)}' for k, v in sorted(notev.items())))
    print(f'accepted {len(ok_idx & want)} (c929_q {nq}, c929_cnc {nc_}, both {both}), CNFs rebuilt {0 if norehash else len(rebuilt)}, missing {len(miss)}, bad {len(bad)}')
    for w in warn[:30]: print('WARN', w)
    for b in bad[:30]: print('BAD', b)
    if miss: print('first missing', miss[:10])
    if todo:
        with open(todo, 'w') as fh: fh.write('\n'.join(ranges(miss)) + ('\n' if miss else ''))
        print(f'todo: {len(miss)} idx in {len(ranges(miss))} ranges written to {todo}' + (' (no rehash: for re-dispatch only)' if norehash else ''))
    ok = not miss and not bad and not norehash
    if sub is not None: print(f'SUBSET OK (testing only, not a closure): {len(want)} idx' if ok else 'SUBSET NOT OK')
    else: print(f'ACCEPTED: all {N:,} items of case {CASE} UNSAT, DRAT-verified (allt4q or cube-and-conquer), every item and leaf CNF rebuilt' if ok else 'NOT ACCEPTED')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
