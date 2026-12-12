# exact type-count LP for S=E(F_p) u R, cap C, with E-line counts m_e from (N,F)
import numpy as np, sys
from scipy.optimize import linprog
def mcounts(p,N,F):
    m3=(N*N-3*N+2*F)//6; m2=N-F; m1=N*(p+1)-N*(N+1)//2+F; m0=p*p+p+1-m1-m2-m3
    return [m0,m1,m2,m3]
def feasible(p,N,F,rho,C,integral=False):
    m=mcounts(p,N,F)
    types=[(e,r) for e in range(4) for r in range(0,C-e+1) if e+r>=1]
    A=[];b=[]
    for e in range(4): A.append([1 if t[0]==e else 0 for t in types]); b.append(m[e])
    A.append([t[1] for t in types]); b.append(rho*(p+1))
    A.append([t[1]*(t[1]-1) for t in types]); b.append(rho*(rho-1))
    A.append([t[0]*t[1] for t in types]); b.append(rho*N)
    res=linprog(np.zeros(len(types)),A_eq=A,b_eq=b,bounds=(0,None),method='highs',integrality=[1]*len(types) if integral else None)
    return res.status==0
if __name__=="__main__":
  C=int(sys.argv[1])
  from sympy import primerange
  for p in primerange(11,int(sys.argv[2])):
      bad=[]
      tot=0
      for N in range(p+1-int(2*p**.5),p+2+int(2*p**.5)):
          for F in (0,1,3,9):
              fe=[rho for rho in range(0,3*p) if feasible(p,N,F,rho,C,integral=True)]
              tot+=1
              if not fe: bad.append((N,F))
              elif F==0: pass
      print(p,'infeasible (N,F):',bad, 'of',tot,flush=True)
  