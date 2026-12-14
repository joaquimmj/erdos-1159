"""run singerk over a prime range; usage: runall.py plo phi k Cmax LO HI maxsec out.jsonl"""
import sys, json
from singerk import run, groups
plo, phi, k, C = map(int, sys.argv[1:5]); LO, HI, ms = float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
out = open(sys.argv[8], 'a')
for p in range(plo, phi + 1):
    if not groups.isprime(p): continue
    for r in run(p, k, C, LO, HI, ms): out.write(json.dumps(r) + '\n')
    out.flush()
