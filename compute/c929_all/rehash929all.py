#!/usr/bin/env python3
"""Rebuild every c929_all CNF and compare its sha256 prefix with the ITEM lines (compute/c929_all/NOTE.md §4).

usage: python3 compute/c929_all/rehash929all.py ITEMS_FILE [JOBS]
For each idx 0..4619: recompute (rep, t, Z) from the index map, rebuild the CNF exactly as run.sh does
(gen826all.py 13 9 29 --p0type 4,1,0 --l1 t --l2 Z --p0 M --pencil "M;T;B2;B3"), and check that the ITEM line
for idx has the same rep, t, Z and the same first 16 hex digits of sha256(c.cnf). Exit 0 iff all 4,620 match.
"""
import hashlib, itertools, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

D = os.path.dirname(os.path.abspath(__file__))
N = 7 * 3 * 220
ZS = list(itertools.combinations(range(1, 13), 3))
REPS = [l.split() for l in open(os.path.join(D, 'reps.txt')) if l.strip()]


def params(i):
    g, z = divmod(i, 220)
    r, j = divmod(g, 3)
    return r + 1, (2, 3, 4)[j], ','.join(map(str, ZS[z]))


def cnf_hash(i):
    rep, t, Z = params(i)
    M, Tn, B2, B3 = REPS[rep - 1]
    out = subprocess.run([sys.executable, os.path.join(D, 'gen826all.py'), '13', '9', '29', '--p0type', '4,1,0',
                          '--l1', str(t), '--l2', Z, '--p0', M, '--pencil', f'{M};{Tn};{B2};{B3}'],
                         check=True, capture_output=True).stdout
    return hashlib.sha256(out).hexdigest()[:16]


def main():
    items, dup = {}, []
    for line in open(sys.argv[1]):
        c = line.rstrip('\n').split('\t')
        # same lines as accept929all.py counts: UNSAT + VERIFIED only (timeouts / NOT-STARTED lines are ignored there too)
        if len(c) == 11 and c[0] == 'ITEM' and c[5] == 's UNSATISFIABLE' and c[6] == 's VERIFIED':
            i = int(c[1])
            if i in items and items[i][9] != c[9]:
                dup.append(i)
            items[i] = c
    jobs = int(sys.argv[2]) if len(sys.argv) > 2 else os.cpu_count()
    bad = []
    with ThreadPoolExecutor(jobs) as ex:
        for i, h in zip(range(N), ex.map(cnf_hash, range(N))):
            c = items.get(i)
            rep, t, Z = params(i)
            if c is None or (int(c[2]), int(c[3]), c[4]) != (rep, t, Z) or c[9] != h:
                bad.append((i, h, c and c[9]))
            if i % 500 == 0:
                print(f'c {i}/{N}', file=sys.stderr, flush=True)
    bad += [(i, 'duplicate verified line with a different CNF hash', '') for i in dup]
    print(f'items {N}, hash or label mismatches {len(bad)}')
    for b in bad[:20]:
        print('mismatch', *b)
    print('REHASH OK: all 4,620 CNF hashes rebuilt and equal' if not bad else 'REHASH FAILED')
    sys.exit(0 if not bad else 1)


if __name__ == '__main__':
    main()
