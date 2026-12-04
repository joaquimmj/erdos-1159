#!/usr/bin/env python3
"""Decide from cnc_case.py logs (all chunks, all runs incl. --todo resumes) which items of a case are closed.
Item i: all 'item' lines for i agree (cnf sha256, cube list); its cube list is C_i.
Node with label L and literal list lits(L): top nodes i.j have lits = C_i[j]; a 'split' line for L lists sub-cubes D and
then L.j has lits = lits(L) + D[j]. Every 'cube'/'split' line's printed lits must equal this (else: LINK ERROR).
L is closed iff a 'cube <case> L UNSATISFIABLE ... [s VERIFIED]' line exists with the right lits, or a consistent
'split' line for L exists, a cover line for L says UNSATISFIABLE [s VERIFIED], and all children are closed.
Cover lines count only if their cnf sha256 equals the sha256 recomputed here: 'cover-pure' = the negated cubes as
written by cnc_case.py; 'cover-F' = F (rebuilt with knuth.cnf_text) + units of lits(L) + the negated cubes.
An item is closed iff its cover line is valid and all its top cubes are closed.
usage: check_cnc.py k s log...   prints per-item status and 'CASE CLOSED' iff all items are closed."""
import hashlib, os, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
k, s = int(args[0]), int(args[1]); case = f"{k}-{s}"
H = lambda t: hashlib.sha256(t.encode()).hexdigest()
kv = lambda w: dict(x.split('=', 1) for x in w if '=' in x)
parse = lambda txt: [[int(x) for x in c.split('.')] for c in txt.split(';')] if txt else []
items, splits, cubes, covers, sat, errors = defaultdict(set), defaultdict(set), defaultdict(list), defaultdict(list), [], []
for fn in args[2:]:
    for l in open(fn, errors='replace'):
        w = l.split()
        if len(w) < 3 or w[1] != case: continue
        d = kv(w[3:])
        if w[0] == 'item': items[w[2]].add((d['t'], d['M'], d['cnf'], d.get('list', '')))
        elif w[0] == 'split': splits[w[2]].add((d['lits'], d.get('list', '')))
        elif w[0] in ('cover-pure', 'cover-F'): covers[w[2]].append((w[0], w[3], '[s VERIFIED]' in l, d))
        elif w[0] == 'cube':
            cubes[w[2]].append((w[3], '[s VERIFIED]' in l, d.get('lits'), d.get('cnf')))
            if w[3] == 'SATISFIABLE': sat.append(w[2])

def cover_ok(label, C, lits=()):
    for kind, v, ver, d in covers[label]:
        if v != 'UNSATISFIABLE' or not ver: continue
        if kind == 'cover-pure':
            text = f"p cnf {d['nv']} {len(C)}\n" + "".join(" ".join(str(-x) for x in c) + " 0\n" for c in C)
            if H(text) == d['cnf']: return True
            errors.append(f"cover-pure {label}: sha mismatch")
        elif kind == 'cover-F':  # F + units(lits) + negated cubes, rebuilt with the same generator
            from knuth import cnf_text
            t, M = TM[int(label.split('.')[0])]
            body = cnf_text(k, s, t, M, None, []).split('\n', 1)[1] + "".join(f"{x} 0\n" for x in lits)
            neg = "".join(" ".join(str(-x) for x in c) + " 0\n" for c in C)
            if H(f"p cnf {d['nv']} {body.count(chr(10)) + len(C)}\n" + body + neg) == d['cnf']: return True
            errors.append(f"cover-F {label}: sha mismatch")
    return False

def closed(label, lits):
    ls = '.'.join(map(str, lits))
    for v, ver, cl, hc in cubes[label]:
        if cl != ls: errors.append(f"LINK ERROR {label}: cube line lits {cl} != expected {ls}"); continue
        if v == 'UNSATISFIABLE' and ver:
            # the solved CNF must be F (rebuilt here) + the units of lits
            if H(f"p cnf {NV} {BODY.count(chr(10)) + len(lits)}\n" + BODY + "".join(f"{x} 0\n" for x in lits)) == hc: return True
            errors.append(f"cube {label}: cnf sha mismatch")
    if len(splits[label]) != 1: return False
    sl, sub = next(iter(splits[label]))
    if sl != ls: errors.append(f"LINK ERROR {label}: split lits {sl} != expected {ls}"); return False
    D = parse(sub)
    return cover_ok(label, D, lits) and all(closed(f"{label}.{j}", lits + D[j]) for j in range(len(D)))

from gen2 import reps_t, canon_X
TM = [(t, M) for t in reps_t(13) for M in canon_X(13, k)]
nitems = len(TM)
ok = 0
for i in range(nitems):
    r = items[str(i)]
    if len(r) != 1:
        print(f"item {i}: {'missing' if not r else 'INCONSISTENT item lines across chunks'}"); continue
    it, iM, icnf, ilist = next(iter(r))
    from knuth import cnf_text
    F = cnf_text(k, s, TM[i][0], TM[i][1], None, [])
    if (int(it), iM) != (TM[i][0], '.'.join(map(str, TM[i][1]))) or icnf != H(F):
        print(f"item {i}: WRONG item (t, M or cnf sha256 differs from the generator)"); errors.append(f"item {i} mismatch"); continue
    NV, BODY = int(F.split()[2]), F.split('\n', 1)[1]
    C = parse(ilist)
    op = [j for j in range(len(C)) if not closed(f"{i}.{j}", C[j])]
    cv = cover_ok(str(i), C)
    st = 'CLOSED' if cv and not op else f"open (cover {'ok' if cv else 'missing'}, {len(op)}/{len(C)} top cubes open)"
    ok += st == 'CLOSED'
    print(f"item {i}: {st}")
for e in sorted(set(errors)): print(e)
for x in sat: print(f"SAT node {x}: decode the model (src/extract_model.py) and run src/verify.py")
print(f"{case}: {ok}/{nitems} items closed" + ("  CASE CLOSED" if ok == nitems and not sat and not errors else ""))
