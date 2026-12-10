import numpy as np, sys, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from singer import singer, factor
def divisors(n):
    f=factor(n); ds=[1]
    for p,e in f.items(): ds=[d*p**i for d in ds for i in range(e+1)]
    return sorted(ds)
def solve(nu,C,tl=60):
    n=len(nu); idx=np.nonzero(nu)[0]
    rows=[];cols=[];vals=[]
    for t in range(n):
        a=(idx+t)%n
        rows+= [t]*len(a); cols+=list(a); vals+=list(nu[idx])
    A=csr_matrix((vals,(rows,cols)),shape=(n,n))
    res=milp(c=np.ones(n),constraints=[LinearConstraint(A,1,C)],integrality=np.ones(n),bounds=Bounds(0,1),options={'time_limit':tl})
    if res.status==0: return 'feas',np.nonzero(res.x>0.5)[0]
    if res.status==2: return 'infeas',None
    return 'unknown',None
if __name__=="__main__":
    Q=int(sys.argv[1]); maxn=int(sys.argv[2]) if len(sys.argv)>2 else 1500
    N,D=singer(Q)
    for m in divisors(N):
        n=N//m
        if m==1 or n>maxn: continue
        nu=np.bincount(D%n,minlength=n)
        out=[]
        for C in range(3,13):
            st,K=solve(nu,C)
            out.append((C,st))
            if st=='feas':
                loads=np.array([nu[(K-t)%n].sum() for t in range(n)])
                print(f"Q={Q} N={N} orbit m={m} quotient n={n} nu-max={nu.max()} : best cap {C} with |K|={len(K)} (|S|={len(K)*m}) loadhist={np.bincount(loads).tolist()}",flush=True)
                break
        else:
            print(f"Q={Q} m={m} n={n}: none up to 12 {out}",flush=True)
        if out and out[-1][1]!='feas': print("  statuses",out)
