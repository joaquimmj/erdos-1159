from review2_ind import *
rng = random.Random(3)
# SM bound: prime powers and primes, j=3..6
worst = {j: 0 for j in range(3, 7)}; nsets = 0
fields = [(p,1) for p in [7,11,13,17,19,23,29,31,37,43,47,53,61,67,71,79,83,89,97,101,103,107,109,113,127,131,137]] + [(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),(3,2),(3,3),(3,4),(5,2),(5,3),(7,2),(11,2)]
for p, r in fields:
    q = p**r; N = q*q+q+1
    for m in divisors(N):
        if m == 1: continue
        _, _, L = profile(p, r, m)
        for k in sorted(set([1, 2, 3, max(1, m//3), max(1, m//2), m-1, m])):
            if k > m: continue
            T = rng.sample(range(m), k); Lam = loads(L, T); mu = k*(q+1)/m
            nsets += 1
            for j in range(3, 7):
                worst[j] = max(worst[j], abs(ff(Lam, j)-mu**j)/sm_bound(j, mu, m, q))
print("SM sets", nsets, "worst ratio", worst)
# char 3 table
for (p, r, m) in [(3,2,7),(3,2,13),(3,4,73),(3,4,91),(3,4,511),(3,4,7)]:
    q, N, L = profile(p, r, m); Lam = loads(L, [0]); mu = (q+1)/m
    print(q, m, N//m, round(mu,3), "M3", round(ff(Lam,3),3), round(mu**3,3), "M4", round(ff(Lam,4),3), round(mu**4,3), "maxL", L.max())
q, N, pts = line_L(3, 3); print("q=27 N", N, isprime(N), "ell_1 size", len(pts))
