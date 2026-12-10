import sys, math
from torus_scan import primroot, nu_hist, canon, solve
from torus_build import build
p, C = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 30
g = primroot(p); lg = [0]*p; a = 1
for i in range(p-1): lg[a] = i; a = a*g % p
seen = set(); n = p-1; stats = {}
for r in range(2, p-1):
    if math.gcd(r, n) > 2 or math.gcd(r-1, n) > 2: continue
    cK = canon(p, r)
    if cK in seen: continue
    seen.add(cK)
    nu = nu_hist(p, r, g, lg)
    if max(nu) > C: continue
    st, B, V = solve(p, r, nu, lg, C, tlim=tl)
    stats[st] = stats.get(st, 0) + 1
    if st == 'SAT':
        k = build(p, r, B, V, f'twit/torus_p{p}_r{r}_C{C}.txt'); print('SAT', p, r, C, 'b', len(B), 'V', V, '|S|', k, flush=True); break
print(p, C, stats)
