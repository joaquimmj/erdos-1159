from scipy.optimize import linprog
import math
def lb(q,K=3):
    N=q*q+q+1;best=None
    for s in range(1,(K-1)*q+K+1):
        c=[1]+[0]*K
        A=[[1]*(K+1),[i for i in range(K+1)],[i*(i-1) for i in range(K+1)]]
        b=[N,s*(q+1),s*(s-1)]
        r=linprog(c,A_eq=A,b_eq=b,bounds=[(0,None)]*(K+1),method='highs')
        if r.status==0:
            v=r.fun
            if best is None or v<best[0]: best=(v,s)
    return best
for q in [5,7,13,31,61]:
    v,s=lb(q); print(q,v,s,math.ceil(v-1e-9), (q*q+q+1))
