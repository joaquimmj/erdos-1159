from review2_ind import *
from sympy import n_order
# Purity test at primes: is g_u^2/q a root of unity (order | 4 m p)?
pure_hits = 0; tested = 0
for p in [7,11,13,17,19,23,29,31,37,43,47,53,61,67,71,79,83,89,97,101,103,107,109,113,127]:
    N = p*p+p+1
    for m in divisors(N):
        if m in (1, N): continue
        _, _, L = profile(p, 1, m); c = np.arange(m)
        for u in range(1, m):
            g = np.sum(L*np.exp(2j*np.pi*u*c/m)); z = g*g/p
            tested += 1
            K = 4*m*p
            if abs(z**K - 1) < 1e-6: pure_hits += 1; print("pure?", p, m, u)
print("purity tests", tested, "hits", pure_hits)
# control: pure at q=9 m=7, q=81 m=73
for (p,r,m) in [(3,2,7),(3,4,73)]:
    q,N,L = profile(p,r,m); c=np.arange(m)
    zs=[np.sum(L*np.exp(2j*np.pi*u*c/m))**2/q for u in range(1,m)]
    print("control", q, m, all(abs(z**(4*m*p)-1)<1e-6 for z in zs))
# Prop E gap: repeated-pattern correlations A(h)=sum (L(c))_2 L(c+h) vs A(-h)
for p, m in [(61,13),(1,0)][:1]:
    pass
for p in [127, 151, 211]:
    N = p*p+p+1
    for m in divisors(N):
        lam = (p+1)/m
        if not (0.5 <= lam <= 6): continue
        _, _, L = profile(p, 1, m)
        L2 = L*(L-1)
        A = np.array([np.sum(L2*np.roll(L, -h)) for h in range(m)])
        Am = A[(-np.arange(m)) % m]
        print("p", p, "m", m, "lam", round(lam,2), "max|A(h)-A(-h)|", int(np.max(abs(A-Am))), "main", round((p+1)*p*(p-1)/m**2,1))
# 3^9 factor check
q = 3**9; N = q*q+q+1
print("3^9 N", N, factorint(N), 8209*47197 == N)
for m in [8209, 47197]:
    print(m, "ord3 mod m", n_order(3, m), "-1 in <3>?", any(pow(3,i,m)==m-1 for i in range(n_order(3,m))),
          "lift s in {1,3}:", [(3**(3*s)-1) % m == 0 for s in (1,3)])
