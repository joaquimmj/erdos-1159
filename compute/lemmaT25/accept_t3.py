#!/usr/bin/env python3
"""Acceptance of the T3 run: every index 0..N-1 of canon3.txt has an ITEM line 'UNSATISFIABLE <sha_cnf> <sha_proof>
VERIFIED' (drat-trim s VERIFIED), no index has a conflicting line, and every sha_cnf equals sha256/16 of the CNF rebuilt
here exactly as run3r.py builds it (cnfr.buildr lean, |S minus l| = 22, NQ = 1:3, spec units of the candidate).
usage: python3 compute/lemmaT25/accept_t3.py <files with ITEM lines> [--jobs n]"""
import sys, os, hashlib
from concurrent.futures import ProcessPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "../n4h")); sys.path.insert(0, D)
from cnf4 import spec_units
from cnfr import buildr
p = 13; NQLO, NQHI = 1, 3
L = [l.split()[1:] for l in open(os.path.join(D, 'canon3.txt'))]
_base = {}
def h(idx):
    Tt, Rt = L[idx]
    T = tuple(map(int, Tt[2:].split(','))); R = [set(map(int, r.split(','))) for r in Rt[2:].split('/')]
    if T not in _base:
        cnf, _, _ = buildr(p, 22, {m: None for m in T}, [m for m in range(p) if m not in T], NQLO, NQHI, lean=True)
        _base[T] = (cnf, ''.join(' '.join(map(str, c)) + ' 0\n' for c in cnf.cl))
    cnf, txt = _base[T]
    u = [c for m, r in zip(T, R) for c in spec_units(cnf.G, m, [4 if x in r else 1 for x in range(p)])]
    body = f'c {Tt} {Rt}\np cnf {cnf.n} {len(cnf.cl) + len(u)}\n' + txt + ''.join(' '.join(map(str, c)) + ' 0\n' for c in u)
    return idx, hashlib.sha256(body.encode()).hexdigest()[:16]
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else os.cpu_count()
    args = [a for a in args if not a.isdigit()]
    got, bad = {}, []
    for f in args:
        for ln in open(f):
            w = ln.split()
            if not w or w[0] != 'ITEM': continue
            i = int(w[1])
            if w[2:4] != L[i]: bad.append('candidate mismatch ' + ln.strip()); continue
            if w[4] != 'UNSATISFIABLE' or w[7] != 'VERIFIED': bad.append(ln.strip()); continue
            if i in got and got[i] != w[5]: bad.append(f'conflicting cnf hash {i}')
            got[i] = w[5]
    miss = [i for i in range(len(L)) if i not in got]
    with ProcessPoolExecutor(jobs) as ex: mism = [i for i, hh in ex.map(h, sorted(got), chunksize=20) if hh != got[i]]
    print(f'T3: candidates {len(L)}, verified {len(got)}, missing {len(miss)}, bad {len(bad)}, cnf hash mismatches {len(mism)}')
    for b in bad[:5]: print('BAD', b)
    ok = not (miss or bad or mism)
    print('T3 ACCEPTED: all candidates UNSAT, DRAT-verified, CNF hashes rebuilt' if ok else 'T3 NOT ACCEPTED'); sys.exit(0 if ok else 1)
