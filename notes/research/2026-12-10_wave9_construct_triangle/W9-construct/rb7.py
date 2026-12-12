import sys, random
from random_baseline import solve
p, k, C, seed = map(int, sys.argv[1:5]); rng = random.Random(seed); n = p-1; res = {}
for _ in range(k):
    nu = [0]*n
    for v in range(p-2): nu[rng.randrange(n)] += 1
    st = solve(n, nu, C, tlim=20) if max(nu) <= C else 'MAXNU'
    res[st] = res.get(st, 0) + 1
print(p, 'C', C, res)
