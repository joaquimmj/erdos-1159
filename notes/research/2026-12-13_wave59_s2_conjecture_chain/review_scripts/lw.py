from mpmath import mp, mpf, exp, factorial, findroot, nsum, inf, quad
mp.dps=40
import itertools
def tail(mu,C):
    # sum_{k>C} mu^k/k! prod_{r=1..C}(k-r)
    s=mpf(0); k=C+1
    while True:
        term = mu**k/factorial(k)
        pr=1
        for r_ in range(1,C+1): pr*= (k-r_)
        s+= term*pr; k+=1
        if k> C+400: break
    return s
def lagr_w(mu, C):
    # w_x = E_Poisson[l_x(X)] with l_x Lagrange basis on {1..C}, degree C-1;
    # compute via factorial moments: express l_x in falling factorial basis by solving
    import mpmath
    nodes=list(range(1,C+1))
    # E[f(X)] for poly f: use sum over k up to large
    ws=[]
    for x in nodes:
        def lx(k):
            v=mpf(1)
            for y in nodes:
                if y!=x: v*= mpf(k-y)/(x-y)
            return v
        E = exp(-mu)*sum(mu**k/factorial(k)*lx(k) for k in range(0,C+300))
        ws.append(E)
    return ws
for C in [5,7,9,11]:
    f = lambda mu: tail(mu,C)-factorial(C)
    mus = findroot(f, mpf(2))
    w = lagr_w(mus, C)
    print(C, 'mu*=', mp.nstr(mus,10), 'min w =', mp.nstr(min(w),6), 'sum w =', mp.nstr(sum(w),6))
# even C sign check
for C in [4,6,8]:
    for mu in [0.5,1,2,3,C]:
        v = exp(-mu)*((-1)**C*factorial(C)+tail(mpf(mu),C))
        assert v>0
print('even ok')
