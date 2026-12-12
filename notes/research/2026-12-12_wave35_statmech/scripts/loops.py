"""Pair correlation rho of the uniform Bethe line-belief and the size of the first loop-series layer
(6-cycles = triangles of the plane): Sigma_6 = #triangles * rho^3 (degree-2 variable factors are 1)."""
from math import lgamma, log, exp
from bethe import lbin
def rho(q, C, s):
    N = q*q+q+1; k = q+1; m = s*k/N
    js = list(range(1, min(C, k)+1)); lb = [lbin(k, j) for j in js]
    lo, hi = -200.0, 200.0
    def law(th):
        a = [l+th*j for l, j in zip(lb, js)]; M = max(a); w = [exp(t-M) for t in a]; Z = sum(w); return [t/Z for t in w]
    for _ in range(200):
        mid = (lo+hi)/2
        if sum(p*j for p, j in zip(law(mid), js)) < m: lo = mid
        else: hi = mid
    p = law((lo+hi)/2)
    EJ = sum(pj*j for pj, j in zip(p, js)); EJJ = sum(pj*j*(j-1) for pj, j in zip(p, js))
    x = EJ/k; cov = EJJ/(k*(k-1)) - x*x
    return cov/(x*(1-x))
for q, C, s in [(3, 4, 7), (5, 4, 13), (9, 4, 18), (11, 4, 21), (13, 5, 30), (27, 4, 54), (81, 4, 162), (461, 8, 1813), (1229, 9, 4915)]:
    N = q*q+q+1; r = rho(q, C, s); tri = N*(N-1)*(N-q-1)/6
    print(f'q={q} C={C} s={s}: rho={r:.5f}  q*rho={q*r:.3f}  N*rho={N*r:.1f}  #triangles*rho^3={tri*r**3:.3e}')
