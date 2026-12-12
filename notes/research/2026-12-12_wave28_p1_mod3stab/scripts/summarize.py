"""Summarise data/load_patterns.tsv by cap C (unique witnesses only)."""
import csv, collections, sys
rows = list(csv.DictReader(open(sys.argv[1]), delimiter='\t'))
seen, U = set(), []
for r in rows:
    k = (r['p'], r['s'], r['off'], r['ex3/p'])
    if k not in seen:
        seen.add(k); U.append(r)
print('rows', len(rows), 'unique', len(U), 'non-blocking', sum(r['min'] != '1' for r in U),
      'identity failures', sum(r['checkW'] != 'True' for r in U))
g = collections.defaultdict(list)
for r in U:
    if r['min'] != '1':
        continue  # non-blocking sets (near-misses) are excluded from the table
    g[int(r['C'])].append(r)
F = float
for C in sorted(g):
    R = sorted(g[C], key=lambda r: int(r['p']))
    def rng(k):
        v = [F(r[k]) for r in R if r[k] != 'nan']
        return '%.2f..%.2f' % (min(v), max(v)) if v else '-'
    big = R[-1]; p = int(big['p'])
    ex = min(F(big['ex%d/p' % k]) for k in (2, 3, 4, 5)) / p
    exx = min(F(big['exx%d/p' % k]) for k in (3, 4, 5)) / p
    print('C=%d n=%d p=%s..%s s/p=%.2f..%.2f QC/p2=%s phi3=%s rho=%s rand_rho=%s | at p=%d: min_r,c ex/p2=%.2f, pair ex/p2=%.2f, off/p2=%.2f'
          % (C, len(R), R[0]['p'], big['p'], min(int(r['s']) / int(r['p']) for r in R),
             max(int(r['s']) / int(r['p']) for r in R), rng('QC/p2'), rng('phi3'), rng('rho_min'),
             rng('rand_rho'), p, ex, exx, F(big['off/p']) / p))
