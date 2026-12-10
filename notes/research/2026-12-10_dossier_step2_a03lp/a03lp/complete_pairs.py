import json, re, glob, sys
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import t_from, window
certs = {}
for d in map(json.loads, open(sys.argv[1])):
    certs.setdefault((d['q'], d['s']), set()).add(tuple(d['t']))
tot = bad = 0; qs = set()
for f in sorted(glob.glob('pairs*.log')):
    if 'full' in f: continue
    for l in open(f):
        m = re.match(r'(\d+) window (\d+) (\d+) .*infeasible s \[(.*)\]', l)
        if not m: continue
        q = int(m.group(1)); qs.add(q); N = q*q+q+1
        for s in [int(v) for v in m.group(4).split(',') if v.strip()]:
            D = -(s*s-(4*q+5)*s+4*N)//2
            need = set(tuple(int(v) for v in t) for t in (t_from(q, s, x) for x in range(D+1)) if all(v.denominator == 1 and v >= 0 for v in t))
            tot += 1
            if need != certs.get((q, s), set()): bad += 1; print('incomplete', q, s, len(need), len(certs.get((q, s), ())))
print('LP2: q covered', len(qs), 'infeasible (q,s)', tot, 'incomplete', bad)
