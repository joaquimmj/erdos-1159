#!/usr/bin/env python3
"""Acceptance check for a cube-and-conquer run of one case (run_cnc.sh): every item idx in 0..N-1 appears with an
`UNSAT-VERIFIED` ITEM line whose (rep, l1, Z) is the one of the index map, leaves = verified, cover s_VERIFIED.
With --leaves DIR (the per-item leaf logs leaves_<k>_<s>_<idx>.tsv of the run artifact) it also checks, per item:
sha256/16 of the leaf log = the ITEM digest; every leaf line `s UNSATISFIABLE` + `s VERIFIED`; and, independently of the
drat-trim cover run, that the leaf cubes cover the whole space (a DPLL on the negated cubes, pure; ENCODING.md §13.1 (b)).
With --rehash n it rebuilds the item CNF of n sampled items (genh.py with the run flags) and compares sha256/16, and
the leaf CNF (item CNF + unit clauses of the cube, header recomputed) of one sampled leaf per such item.
NOTE: reads the format of run_cnc.sh before the 2026-12-09 review fixes only (14-field ITEM lines, leaf files); it samples
the rehash and is NOT evidence for a closure: it never prints ACCEPTED and always exits 1 (the last line says whether the
old-format files are consistent). Case 9-29: compute/c929_cnc/accept929.py (reads the job logs, full rehash).
usage: python3 compute/harditems/accept_cnc.py K S NREP <files with ITEM lines> [--leaves DIR] [--rehash n] [--flags "..."]"""
import sys, os, itertools, hashlib, random, subprocess
a = sys.argv[1:]
def opt(n, d=None):
    if n in a:
        i = a.index(n); v = a[i + 1]; del a[i:i + 2]; return v
    return d
LD = opt('--leaves'); RH = int(opt('--rehash', 0)); FLAGS = opt('--flags', '--clsvec --drop pt')
K, S, NREP = map(int, a[:3]); files = a[3:]
N, L1 = NREP * 3 * 220, (2, 3, 4); Zs = list(itertools.combinations(range(1, 13), 3))
H = os.path.dirname(os.path.abspath(__file__))
DIRS = {(9, 29): ('h929', '4,1,0'), (10, 32): ('h1032', '3,1,0'), (11, 34): ('h1134', '3,0,0')}
seen, bad = {}, []
for f in files:
    for ln in open(f):
        c = ln.rstrip('\n').split('\t')
        if len(c) < 3 or c[0] != 'ITEM' or c[2] == 'NOT-STARTED': continue
        if len(c) > 5 and c[5] == 'OPEN': continue                      # re-run (todo.txt); missing unless a re-run closes it
        i = int(c[1])
        if not 0 <= i < N: bad.append('index out of range ' + ln.strip()); continue
        g, z = divmod(i, 220); r, j = divmod(g, 3)
        exp = [str(r + 1), str(L1[j]), ','.join(map(str, Zs[z]))]
        if len(c) != 14 or c[2:5] != exp or c[5] != 'UNSAT-VERIFIED' or c[6] != c[7] or not (c[9] == 's_VERIFIED' or (c[9] == 's_trivial' and c[6] == '1')): bad.append(ln.strip())
        if i in seen and seen[i][12] != c[12]: bad.append(f'two lines for {i} with different CNF hashes')
        seen[i] = c
def covers(cubes):
    if any(len(q) == 0 for q in cubes): return True
    if not cubes: return False
    v = abs(next(iter(cubes[0])))
    pos = [q - {v} for q in cubes if -v not in q]; neg = [q - {-v} for q in cubes if v not in q]
    return covers(pos) and covers(neg)
if LD:
    for i, c in sorted(seen.items()):
        fn = f'{LD}/leaves_{K}_{S}_{i}.tsv'
        if not os.path.exists(fn): bad.append(f'no leaf log for {i}'); continue
        data = open(fn, 'rb').read()
        if hashlib.sha256(data).hexdigest()[:16] != c[13]: bad.append(f'leaf digest mismatch {i}'); continue
        rows = [r.split('\t') for r in data.decode().splitlines()]
        if len(rows) != int(c[6]) or any(r[3] != 's UNSATISFIABLE' or r[4] != 's VERIFIED' for r in rows): bad.append(f'leaf verdicts {i}'); continue
        if not covers([frozenset(map(int, r[2].split())) for r in rows]): bad.append(f'leaves do not cover {i}')
if RH:
    d, ty = DIRS[(K, S)]; reps = open(f'{H}/{d}/reps.txt').read().split('\n')
    for i in random.Random(1).sample(sorted(seen), min(RH, len(seen))):
        c = seen[i]; M, T, B2, B3 = reps[int(c[2]) - 1].split()
        cnf = subprocess.run([sys.executable, f'{H}/genh.py', '13', str(K), str(S), '--p0type', ty, '--l1', c[3], '--l2', c[4], '--p0', M,
                              '--pencil', f'{M};{T};{B2};{B3}'] + FLAGS.split(), capture_output=True, check=True).stdout
        if hashlib.sha256(cnf).hexdigest()[:16] != c[12]: bad.append(f'CNF hash mismatch {i}'); continue
        if LD:
            rows = [r.split('\t') for r in open(f'{LD}/leaves_{K}_{S}_{i}.tsv').read().splitlines()]
            r = random.Random(i).choice(rows); lits = r[2].split()
            lines = cnf.decode().split('\n'); hdr = next(l for l in lines if l.startswith('p cnf')).split()
            body = [l for l in lines if l and l[0] not in 'cp']
            leaf = f'p cnf {hdr[2]} {int(hdr[3]) + len(lits)}\n' + '\n'.join(body) + '\n' + ''.join(f'{l} 0\n' for l in lits)
            if hashlib.sha256(leaf.encode()).hexdigest()[:16] != r[7]: bad.append(f'leaf CNF hash mismatch {i} cube {r[1]}')
miss = [i for i in range(N) if i not in seen]
print(f'items {len(seen)}/{N}, missing {len(miss)}, bad {len(bad)}')
for b in bad[:10]: print('BAD', b)
if miss: print('first missing', miss[:10])
ok = not miss and not bad and len(seen) == N
print(f'OLD FORMAT, NOT EVIDENCE: {N} items consistent' + ('' if LD and RH >= N else ' (leaf logs not read or rehash sampled)') if ok else 'OLD FORMAT, NOT EVIDENCE: NOT CONSISTENT')
sys.exit(1)                                                         # never an acceptance (see NOTE above)
