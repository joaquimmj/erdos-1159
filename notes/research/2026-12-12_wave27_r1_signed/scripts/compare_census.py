"""Compare the 0/1 verdicts (z01 lines of raw_runs.txt) with the wave-24/25 census verdicts
(notes/research/2026-12-12_wave25_singer_barrier/memo.md, section 2, and wave-24 memo)."""
import sys, re
from sympy import primerange
P1 = list(primerange(101, 398)); P2 = list(primerange(401, 998))
exp = {}
cnt7 = {101: 6, 103: 7, 107: 3, 109: 15, 113: 3, 127: 3, 139: 6, 149: 1}
for p in P1: exp[(p, 3, 7)] = cnt7.get(p, 0) > 0
for p in P1: exp[(p, 3, 8)] = p not in (313, 349, 359, 367, 373, 379, 383, 389)
for p in P1: exp[(p, 2, 7)] = False
for p in P1: exp[(p, 2, 8)] = (p == 103)
for p in P2: exp[(p, 3, 7)] = False; exp[(p, 3, 8)] = False
known_counts = {(p, 3, 7): c for p, c in cnt7.items()}
known_counts.update({(101, 3, 8): 2872, (197, 3, 8): 290, (263, 3, 8): 24, (331, 3, 8): 4, (347, 3, 8): 4,
                     (353, 3, 8): 4, (397, 3, 8): 4, (103, 2, 8): 20})
agree = dis = 0; cagree = cdis = 0
for l in open(sys.argv[1]):
    if not l.startswith('z01'): continue
    f = l.split(' : ')[0].split(); p, r, C = int(f[2]), int(f[3]), int(f[4])
    n = int(re.search(r'nsol=(\d+)', l).group(1))
    if (n > 0) == exp[(p, r, C)]: agree += 1
    else: dis += 1; print("DISAGREE", p, r, C, n)
    if (p, r, C) in known_counts:
        if known_counts[(p, r, C)] == n: cagree += 1
        else: cdis += 1; print("COUNT MISMATCH", p, r, C, n, known_counts[(p, r, C)])
print(f"0/1 verdicts vs census: {agree} agree, {dis} disagree; published counts: {cagree} agree, {cdis} differ")
