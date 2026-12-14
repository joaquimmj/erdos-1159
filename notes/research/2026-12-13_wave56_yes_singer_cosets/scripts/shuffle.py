#!/usr/bin/env python3
"""Structure test: Singer L versus shuffled L (same value histogram, random positions) for k-coset unions.
usage: python3 shuffle.py census.jsonl... OUT.jsonl   (instances k in {2,3}, 100 <= p <= 1300, 2.5 <= mu <= 6.5)
For each instance: ksearch with Ccap = 20 and 20 shuffles; stores cumulative counts (good T containing 0, C = 1..20)
for the Singer L (seed 0) and each shuffle."""
import sys, json, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))
*ins, out = sys.argv[1:]
inst = sorted({(r['p'], r['m'], r['k']) for f in ins for r in map(json.loads, open(f))
               if r['k'] in (2, 3) and 100 <= r['p'] <= 1300 and 2.5 <= r['mu'] <= 6.5})
with open(out, 'a') as f:
    for p, m, k in inst:
        res = subprocess.run([os.path.join(HERE, 'ksearch'), str(p), str(m), str(k), '20', '20'],
                             capture_output=True, text=True).stdout.strip().split('\n')
        seeds = {}
        for line in res[2:]:
            w = line.split(); seeds[int(w[1])] = [int(x) for x in w[3:23]]
        f.write(json.dumps(dict(p=p, m=m, k=k, cum=seeds)) + '\n'); f.flush()
