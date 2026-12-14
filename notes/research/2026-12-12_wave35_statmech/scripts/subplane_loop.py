"""Loop-series weight of the subplane loop Gamma = Inc(PG(2,3)) (13 points, 13 lines, 4-regular) at the uniform
Bethe fixed point of PG(2,q), q = 3^r, times the number of such subplanes:  sub * r(Gamma).
r(Gamma) = prod_lines mu4 * prod_points nu4, mu4 = E_bL[prod_{i<=4}(s_i - x)]/(x(1-x))^2, nu4 = E[(s-x)^4]/(x(1-x))^2.
(Chertkov-Chernyak normalisation; variable factor for loop-degree 4.)"""
from math import lgamma, log, exp, comb
from bethe import lbin
def law(q, C, s):
    N = q*q+q+1; k = q+1; m = s*k/N
    js = list(range(1, min(C, k)+1)); lb = [lbin(k, j) for j in js]
    def L(th):
        a = [l+th*j for l, j in zip(lb, js)]; M = max(a); w = [exp(t-M) for t in a]; Z = sum(w); return [t/Z for t in w]
    lo, hi = -200.0, 200.0
    for _ in range(200):
        mid = (lo+hi)/2
        if sum(p*j for p, j in zip(L(mid), js)) < m: lo = mid
        else: hi = mid
    return k, js, L((lo+hi)/2)
def mu(q, C, s, d):
    k, js, p = law(q, C, s); x = sum(pj*j for pj, j in zip(p, js))/k
    # E[prod_{i=1..d}(s_i-x)] for d fixed sites, exchangeable: sum_a binom(d,a) (-x)^{d-a} E[falling(J,a)]/falling(k,a)
    def ff(n, a):
        r = 1
        for t in range(a): r *= (n-t)
        return r
    E = sum(comb(d, a)*(-x)**(d-a)*sum(pj*ff(j, a) for pj, j in zip(p, js))/ff(k, a) for a in range(d+1))
    return E/(x*(1-x))**(d/2), x
def pgl(q): return q**3*(q**3-1)*(q**2-1)
for q, C, s in [(9, 4, 18), (27, 4, 54), (81, 4, 162), (243, 4, 486)]:
    m4, x = mu(q, C, s, 4); nu4 = ((1-x)**4*x + x**4*(1-x))/(x*(1-x))**2
    nsub = pgl(q)/pgl(3)
    lr = 13*log(abs(m4)) + 13*log(nu4)
    print(f'q={q}: x={x:.4f} mu4={m4:.3e} nu4={nu4:.1f}  log|r|={lr:.1f}  log #subplanes={log(nsub):.1f}  log|sub*r|={lr+log(nsub):.1f}')
