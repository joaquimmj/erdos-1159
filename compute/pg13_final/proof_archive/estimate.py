#!/usr/bin/env python3
"""Extrapolate proof-archive sizes and regeneration cost from the stratified sample (repo root).
usage: python3 estimate.py SAMPLE.tsv [SAMPLE2.tsv ...]   (lines written by sample_item.sh / regen_item.sh)
Model per family (all sizes are bytes of zstd-compressed files; the sample used zstd -9, and Z19 = size(-19)/size(-9),
measured on one binary DRAT and one text LRAT file, converts to the archive level -19):
  route C   : per case, compressed LRAT bytes per LOGGED lemma (xccl 'nodes'), times the case's logged lemma total.
              (Cases logged with xccl 1.0/1.2 produce fewer lemmas with the pinned 1.3; the ratio absorbs that.)
  DRAT fam. : compressed DRAT bytes per LOGGED solver second, times the family's logged solver seconds
              (ratio estimator over the sample; the band uses the smallest and largest per-item ratio).
  BLX       : no per-leaf log was archived: mean compressed bytes per sampled leaf times the number of leaves
              (band: smallest and largest sampled leaf).
Time: logged runner hours of the original run (solve + drat-trim) times the overhead factor measured locally
(all steps: solve, drat-trim -L, both LRAT checks, zstd -9) / (solve + drat-trim -L); zstd -19 instead of -9 adds about
1 s per 2 MB of DRAT.  Route C: the logged times already include both checkers (streamed).  BLX: local core-hours of
the sampled leaves times the number of leaves (no per-leaf runner times were archived)."""
import csv, gzip, sys, collections, statistics
Z19 = 0.86
sys.path.insert(0, 'compute/pg13_final/proof_archive')
from inv_routec_lib import routec_rows  # noqa: E402

logged = {}   # (family, item) -> (logged solver s, logged solve+check s)
for l in open('compute/lemmaT25/out/t3_actions_48210142728.txt'):
    w = l.split()
    if w and w[0] == 'ITEM': logged[('T3', w[1])] = (float(w[8]), float(w[8]) + float(w[9]))
for l in open('results/counting/lemmaT/n4/drat_items.txt'):
    w = l.split()
    if w and w[0] == 'ITEM': logged[('T4', w[1])] = (float(w[8]), float(w[8]) + float(w[9]))
B627 = {r['cube']: r for r in csv.DictReader(open('results/q13_627/6-27-t39.tsv'), delimiter='\t')}
for c, r in B627.items(): logged[('B627', c)] = (float(r['cadical_s']), float(r['cadical_s']) + float(r['drat_trim_s']))
for fam, f in (('B739', 'results/q13_724_t39/items_done.txt'), ('B826', 'results/q13_826_all/items_done.txt')):
    for l in open(f):
        w = l.rstrip('\n').split('\t')
        if w[0] == 'ITEM': logged[(fam, w[1])] = (float(w[7]), float(w[7]) + float(w[8]))
for r in csv.DictReader(open('results/q13_825/8-25.tsv'), delimiter='\t'):
    logged[('B825', r['item(k-s-t-M-Z)'])] = (float(r['cadical'][:-1]), float(r['cadical'][:-1]) + float(r['drat_s'][:-1]))
for l in gzip.open('results/q13_826_cnc/w_cnc8_lines_47426266247.txt.gz', 'rt'):
    w = l.split()
    if len(w) > 2 and w[0] in ('cube', 'cover-pure') and w[1] == '8-25' and '[s VERIFIED]' in l:
        d = dict(x.split('=', 1) for x in w if '=' in x)
        key = ('B825C', f"{w[2].split('.')[0]} {d['lits']}") if w[0] == 'cube' else ('B825P', f"{w[2]} {d['nv']}")
        logged[key] = (float(d['solve']), float(d['solve']) + float(d['check']))
RC = routec_rows()   # (case, args) -> logged nodes, logged check_s
NLEAF = {'9-28': 4620 * 220, '10-31': 1980 * 220}
# logged runner core-hours for BLX (no per-leaf times archived): chunk wall times x 4 workers (status notes) [estimate]
BLXH = {'9-28': 80 * 1.5 * 4, '10-31': 198 * 2.1 * 4}

S = []
for f in sys.argv[1:]:
    for r in csv.DictReader(open(f), delimiter='\t'):
        if r.get('verdict') in ('OK', 'OK-DRAT') or r.get('drattrim') == 's_VERIFIED': S.append(r)   # kissat: drat-trim only (RAT)
fl = lambda x: float(x) if x not in ('-', '', None) else 0.0
print('family\tsampled\tstored_kind\tlogged_items\tlogged_runner_h\testimate_GB_zstd19\tband_GB\tlrat_alt_GB\test_runner_h\tnote')
tot = [0, 0, 0]


def localtime(r):
    return sum(fl(r[k]) for k in ('solve_s', 'drattrim_s', 'strict_s', 'lrattrim_s', 'zst_s')) if r['family'] != 'C' else \
        max(fl(r[k]) for k in ('solve_s', 'strict_s', 'lrattrim_s', 'zst_s'))


def drat_family(fam, note=''):
    R = [r for r in S if r['family'] == fam and (fam, r['item']) in logged]
    if not R: return
    L = [v for (f, _), v in logged.items() if f == fam]
    sol = sum(v[0] for v in L); hrs = sum(v[1] for v in L) / 3600
    w = [max(logged[(fam, r['item'])][0], 0.05) for r in R]
    dz = [fl(r['drat_zst_bytes']) * Z19 for r in R]; lz = [fl(r['lrat_zst_bytes']) * Z19 for r in R]
    k = sum(dz) / sum(w); kl = sum(lz) / sum(w); ratios = [a / b for a, b in zip(dz, w)]
    est, lo, hi = k * sol, min(ratios) * sol, max(ratios) * sol
    ov = sum(localtime(r) for r in R) / sum(fl(r['solve_s']) + fl(r['drattrim_s']) for r in R)   # added steps
    if fam == 'B627':   # proof bytes of every cube were logged (text DRAT): use them directly
        lb = sum(float(r['proof_bytes']) for r in B627.values())
        rr = [fl(r['drat_zst_bytes']) * Z19 / float(B627[r['item']]['proof_bytes']) for r in R]
        est, lo, hi = lb * sum(dz) / sum(float(B627[r['item']]['proof_bytes']) for r in R), lb * min(rr), lb * max(rr)
        note += f' logged text DRAT total {lb/1e9:.1f} GB'
    print(f'{fam}\t{len(R)}\tDRAT\t{len(L)}\t{hrs:.1f}\t{est/1e9:.2f}\t{lo/1e9:.2f}-{hi/1e9:.2f}\t{kl*sol/1e9:.1f}\t{hrs*ov:.0f}\t{note}')
    tot[0] += est; tot[1] += hrs * ov


for fam in ('T3', 'T4', 'B627', 'B739', 'B826', 'B825C', 'B825P', 'B825'):
    drat_family(fam, {'T4': 'not used in the proof (Remark tmaxb)', 'B825': 'cross-check only (8-25 primary split)'}.get(fam, ''))
for case in ('9-28', '10-31'):
    R = [r for r in S if r['family'] == 'BLX' and r['item'].startswith(case + '-')]
    if not R: continue
    dz = [fl(r['drat_zst_bytes']) * Z19 for r in R]; lz = [fl(r['lrat_zst_bytes']) * Z19 for r in R]
    n = NLEAF[case]; ov = statistics.mean(localtime(r) for r in R) * n / 3600
    print(f'BLX{case.replace("-", "")}\t{len(R)}\tDRAT\t{n}\t{BLXH[case]:.0f}\t{statistics.mean(dz)*n/1e9:.1f}\t'
          f'{min(dz)*n/1e9:.1f}-{max(dz)*n/1e9:.1f}\t{statistics.mean(lz)*n/1e9:.1f}\t{ov:.0f}\tlocal core-h of the sample x leaves (no per-leaf log)')
    tot[0] += statistics.mean(dz) * n; tot[1] += BLXH[case]
# route C
byc = collections.defaultdict(list)
for r in S:
    if r['family'] == 'C': byc['-'.join(r['item'].split()[:2])].append(r)
cases = sorted({c for c, _ in RC}, key=lambda c: tuple(map(int, c.split('-'))))
craw = ccomp = cl = ch = 0
for c in cases:
    nodes = sum(v[0] for (cc, _), v in RC.items() if cc == c); hrs = sum(v[1] for (cc, _), v in RC.items() if cc == c) / 3600
    R = byc.get(c, [])
    if not R: print(f'C:{c}\t0\tLRAT\t-\t{hrs:.0f}\t-\t-\t-\t-\tnot sampled'); continue
    ln = [RC[(c, r['item'])][0] for r in R]
    rb = sum(fl(r['lrat_bytes']) for r in R) / sum(ln); rz = sum(fl(r['lrat_zst_bytes']) * Z19 for r in R) / sum(ln)
    rr = [fl(r['lrat_zst_bytes']) * Z19 / x for r, x in zip(R, ln)]
    lem = sum(fl(r['lrat_lemmas']) for r in R) / sum(ln)
    print(f'C:{c}\t{len(R)}\tLRAT\t{sum(1 for cc, _ in RC if cc == c)}\t{hrs:.0f}\t{rz*nodes/1e9:.0f}\t'
          f'{min(rr)*nodes/1e9:.0f}-{max(rr)*nodes/1e9:.0f}\t-\t{hrs:.0f}\traw text {rb*nodes/1e12:.1f} TB; pinned-xccl lemmas/logged {lem:.2f}')
    craw += rb * nodes; ccomp += rz * nodes; cl += min(rr) * nodes; ch += max(rr) * nodes
print(f'C total\t\tLRAT\t{len(RC)}\t\t{ccomp/1e12:.1f} TB\t{cl/1e12:.1f}-{ch/1e12:.1f} TB\t\t\traw text {craw/1e12:.0f} TB')
print(f'DRAT families total (route B + frames + T4)\t\t\t\t\t{tot[0]/1e9:.0f} GB\t\t\t{tot[1]:.0f}')
