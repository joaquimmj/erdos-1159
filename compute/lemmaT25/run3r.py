#!/usr/bin/env python3
"""T3 run, merged sizes: |S minus l| = 22 and |S cap l| in 1+NQLO..1+NQHI (env NQ, default 1:3 = s 24..26), CNF from cnfr.buildr;
cadical default options; candidates canon3.txt from enum3.py. Lemma T, n >= 3 (the frame fixes 3 triple slopes) on a line l with |S \\ l| = 22 at |S| = SSIZE (24: 2-secant, 25: 3-secant, 26: 4-secant).
Generalisation of compute/n4h/run4.py (only |S| and |S cap l| change).  Theorem T4 run: every canonical n = 4 candidate (enum4.py --canon) -> lean CNF (cnf4.lean624: lines 1..4,
|S| = 24, l = {V, Q}, the 4 triple slopes with the exact counts 4 at the roots of H and 1 elsewhere) -> CaDiCaL
(--sat --inprocessing=0, DRAT proof) -> drat-trim.  usage (env CADICAL, DRATTRIM): run4.py <chunk> <chunks> [listfile]
Output per candidate: ITEM idx T R verdict sha16(cnf) sha16(proof) drat-trim-line solve_s check_s"""
import sys, os, subprocess, hashlib, time, tempfile
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "../n4h"))
sys.path.insert(0, D)
from cnf4 import build, spec_units
from cnfr import buildr
NQLO, NQHI = map(int, os.environ.get("NQ", "1:3").split(":"))   # |S cap l| = 1 + NQLO .. 1 + NQHI, |S minus l| = 22
chunk, chunks = int(sys.argv[1]), int(sys.argv[2])
L = [l.split()[1:] for l in open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(D, 'canon3.txt'))]
CAD, DT = os.environ['CADICAL'], os.environ['DRATTRIM']; p = 13; W = tempfile.mkdtemp(dir=os.environ.get('WORK'))
SKIP = {int(l.split()[1]) for l in open(os.environ['SKIP'])} if os.environ.get('SKIP') else set()   # resume: indices already done
base = {}
for idx, (Tt, Rt) in enumerate(L):
    if idx % chunks != chunk or idx in SKIP: continue
    T = tuple(map(int, Tt[2:].split(','))); R = [set(map(int, r.split(','))) for r in Rt[2:].split('/')]
    if T not in base:
        cnf, _, _ = buildr(p, 22, {m: None for m in T}, [m for m in range(p) if m not in T], NQLO, NQHI, lean=True)
        base[T] = (cnf, ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl))
        spec = {m: [4 if x in r else 1 for x in range(p)] for m, r in zip(T, R)}   # self-check vs direct build
        ref, _, _ = buildr(p, 22, spec, [m for m in range(p) if m not in T], NQLO, NQHI, lean=True)
        u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
        assert ref.n == cnf.n and sorted(map(tuple, ref.cl)) == sorted(map(tuple, cnf.cl + u))
    cnf, txt = base[T]
    u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
    body = f'c {Tt} {Rt}\np cnf {cnf.n} {len(cnf.cl) + len(u)}\n' + txt + ''.join(' '.join(map(str, c)) + ' 0\n' for c in u)
    f, pf = os.path.join(W, 'f.cnf'), os.path.join(W, 'f.drat')
    open(f, 'w').write(body); hc = hashlib.sha256(body.encode()).hexdigest()[:16]
    t0 = time.time()
    r = subprocess.run([CAD, '-q', f, pf], capture_output=True, text=True)
    t1 = time.time(); v = [l for l in r.stdout.splitlines() if l.startswith('s ')]; v = v[0][2:] if v else 'NONE'
    chk, hp = '-', '-'
    if v == 'UNSATISFIABLE':
        hp = hashlib.sha256(open(pf, 'rb').read()).hexdigest()[:16]
        d = subprocess.run([DT, f, pf], capture_output=True, text=True, errors='replace')
        chk = 'VERIFIED' if any(l.strip() == 's VERIFIED' for l in d.stdout.splitlines()) else 'NOT-VERIFIED'
    elif v == 'SATISFIABLE':
        chk = 'model:' + ';'.join(f'{(x-1)//p},{(x-1)%p}' for l in r.stdout.splitlines() if l.startswith('v') for x in map(int, l.split()[1:]) if 0 < x <= p*p)
    t2 = time.time()
    print(f'ITEM {idx} {Tt} {Rt} {v} {hc} {hp} {chk} {t1-t0:.2f} {t2-t1:.2f}', flush=True)
    for x in (f, pf):
        if os.path.exists(x): os.remove(x)
os.rmdir(W)
