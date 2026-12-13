#!/usr/bin/env python3
"""List every item of a refutation family as 'FAMILY<TAB>LOGGED_CNF_SHA[/LOGGED_PROOF_SHA]<TAB>ARGS' (the input of sample_item.sh / regen_chunk.sh).
Run from the repository root.  The item lists and logged CNF hashes are read from the archived verdict logs; every
regenerated CNF is compared with the logged hash, so a line can only produce a kept proof for the formula that was
originally checked.
usage: python3 items.py FAMILY [CHUNK CHUNKS]      (with CHUNK CHUNKS: only the lines j with j % CHUNKS == CHUNK)
       python3 items.py --count                    (number of items per family)
FAMILY: T3 T4 B627 B739 B826 B825 B825C B825P BLX928 BLX1031 C (all 16 route-C cases) or C:k-s (one case)."""
import csv, glob, gzip, itertools, os, sys

Z3 = list(itertools.combinations(range(1, 13), 3))


def t3():
    for l in open('compute/lemmaT25/out/t3_actions_48210142728.txt'):
        w = l.split()
        if w and w[0] == 'ITEM': yield ('T3', w[5] + '/' + w[6], w[1])


def t4():
    for l in open('results/counting/lemmaT/n4/drat_items.txt'):
        w = l.split()
        if w and w[0] == 'ITEM': yield ('T4', w[5] + '/' + w[6], w[1])


def b627():
    for r in csv.DictReader(open('results/q13_627/6-27-t39.tsv'), delimiter='\t'):
        yield ('B627', r['sha256_cnf'] + '/' + r['sha256_proof'], r['cube'])


def bidx(fam, f):
    for l in open(f):
        w = l.rstrip('\n').split('\t')
        if w[0] == 'ITEM': yield (fam, w[9] + '/' + w[10], w[1])


def b825():
    for r in csv.DictReader(open('results/q13_825/8-25.tsv'), delimiter='\t'):
        yield ('B825', r['sha256_cnf'] + '/' + r['sha256_proof'], r['item(k-s-t-M-Z)'])


def cnc(kind):
    seen = set()
    for l in gzip.open('results/q13_826_cnc/w_cnc8_lines_47426266247.txt.gz', 'rt'):
        w = l.split()
        if len(w) < 3 or w[1] != '8-25' or '[s VERIFIED]' not in l: continue
        d = dict(x.split('=', 1) for x in w if '=' in x)
        if kind == 'C' and w[0] == 'cube' and w[2] not in seen:
            seen.add(w[2]); yield ('B825C', d['cnf'] + '/' + d['proof'], f"{w[2].split('.')[0]} {d['lits']}")
        if kind == 'P' and w[0] == 'cover-pure' and w[2] not in seen:
            seen.add(w[2]); yield ('B825P', d['cnf'] + '/' + d['proof'], f"{w[2]} {d['nv']}")


def blx(f):
    for l in open(f):
        it = l.split()[1]; m = it.split('-')[3].split('.')[0]
        for z in Z3: yield ('BLX', '-', f'{it} {m}:{".".join(map(str, z))}')   # per-leaf hashes were not archived


def routec(case=None):
    rows = {}
    for f in sorted(glob.glob('results/q13_*/xcc_*/job_*.txt')):
        for l in open(f):
            if not l.startswith('XITEM\t'): continue
            x = l.rstrip('\n').split('\t')
            if len(x) < 14 or x[7] != 'UNSAT' or (case and x[1] != case): continue
            M, T, B2, B3 = (v or '-' for v in x[4].split(';'))
            k, s = x[1].split('-')
            rows[(tuple(map(int, x[1].split('-'))), int(x[2]))] = ('C', x[8], ' '.join([k, s, x[3], M, T, B2, B3, x[5], x[6]]))
    for key in sorted(rows): yield rows[key]


FAM = {'T3': t3, 'T4': t4, 'B627': b627, 'B739': lambda: bidx('B739', 'results/q13_724_t39/items_done.txt'),
       'B826': lambda: bidx('B826', 'results/q13_826_all/items_done.txt'), 'B825': b825,
       'B825C': lambda: cnc('C'), 'B825P': lambda: cnc('P'),
       'BLX928': lambda: blx('results/q13_928/items_done.txt'), 'BLX1031': lambda: blx('results/q13_1031/items_done.txt'),
       'C': routec}
if __name__ == '__main__':
    if sys.argv[1] == '--count':
        for f, g in FAM.items(): print(f, sum(1 for _ in g()))
        sys.exit()
    fam = sys.argv[1]
    gen = (lambda: routec(fam[2:])) if fam.startswith('C:') else FAM[fam]
    ch, n = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    for j, r in enumerate(gen()):
        if j % n == ch: print('\t'.join(r))
