# Standard-equation LP lower bound for e_K(q): min t0 s.t. sum t_i=N, sum i t_i=s(q+1), sum i(i-1) t_i = s(s-1), 0<=i<=K
# (valid in ANY projective plane of order q), minimized over integer s.
from scipy.optimize import linprog
import sys
def lb(q,K):
    N=q*q+q+1; best=None
    for s in range(0,(K-1)*(q+1)+2):
        A=[[1]*(K+1),[i for i in range(K+1)],[i*(i-1) for i in range(K+1)]]
        b=[N,s*(q+1),s*(s-1)]
        r=linprog([1]+[0]*K,A_eq=A,b_eq=b,bounds=[(0,None)]*(K+1),method='highs')
        if r.status==0:
            v=r.fun
            if best is None or v<best[0]: best=(v,s)
    return best
for q in [int(x) for x in sys.argv[2:]]:
    K=int(sys.argv[1]); v,s=lb(q,K); N=q*q+q+1
    import math
    print(f"q={q} K={K} LP_lower={v:.2f} -> e_K>={math.ceil(v-1e-9)} at s={s}  ratio={v/N:.4f}")
