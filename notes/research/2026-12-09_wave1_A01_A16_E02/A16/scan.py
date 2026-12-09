import numpy as np, math, sys, time, json
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from singer import singer, divisors, isprime
def hexmin(h,e):
    best=10**9
    R=int(math.isqrt(4*h//3+1))+2
    for b in range(-R,R+1):
        for a in range(-R,R+1):
            if (a,b)==(0,0): continue
            if (a+b*e)%h==0:
                best=min(best,max(abs(a),abs(b),abs(a+b)))
    return best
def mincap(mu,M,tl=60):
    # variables z_0..z_{M-1}, C ; minimize C
    rows=[];cols=[];vals=[]
    for t in range(M):
        for r in range(M):
            v=mu[(r-t)%M]
            if v: rows.append(t);cols.append(r);vals.append(v)
    A=csr_matrix((vals,(rows,cols)),shape=(M,M+1)).tolil()
    # lower: A z >=1 ; upper: A z - C <=0
    A1=csr_matrix((vals,(rows,cols)),shape=(M,M+1))
    A2=A1.tolil()
    for t in range(M): A2[t,M]=-1
    A2=A2.tocsr()
    c=np.zeros(M+1);c[M]=1
    lb=np.zeros(M+1);ub=np.ones(M+1);ub[M]=np.inf
    lb[0]=1 # WLOG 0 in K
    cons=[LinearConstraint(A1,1,np.inf),LinearConstraint(A2,-np.inf,0)]
    res=milp(c,constraints=cons,integrality=np.ones(M+1),bounds=Bounds(lb,ub),options={"time_limit":tl})
    if res.x is None: return None,None,res.status
    K=[r for r in range(M) if res.x[r]>0.5]
    lbnd=getattr(res,'mip_dual_bound',None)
    return int(round(res.fun)),lbnd,res.status,K
if __name__=="__main__":
    P0,P1,Mmax,tl=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
    out=[]
    for p in range(P0,P1+1):
        if not isprime(p): continue
        N,D,_=singer(p)
        for M in divisors(N):
            if M in (1,N): continue
            h=N//M
            mu=np.bincount(D%M,minlength=M)
            e=(p+1)%h
            hm=hexmin(h,e) if h>1 else 1
            rec=dict(p=p,M=M,h=h,maxmu=int(mu.max()),hexbound=hm,minmu=int(mu.min()))
            if M<=Mmax and mu.max()<=12:
                t0=time.time()
                r=mincap(mu,M,tl)
                rec.update(cap=r[0],dual=r[1],status=r[2],K=r[3] if len(r)>3 else None,sec=round(time.time()-t0,1))
            out.append(rec)
            print(json.dumps({k:v for k,v in rec.items() if k!='K'}),flush=True)
    json.dump(out,open(f"scan_{P0}_{P1}.json","w"))
