"""Table of mean uncovered fraction after (truncate to cap K) + random capped fill, per family, p, K;
and a fit of the fixed-K uncovered fraction against ln p.  usage: python3 summarize.py data_batch2.txt data_batch3.txt"""
import sys, re, math, collections
d = collections.defaultdict(list)
for fn in sys.argv[1:]:
    for line in open(fn):
        if 'fracunc' not in line or 'K=' not in line: continue
        fam = line.split()[0]
        if fam.split(':')[0] in ('mono', 'tern', 'terntheta'): fam = fam.split(':')[0] + (':sqrt(p),3' if fam.startswith('mono') else ':r=round(log3(6p))')
        kv = dict(t.split('=', 1) for t in line.split()[1:] if '=' in t)
        d[(fam, int(kv['K']), int(kv['p']))].append(float(kv['fracunc']))
fams = sorted(set(k[0] for k in d)); ps = sorted(set(k[2] for k in d))
for K in (6, 8):
    print('K=%d  mean uncovered fraction (3 fill seeds)' % K)
    print('%-16s' % 'family' + ''.join('%9d' % p for p in ps) + '   slope d(frac)/d(ln p)')
    for f in fams:
        row = [sum(d[(f, K, p)]) / len(d[(f, K, p)]) if d[(f, K, p)] else None for p in ps]
        xs = [math.log(p) for p, v in zip(ps, row) if v is not None]; ys = [v for v in row if v is not None]
        n = len(xs)
        if n < 3: continue
        mx = sum(xs) / n; my = sum(ys) / n
        sl = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        print('%-16s' % f + ''.join('%9.4f' % v if v is not None else '%9s' % '-' for v in row) + '   %+.4f' % sl)
    print()

# log-log slope d ln(frac) / d ln p  (a family with bounded cap must reach frac <= 1/N ~ p^-2, i.e. slope <= -2)
print('log-log slope of the fixed-K uncovered fraction (needed for a bounded-cap family: <= -2)')
for K in (6, 8):
    for f in fams:
        pts = [(math.log(p), math.log(sum(d[(f, K, p)]) / len(d[(f, K, p)]))) for p in ps if d[(f, K, p)]]
        if len(pts) < 3: continue
        n = len(pts); mx = sum(x for x, _ in pts) / n; my = sum(y for _, y in pts) / n
        sl = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
        print('  K=%d %-30s %+.3f' % (K, f, sl))
# fit of the repo records: largest p with a verified cap <= K
rec = [(7, 197), (8, 461), (9, 1229)]
xs = [math.log(p) for _, p in rec]; ys = [k for k, _ in rec]
mx = sum(xs) / 3; my = sum(ys) / 3
b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); a = my - b * mx
print('repo records (cap 7 @197, 8 @461, 9 @1229):  K ~ %.2f + %.2f ln p' % (a, b))
