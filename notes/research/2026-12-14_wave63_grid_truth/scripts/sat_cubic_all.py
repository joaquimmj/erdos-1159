"""Run sat_cubic over all isomorphism classes of short Weierstrass cubics y^2=x^3+ax+b
((a,b) ~ (u^4 a, u^6 b)), i.e. all smooth plane cubics with a rational flex, up to
projective equivalence.  usage: python3 sat_cubic_all.py p timeout_s [jobs]"""
import sys, subprocess
from concurrent.futures import ThreadPoolExecutor

p = int(sys.argv[1]); tl = sys.argv[2]; jobs = int(sys.argv[3]) if len(sys.argv) > 3 else 3
seen = set(); reps = []
for a in range(p):
    for b in range(p):
        if (4 * a ** 3 + 27 * b * b) % p == 0 or (a, b) in seen:
            continue
        reps.append((a, b))
        for u in range(1, p):
            seen.add((pow(u, 4, p) * a % p, pow(u, 6, p) * b % p))
here = __file__.rsplit('/', 1)[0]
def go(ab):
    a, b = ab
    try:
        r = subprocess.run(['python3', '-B', f'{here}/sat_cubic.py', str(p), str(a), str(b), tl,
                            '--out', f'{here}/../out/sat_p{p}_{a}_{b}.txt'], capture_output=True,
                           text=True, timeout=float(tl) + 10)
        return r.stdout.strip()
    except subprocess.TimeoutExpired:
        return f'{p} {a} {b} UNKNOWN (killed after {tl}s)'
with ThreadPoolExecutor(jobs) as ex:
    for line in ex.map(go, reps):
        print(line, flush=True)
