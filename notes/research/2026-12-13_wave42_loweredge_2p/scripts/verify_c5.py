import json, sys, glob, os
sys.path.insert(0, os.path.dirname(__file__))
from plane import lines_of, loads, profile
base = sys.argv[1]
for f in sorted(glob.glob(os.path.join(base, 'ls_p*.jsonl')) + glob.glob(os.path.join(base, 'sat_q*.jsonl'))):
    rows = [json.loads(l) for l in open(f)]
    q = rows[0]['q']; C = rows[0]['C']
    Ls = lines_of(q)
    best = None; ok = 0
    for d in rows:
        ld = loads(d['S'], Ls)
        if min(ld) >= 1 and max(ld) <= C:
            ok += 1
            if best is None or len(d['S']) < len(best['S']): best = d
    print(os.path.basename(f), 'q=%d C=%d valid %d/%d' % (q, C, ok, len(rows)),
          'min|S|=%s = 2q%+d' % (len(best['S']), len(best['S']) - 2*q) if best else '', profile(best['S'], Ls) if best else '')
