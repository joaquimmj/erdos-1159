#!/usr/bin/env python3
"""Acceptance of case 6-27, t4 = 40 by the LRAT route of this directory (README.md), in the style of
compute/xcc/accept.py.

Required items: the 7 x 1,177 cubes (F, IDX), F = 0..6, IDX = 0..1176 (gen640.py F --cube2 IDX; the cubes of one F
cover every normalised set by (D4)), or with --whole the 7 formulas gen640.py F (normalisation unit).
For every required item a line of run640.sh must be present:
  R640 <label> UNSAT <cnf sha256> <lrat sha256:bytes[,gz sha256:bytes]> 'lrat-check-strict:c VERIFIED/rc0 lrat-trim:s VERIFIED/rc20' <times> <gen args>
with gen args exactly 'F --cube2 IDX' (or 'F'), and the CNF sha256 must equal the sha256 of the CNF rebuilt here with
gen640.py (in process, same code as the command line). With --proofs DIR, every UNSAT line's proof file DIR/<label>.lrat.gz
must exist and have the logged gz sha256 (for archived proofs), and its decompressed text the logged LRAT sha256.
Rejected outright: any SAT / MODEL line, two UNSAT lines for one item with different CNF shas, a malformed line.
Other verdicts (TIMEOUT, ERROR, CHECK-FAIL) are counted and must be re-run.
usage: accept640.py <R640 logs> [--whole] [--subset F:a-b,...] [--proofs DIR]
       accept640.py --selftest      (command-line output == in-process text for two items)"""
import hashlib, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import gen640 as g

sha = lambda b: hashlib.sha256(b).hexdigest()


def cnf_text(args):
    a = args.split()
    F = int(a[0]); kw = g.params627(F); cfg = None; tag = ''
    if '--cube2' in a:
        i = int(a[a.index('--cube2') + 1]); v = g.slope2_cubes()[i]; cfg = {2: v}; kw['units'] = []
        tag = f' cube2={i} slope2={"".join(map(str, v))}'
    return g.text(g.build(K=11, cfg=cfg, **kw), f'PG(2,13) 6-27 t4=40 D-frame F={g.FREPS[F]} K=11{tag} (gen640.py)')


def main(argv):
    if argv == ['--selftest']:
        ok = True
        for args in ('0 --cube2 0', '6 --cube2 1176'):
            cl = subprocess.run([sys.executable, os.path.join(D, 'gen640.py')] + args.split(), capture_output=True).stdout
            ok &= sha(cl) == sha(cnf_text(args).encode())
            print(f'selftest {args}: cli {sha(cl)[:16]} in-process {sha(cnf_text(args).encode())[:16]}')
        print('SELFTEST', 'OK' if ok else 'FAIL'); return 0 if ok else 1
    whole = '--whole' in argv; argv = [x for x in argv if x != '--whole']
    proofs = None
    if '--proofs' in argv:
        j = argv.index('--proofs'); proofs = argv[j + 1]; argv = argv[:j] + argv[j + 2:]
    subset = None
    if '--subset' in argv:
        j = argv.index('--subset'); spec = argv[j + 1]; argv = argv[:j] + argv[j + 2:]
        subset = set()
        for t in spec.split(','):
            f, _, r = t.partition(':'); a, _, b = r.partition('-')
            subset |= {(int(f), i) for i in range(int(a), int(b or a) + 1)}
    req = {(f, None) for f in range(7)} if whole else {(f, i) for f in range(7) for i in range(1177)}
    if subset is not None: req = {x for x in req if x in subset or (x[1] is None and (x[0], 0) in subset)}
    print(f'gen640.py {sha(open(os.path.join(D, "gen640.py"), "rb").read())[:16]} '
          f'gen_cube.py {sha(open(os.path.join(D, "..", "..", "e627t39", "gen_cube.py"), "rb").read())[:16]} '
          f'run640.sh {sha(open(os.path.join(D, "run640.sh"), "rb").read())[:16]}')
    seen, bad, other = {}, [], 0
    for fn in argv:
        for l in open(fn):
            if l.startswith('MODEL'): bad.append(f'MODEL line in {fn}'); continue
            if not l.startswith('R640\t'): continue
            w = l.rstrip('\n').split('\t')
            if len(w) != 8: bad.append(f'malformed: {l[:80]}'); continue
            _, label, v, h, ps, chk, tm, args = w
            if v == 'SAT': bad.append(f'SAT: {label}'); continue
            if v != 'UNSAT': other += 1; continue
            if chk != 'lrat-check-strict:c VERIFIED/rc0 lrat-trim:s VERIFIED/rc20': bad.append(f'checker line: {label}'); continue
            a = args.split()
            key = (int(a[0]), int(a[2]) if len(a) == 3 and a[1] == '--cube2' else None)
            if len(a) not in (1, 3): bad.append(f'args: {label}'); continue
            if key in seen and seen[key][0] != h: bad.append(f'two shas for {key}'); continue
            seen[key] = (h, label, ps)
    miss = sorted(req - set(seen), key=str)
    mism = 0
    for key in sorted(req & set(seen), key=str):
        h, label, ps = seen[key]
        args = f'{key[0]}' + (f' --cube2 {key[1]}' if key[1] is not None else '')
        if sha(cnf_text(args).encode()) != h: mism += 1; bad.append(f'CNF sha mismatch {key}')
        if proofs:
            f = os.path.join(proofs, label + '.lrat.gz')
            parts = dict(x.split(':') for x in ps.split(','))
            gz = [k for k in parts if k != ps.split(',')[0].split(':')[0]]
            if not os.path.exists(f) or not gz or sha(open(f, 'rb').read()) != gz[0]: bad.append(f'proof file {key}')
            else:
                import gzip
                hh = hashlib.sha256()
                with gzip.open(f, 'rb') as z:
                    for b in iter(lambda: z.read(1 << 24), b''): hh.update(b)
                if hh.hexdigest() != ps.split(',')[0].split(':')[0]: bad.append(f'proof text sha {key}')
    print(f'required {len(req)}, verified lines {len(req & set(seen))}, missing {len(miss)}, rebuilt CNF mismatches {mism}, '
          f'other verdicts {other}, rejections {len(bad)}')
    for b in bad[:20]: print('  REJECT', b)
    for m in miss[:10]: print('  MISSING', m)
    ok = not miss and not bad
    print('ACCEPTED' + (' (SUBSET: does not close the case)' if subset is not None and ok else '') if ok else 'NOT ACCEPTED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
