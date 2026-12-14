"""Is the 'capped-structured' window [j0(C), C] non-empty for every C >= 4?

Even C: F(x) = -prod_{r=1}^C (x - r) vanishes on {1..C} and E_Poisson(mu)[F] < 0 for every mu > 0
(the k = 0 term is -C! < 0 and every k >= C+1 term is negative), so j0(C) <= C (proof in memo, Lemma W).
Odd C: E_Poisson[prod (X - r)] = e^{-mu} (tail(mu) - C!) vanishes at exactly one mu* (tail increasing);
at mu* the order-C moment point lies in the affine hull of the C vertices v(1..C), and it is in the hull iff
all Lagrange weights w_x(mu*) = E_Poisson[l_x(X)] are >= 0.  We compute mu* and min_x w_x(mu*) with mpmath
(60 digits).  A negative minimum means j0(C) <= C.
"""
import mpmath as mp

mp.mp.dps = 60


def tail(mu, C, K=400):
    s = mp.mpf(0)
    term_k = None
    for k in range(C + 1, C + K):
        prod = mp.mpf(1)
        for r in range(1, C + 1):
            prod *= (k - r)
        s += mu ** k / mp.factorial(k) * prod
    return s


def lagrange_weights(mu, C, K=400):
    ws = []
    for x in range(1, C + 1):
        def l(y):
            v = mp.mpf(1)
            for r in range(1, C + 1):
                if r != x:
                    v *= mp.mpf(y - r) / (x - r)
            return v
        s = l(0) + mu ** x / mp.factorial(x)
        for k in range(C + 1, C + K):
            s += mu ** k / mp.factorial(k) * l(k)
        ws.append(mp.e ** (-mu) * s)
    return ws


if __name__ == "__main__":
    print("odd C: mu* (tail = C!), min Lagrange weight at mu*, argmin x, verdict")
    for C in range(5, 42, 2):
        f = lambda m: tail(m, C) - mp.factorial(C)
        # bracket: tail(0)=0 < C!, tail grows; find hi
        lo, hi = mp.mpf("0.01"), mp.mpf(1)
        while f(hi) < 0:
            hi *= 2
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid) < 0:
                lo = mid
            else:
                hi = mid
        mus = (lo + hi) / 2
        ws = lagrange_weights(mus, C)
        mn = min(ws)
        print(C, mp.nstr(mus, 12), mp.nstr(mn, 8), ws.index(mn) + 1, "j0(C) <= C" if mn < 0 else "UNDECIDED")
