"""Summarise census JSONL files into a table (out/census_table.tsv) and the pre-registered verdicts."""
import sys, json
import numpy as np
from collections import defaultdict

recs = []
for f in sys.argv[2:]:
    recs += [json.loads(l) for l in open(f)]
OUT = sys.argv[1]


def floor_h4(q, s, C, inS):
    tot = s + (q if inS else 0)
    return max(0, -(-(tot - 3 * (q + 1)) // (C - 3)))


with open(OUT, 'w') as fh:
    fh.write('q\tC\ts\ts/(q+1)\tmin_h4\tmin_h4_out\tmin_h4_in\tmin_h3\tmin_hC-1\tmean_h4\tfloor_out\tfloor_in\t'
             'R1_med\tR1_max\tR2_med\tR2_max\tB_agree\tsource\n')
    for r in sorted(recs, key=lambda r: (r['q'], r['C'], r['s'])):
        q, s, C = r['q'], r['s'], r['C']
        fh.write('\t'.join(map(str, [q, C, s, round(s / (q + 1), 3), r['min_h4'], r['min_h4_out'], r['min_h4_in'],
                                     r['min_h3'], r['min_hC1'], round(r['mean_h4'], 2), floor_h4(q, s, C, False),
                                     floor_h4(q, s, C, True), int(np.median(r['R1_min_h4'])), max(r['R1_min_h4']),
                                     int(np.median(r['R2_min_h4'])), max(r['R2_min_h4']), r['B_agree'],
                                     r['label']])) + '\n')

primes = [r for r in recs if r['q'] >= 23 and all(r['q'] % d for d in range(2, int(r['q'] ** .5) + 1))]
print('records', len(recs), 'prime p>=23', len(primes), 'all B agree', all(r['B_agree'] for r in recs))
for C in (5, 6, 7, 8):
    rs = [r for r in primes if r['C'] == C]
    if not rs:
        continue
    low = [r for r in rs if r['min_h4'] <= 3]
    ratio = [r['min_h4'] / (r['q'] + 1) for r in rs]
    beatR1 = sum(r['min_h4'] > max(r['R1_min_h4']) for r in rs)
    beatR2 = sum(r['min_h4'] > max(r['R2_min_h4']) for r in rs)
    rel = [r['min_h4'] / max(1, np.median(r['R1_min_h4'])) for r in rs]
    print('C=%d n=%d  p range %d..%d  #(m4<=3)=%d (p: %s)  min m4/(p+1)=%.3f  median=%.3f  '
          'beat R1max %d/%d  beat R2max %d/%d  median m4/R1med=%.2f' % (
              C, len(rs), min(r['q'] for r in rs), max(r['q'] for r in rs), len(low),
              sorted(set(r['q'] for r in low)), min(ratio), float(np.median(ratio)), beatR1, len(rs), beatR2, len(rs),
              float(np.median(rel))))
# size dependence: correlation of m4/(p+1) with s/(p+1) and with the R1 median
x = np.array([r['s'] / (r['q'] + 1) for r in primes]); y = np.array([r['min_h4'] / (r['q'] + 1) for r in primes])
z = np.array([np.median(r['R1_min_h4']) / (r['q'] + 1) for r in primes])
print('corr(m4/p, s/p) = %.3f   corr(m4/p, R1med/p) = %.3f   mean(y - z) = %.3f  sd = %.3f' % (
    np.corrcoef(x, y)[0, 1], np.corrcoef(y, z)[0, 1], float((y - z).mean()), float((y - z).std())))
for lo, hi in [(0, 2.5), (2.5, 3.0), (3.0, 3.5), (3.5, 5)]:
    sel = (x >= lo) & (x < hi)
    if sel.any():
        print('s/(p+1) in [%.1f,%.1f): n=%d  m4/(p+1) min %.3f max %.3f   R1med/(p+1) mean %.3f' % (
            lo, hi, sel.sum(), y[sel].min(), y[sel].max(), z[sel].mean()))
