#!/usr/bin/env python3
"""Summarise out/mincap_q*.txt: per (q, |H|), bounds lo <= min_H C <= hi over the cyclic groups of that order.
Per group: lo = least C in [4, Cmax] not shown INFEASIBLE (CP-SAT, uncertified) or excluded by Lemma P;
hi = least C found feasible (inf if none).  Usage: python3 summarize_mincap.py ../out/mincap_q*.txt"""
import sys, re
rows = {}
for fn in sys.argv[1:]:
    for line in open(fn):
        m = re.match(r'q=(\d+) m=(\d+) exps=\{([^}]*)\} homology=\(([^)]*)\) orbits=(\d+) result=(\S+)\s+\[([^\]]*)\]', line)
        if not m:
            continue
        q, mm, exps, res, st = int(m.group(1)), int(m.group(2)), m.group(3), m.group(6), m.group(7)
        if st == 'LemmaP':
            lo, hi = int(res[2:]), None
        else:
            lo, hi = None, None
            for tok in st.split():
                c, s = tok.split(':'); c = int(c)
                if s in ('INFEASIBLE', 'LemmaP'):
                    continue
                if lo is None:
                    lo = c
                if s in ('OPTIMAL', 'FEASIBLE'):
                    hi = c; break
            if lo is None:
                lo = int(st.split()[-1].split(':')[0]) + 1
        rows.setdefault((q, mm), []).append((exps, lo, hi))
print('q    |H|  groups  lo<=min C<=hi   per group {exponent triple}: [lo,hi]')
for (q, mm) in sorted(rows):
    res = rows[(q, mm)]
    LO = min(r[1] for r in res)
    his = [r[2] for r in res if r[2] is not None]
    HI = min(his) if his else None
    tag = ('= %d' % LO) if HI == LO else ('in [%d, %s]' % (LO, HI if HI else 'inf'))
    print('%-4d %4d %4d   %-12s  %s' % (q, mm, len(res), tag,
          ' '.join('{0,%s}:[%d,%s]' % (e.split(',', 1)[1], lo, hi if hi else '-') for e, lo, hi in res)))
