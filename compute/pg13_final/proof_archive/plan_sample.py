#!/usr/bin/env python3
"""Stratified sample of items for the proof-size measurement (repo root).  For every family: the items at fixed
quantiles of the logged solver time (or logged lemma count for route C), always including the slowest item where it is
affordable.  Prints 'FAMILY<TAB>LOGGED_SHA16<TAB>ARGS...' lines for sample_item.sh, then the logged weight of the item."""
import csv, gzip, sys, collections, statistics
Q = lambda L, qs: sorted({min(len(L) - 1, int(q * (len(L) - 1) + 0.5)) for q in qs})
out = []
# T3 frames: ITEM idx T R verdict sha_cnf sha_proof chk solve check
L = sorted((float(w[8]) + float(w[9]), int(w[1]), w[5]) for w in (l.split() for l in open('compute/lemmaT25/out/t3_actions_48210142728.txt')) if w and w[0] == 'ITEM')
for k in Q(L, [0, .25, .5, .75, .9, 1]): out.append(('T3', L[k][2], str(L[k][1]), L[k][0]))
# 6-27 t4=39 cubes (proof bytes logged)
L = sorted((int(r['proof_bytes']), int(r['cube']), r['sha256_cnf'][:16]) for r in csv.DictReader(open('results/q13_627/6-27-t39.tsv'), delimiter='\t'))
for k in Q(L, [0, .5, .9, 1]): out.append(('B627', L[k][2], str(L[k][1]), L[k][0]))
# 7-24 t4=39 and 8-26: ITEM idx rep l1 Z st ver solve check sha_cnf sha_proof
for fam, f, qs in (('B739', 'results/q13_724_t39/items_done.txt', [0, .5, .9, 1]), ('B826', 'results/q13_826_all/items_done.txt', [0, .5, .9])):
    L = sorted((int(w[7]) + int(w[8]), int(w[1]), w[9]) for w in (l.rstrip('\n').split('\t') for l in open(f)) if w[0] == 'ITEM')
    for k in Q(L, qs): out.append((fam, L[k][2], str(L[k][1]), L[k][0]))
# 8-25 cube and conquer leaves: cube 8-25 label verdict solve= check= [..] cnf= proof= lits=
L = []
for l in gzip.open('results/q13_826_cnc/w_cnc8_lines_47426266247.txt.gz', 'rt'):
    w = l.split()
    if w[0] == 'cube' and w[1] == '8-25' and '[s VERIFIED]' in l:
        d = dict(x.split('=', 1) for x in w if '=' in x)
        L.append((float(d['solve']) + float(d['check']), w[2].split('.')[0], d['lits'], d['cnf'][:16]))
L.sort()
for k in Q(L, [0, .5, .9, 1]): out.append(('B825C', L[k][3], L[k][1] + ' ' + L[k][2], L[k][0]))
# 8-25 primary split (cross-check only): two items
L = sorted((int(r['cadical'][:-1]) + int(r['drat_s'][:-1]), r['item(k-s-t-M-Z)'], r['sha256_cnf']) for r in csv.DictReader(open('results/q13_825/8-25.tsv'), delimiter='\t'))
for k in Q(L, [.5, 1]): out.append(('B825', L[k][2], L[k][1], L[k][0]))
# 9-28 / 10-31 leaves (no per-leaf log archived): leaves 0, 110, 219 of the first and of a middle Z-item
import itertools
Z3 = list(itertools.combinations(range(1, 13), 3))
for f in ('results/q13_928/items_done.txt', 'results/q13_1031/items_done.txt'):
    I = [l.split()[1] for l in open(f)]
    for it in (I[0], I[len(I) // 2]):
        m = it.split('-')[3].split('.')[0]
        for z in (0, 110, 219): out.append(('BLX', '-', f'{it} {m}:{".".join(map(str, Z3[z]))}', 0))
# route C: per case the item at the 50th (cases with mean nodes < 5e6) or 10th percentile of the logged lemma count
by = collections.defaultdict(list)
for r in csv.DictReader(open(sys.argv[1]), delimiter='\t'): by[r['case']].append(r)
for c, R in by.items():
    R.sort(key=lambda r: int(r['nodes'])); m = statistics.mean(int(r['nodes']) for r in R)
    qs = [.5] if m < 5e6 else [.1]
    if c in ('7-25', '7-26', '7-28'): qs.append(1)
    for k in Q(R, qs):
        r = R[k]; k_, s_ = c.split('-'); M, T, B2, B3 = r['pencil'].split(';')
        out.append(('C', r['sha16_cnf'], ' '.join([k_, s_, r['type'], M, T or '-', B2 or '-', B3 or '-', r['t'], r['Z']]), int(r['nodes'])))
for o in out: print('\t'.join(map(str, o)))
