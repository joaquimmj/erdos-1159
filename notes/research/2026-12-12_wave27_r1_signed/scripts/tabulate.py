"""Build the per-(p, r, C) verdict table from raw_runs.txt (run_all.sh output).
usage: tabulate.py raw_runs.txt > verdicts.txt"""
import sys, re
from collections import defaultdict
R = defaultdict(dict)
for l in open(sys.argv[1]):
    tag = l.split()[0]; f = l.split(' : ')[0].split()
    p, r, C = int(f[2]), int(f[3]), int(f[4])
    rest = l.split(' : ')[1]
    if 'TIMEOUT' in rest: v = 'TIMEOUT'
    elif tag == 'sa': v = 'SOL' if 'SUMMARY SOL' in rest else ('none(best=%s)' % re.search(r'best=(\d+)', rest).group(1))
    else: v = int(re.search(r'nsol=(\d+)', rest).group(1))
    R[(p, r, C)][tag] = v
print("# p r C | 0/1 classes (T containing 1) | n0w2 | n1 | sa | signed verdict")
print("# n0w2: weights in {0,1,2} (<= 2 orbits of weight 2), exhaustive; n1: exactly one orbit of weight -1,")
print("#   weights in {-1,0,1,2}, exhaustive; sa: local search, weights in {-1,0,1,2}, unrestricted support.")
print("# signed verdict: SOL if any solution; EXH(n<=1) if n0w2 = n1 = 0 (exhaustive for at most one")
print("#   negative orbit); '-' when the signed runs were not needed (0/1 already SOL).")
for (p, r, C) in sorted(R, key=lambda k: (k[1], k[2], k[0])):
    d = R[(p, r, C)]; z = d.get('z01', '?')
    n0, n1, sa = d.get('n0w2', '-'), d.get('n1', '-'), d.get('sa', '-')
    if isinstance(z, int) and z > 0: sv = 'SOL(0/1)'
    elif any(isinstance(x, int) and x > 0 for x in (n0, n1)) or sa == 'SOL': sv = 'SOL(signed)'
    elif n0 == 0 and n1 == 0: sv = 'EXH(n<=1)'
    elif n0 == 0 and n1 == 'TIMEOUT': sv = 'EXH(n=0); n=1 TIMEOUT'
    else: sv = 'not run'
    print(f"{p} {r} {C} | {z} | {n0} | {n1} | {sa} | {sv}")
