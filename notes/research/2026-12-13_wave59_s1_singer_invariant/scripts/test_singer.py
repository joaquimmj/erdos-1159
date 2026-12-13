import cmath, sys
from singer import *
for q in [2,3,4,5,7,8,9,11,13,27]:
    N, D = singer_D(q)
    ok = check_difference_set(N, D)
    # |L^|^2 = q for every proper divisor m
    worst = 0
    for m in divisors(N):
        if m in (1,): continue
        L = L_of(N, D, m)
        for c in range(1, m):
            z = sum(L[x] * cmath.exp(2j*cmath.pi*c*x/m) for x in range(m))
            worst = max(worst, abs(abs(z)**2 - q))
    # multiplier p fixes D up to translation
    p = min(factor(q))
    Ds = set(D); pD = sorted((p*x) % N for x in D)
    fixed = any(set((y + t) % N for y in pD) == Ds for t in range(N))
    print(q, N, 'diffset', ok, 'max||L^|^2-q|', round(worst, 9), 'pD translate of D', fixed)
