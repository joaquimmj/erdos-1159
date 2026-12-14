from review2_ind import *
rng = random.Random(11)
# 1. profile sanity + difference set + Prop 1 + V2,V3
cases = [(7,1,3),(11,1,7),(11,1,19),(3,2,7),(3,2,13),(13,1,61),(5,2,7),(5,2,31),(2,4,7),(2,4,13),(2,5,7),(7,2,19),(3,4,73)]
maxd = 0
for p, r, m in cases:
    q, N, L = profile(p, r, m)
    # difference-set property: sum_c L(c)L(c+h) = d + q[h=0]
    d = N//m
    ac = [int(np.sum(L*np.roll(L, -h))) for h in range(m)]
    assert ac[0] == d+q and all(x == d for x in ac[1:]), (p, r, m, ac[:3])
    for k in (1, 2, 3):
        T = rng.sample(range(m), k)
        Lam = loads(L, T)
        for j in (2, 3, 4):
            if (m-1)**(j-1) > 200000: continue
            dr = ff(Lam, j); fo = M_formula(L, T, j, q)
            maxd = max(maxd, abs(dr-fo)/max(1, abs(dr)))
            # M2 exact
            if j == 2:
                rho = k/m; assert abs(dr - (rho**2*q*(q+1) - rho + rho**2)) < 1e-9
print("Prop1 max rel diff", maxd)
# V3 and kappa3 identity
q, N, L = profile(11, 1, 19); m = 19; c = np.arange(m)
g = np.array([np.sum(L*np.exp(2j*np.pi*u*c/m)) for u in range(m)])
print("|g_u|^2 range", np.min(abs(g[1:])**2), np.max(abs(g[1:])**2), "g0", g[0].real)
