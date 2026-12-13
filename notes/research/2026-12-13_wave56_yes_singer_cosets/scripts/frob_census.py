#!/usr/bin/env python3
"""Census of unions of j <= 2 orbits of the affine Frobenius A_s(x) = p x + s on Z_m (frob.c), s in {0,1,2} when
p = 1 mod 3 and 3 | m (s = 0 only otherwise; s = 0 is the singer:d:1 family of wave 25b).
usage: python3 frob_census.py PMIN PMAX PART NPARTS OUT.jsonl [JMAX]
Divisors m of N with some union size in the window mean load in [1.5, 8.5]."""
import sys, json, subprocess, os
from census import isprime, divisors  # noqa (same helpers)
HERE = os.path.dirname(os.path.abspath(__file__))
lo, hi, part, nparts, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
jmax = int(sys.argv[6]) if len(sys.argv) > 6 else 2
primes = [p for p in range(max(lo, 5), hi + 1) if isprime(p)][part::nparts]
with open(out, 'a') as f:
    for p in primes:
        N = p * p + p + 1
        for m in divisors(N):
            if m < 7: continue
            if not (1.5 <= 3 * (p + 1) / m <= 8.5 or 1.5 <= 3 * jmax * (p + 1) / m <= 8.5 or 1.5 <= 6 * (p + 1) / m <= 8.5):
                continue
            if m > 20000: continue
            svals = (0, 1, 2) if (p % 3 == 1 and m % 3 == 0) else (0,)
            for s in svals:
                r = subprocess.run([os.path.join(HERE, 'frob'), str(p), str(m), str(s), str(jmax), '12', '1.5', '8.5'],
                                   capture_output=True, text=True).stdout.strip().split('\n')
                for line in r[1:]:
                    w = line.split(); j = int(w[1]); cum = [int(x) for x in w[3:15]]
                    best = None if w[16] == 'none' else int(w[16])
                    reps = [int(x) for x in w[18:]] if best else None
                    f.write(json.dumps(dict(p=p, m=m, d=N // m, s=s, j=j, cum=cum, best=best, reps=reps)) + '\n')
                f.flush()
