#!/usr/bin/env python3
"""Rebuild the CNF of one item of a refutation family, byte for byte as the original run script wrote it, on stdout.
Run from the repository root.  The commands are copied from the run scripts named below; the sha256 of the output can
be compared with the hash logged by the original run (sample_item.sh does this).

usage: python3 compute/pg13_final/proof_archive/mkcnf.py FAMILY ARGS...
  T3    idx                       frames of Prop. tmax(a): compute/lemmaT25/run3r.py, line idx of canon3.txt
  T4    idx                       Lemma T, n = 4 (Remark tmaxb, not used): compute/n4h/run4.py, line idx of canon4.txt
  B627  n                         6-27 t4=39 cube n (0..3345): compute/e627t39/cube39.py
  B739  idx                       7-24 t4=39 item idx (0..18479): compute/c724_t39/run.sh
  B826  idx                       8-26 item idx (0..6599): compute/c826_all/run.sh
  B825  k-s-t-M-Z                 8-25 primary split item: compute/q13_8_25/item.sh (EXTRA empty)
  B825C i lits                    8-25 cube-and-conquer leaf: item i of check_cnc.py's list, lits a.b.c (F + units)
  B825P i nv                      8-25 cube-and-conquer cover of item i: the negated cubes of the logged cube list
                                  (results/q13_826_cnc/w_cnc8_lines_47426266247.txt.gz), header 'p cnf nv #cubes'
  BLX   k-s-t-M-Z m:Zm            9-28 / 10-31 leaf: compute/q13_9_28_lx/item.sh (base CNF + 13 units of units.py)
  C     k s type M T B2 B3 t Z    route C direct CNF: compute/xcc/dcnf.py --p 13 (fields of the XITEM line; '-' = empty)
"""
import os, sys, subprocess, itertools, io
ROOT = os.getcwd()
fam, a = sys.argv[1], sys.argv[2:]
out = sys.stdout


def sh(cmd, env=None):
    e = dict(os.environ); e.update(env or {})
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, env=e)
    if r.returncode: sys.stderr.write(r.stderr); sys.exit(1)
    return r.stdout


if fam == 'T3':
    D = os.path.join(ROOT, 'compute/lemmaT25'); sys.path.insert(0, os.path.join(D, '../n4h')); sys.path.insert(0, D)
    from cnf4 import spec_units
    from cnfr import buildr
    idx = int(a[0]); p = 13
    Tt, Rt = open(os.path.join(D, 'canon3.txt')).read().splitlines()[idx].split()[1:]
    T = tuple(map(int, Tt[2:].split(','))); R = [set(map(int, r.split(','))) for r in Rt[2:].split('/')]
    cnf, _, _ = buildr(p, 22, {m: None for m in T}, [m for m in range(p) if m not in T], 1, 3, lean=True)
    txt = ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl)
    u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
    out.write(f'c {Tt} {Rt}\np cnf {cnf.n} {len(cnf.cl) + len(u)}\n' + txt + ''.join(' '.join(map(str, c)) + ' 0\n' for c in u))
elif fam == 'T4':
    D = os.path.join(ROOT, 'compute/n4h'); sys.path.insert(0, D)
    from cnf4 import build, spec_units
    idx = int(a[0]); p = 13
    Tt, Rt = open(os.path.join(D, 'canon4.txt')).read().splitlines()[idx].split()[1:]
    T = tuple(map(int, Tt[2:].split(','))); R = [set(map(int, r.split(','))) for r in Rt[2:].split('/')]
    cnf, _, _ = build(p, 24, {m: None for m in T}, [m for m in range(p) if m not in T], 1, lean=True)
    txt = ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl)
    u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
    out.write(f'c {Tt} {Rt}\np cnf {cnf.n} {len(cnf.cl) + len(u)}\n' + txt + ''.join(' '.join(map(str, c)) + ' 0\n' for c in u))
elif fam == 'B627':
    D = os.path.join(ROOT, 'compute/e627t39'); sys.path.insert(0, D); os.chdir(D)
    from gentomo import build, dump, P13
    from mk39L import R, C, ORB, KEY, T1, p
    cubes = [(i, j) for i in range(85) for j in range(len(T1(i)))]
    i, j = cubes[int(a[0])]; v1 = T1(i)[j]
    sel = {m: [v for v in C if ORB[v] >= i and KEY[v] >= KEY[v1]] for m in range(2, p)}
    cnf = build(**P13, cfg={0: list(R[i]), 1: list(v1)}, powers=11, selv=sel)
    dump(cnf, out, f"PG(2,13) 6-27 t4=39 cube i={i} j={j} (= mk39L.py {i} {j} --pow 11 --sel) slope0={R[i]} slope1={v1}")
elif fam in ('B739', 'B826'):
    i = int(a[0]); g, z = divmod(i, 220)
    if fam == 'B739':
        D = 'compute/c724_t39'; r, j = divmod(g, 6); l1 = (2, 3, 4, 5, 6, 12)[j]
    else:
        D = 'compute/c826_all'; r, j = divmod(g, 3); l1 = (2, 3, 4)[j]
    Z = ','.join(map(str, list(itertools.combinations(range(1, 13), 3))[z]))
    M, Tn, B2, B3 = open(f'{D}/reps.txt').read().splitlines()[r].split()
    if fam == 'B739':
        cmd = (f'python3 {D}/gen724.py 13 7 24 --t4 39 --t3 6 --v4min 5 --nov4 6 --outv4 2 --def 12 --n5max 6 --tan 3 '
               f'--p0type 6,0,1 --out3 72-72 --l1 {l1} --l2 {Z} --p0 {M} --pencil "{M};{Tn};{B2};{B3}"')
    else:
        cmd = f'python3 {D}/gen826all.py 13 8 26 --p0type 5,1,0 --l1 {l1} --l2 {Z} --p0 {M} --pencil "{M};{Tn};{B2};{B3}"'
    out.write(sh(cmd))
elif fam == 'B825':
    k, s, t, M, Z = a[0].split('-')
    out.write(sh(f'python3 compute/q13_8_25/gen2.py 13 {k} {s} --drop pt,t4 --l1 {t} --p0 {M.replace(".", ",")} --size2 '
                 f'--l2 {Z.replace(".", ",")} --elz', {'PYTHONPATH': 'src'}))
elif fam == 'B825C':
    D = os.path.join(ROOT, 'compute/w_cnc8'); sys.path.insert(0, D)
    from gen2 import reps_t, canon_X
    from knuth import cnf_text
    TM = [(t, M) for t in reps_t(13) for M in canon_X(13, 8)]
    t, M = TM[int(a[0])]
    F = cnf_text(8, 25, t, M, None, [])
    NV, BODY = int(F.split()[2]), F.split('\n', 1)[1]
    lits = [int(x) for x in a[1].split('.')] if len(a) > 1 and a[1] else []
    out.write(f"p cnf {NV} {BODY.count(chr(10)) + len(lits)}\n" + BODY + "".join(f"{x} 0\n" for x in lits))
elif fam == 'B825P':
    import gzip
    i, nv = a[0], int(a[1])
    L = next(l for l in gzip.open(os.path.join(ROOT, 'results/q13_826_cnc/w_cnc8_lines_47426266247.txt.gz'), 'rt')
             if l.startswith(f'item 8-25 {i} '))
    C = [[int(x) for x in c.split('.')] for c in L.split('list=')[1].split()[0].split(';')]
    out.write(f"p cnf {nv} {len(C)}\n" + "".join(" ".join(str(-x) for x in c) + " 0\n" for c in C))
elif fam == 'BLX':
    k, s, t, M, Z = a[0].split('-'); m, Zm = a[1].split(':')
    base = sh(f'python3 compute/q13_9_28_lx/gen2.py 13 {k} {s} --drop pt,t4 --l1 {t} --p0 {M.replace(".", ",")} --size2 '
              f'--l2 {Z.replace(".", ",")} --elz', {'PYTHONPATH': 'src'})
    hdr = next(l for l in base.splitlines() if l.startswith('p cnf')).split()
    body = ''.join(l + '\n' for l in base.splitlines() if not (l.startswith('c') or l.startswith('p')))
    units = sh(f'python3 compute/q13_9_28_lx/units.py {m} {" ".join(Zm.split("."))}', {'PYTHONPATH': 'src'})
    out.write(f'p cnf {hdr[2]} {int(hdr[3]) + 13}\n' + body + units)
elif fam == 'C':
    out.write(sh('python3 compute/xcc/dcnf.py --p 13 ' + ' '.join(f'"{x}"' for x in a)))  # dcnf.py reads '-' as an empty list
else:
    sys.exit(__doc__)
