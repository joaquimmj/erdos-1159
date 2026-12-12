# flag model (W8 Flag) + exact per-line realizability filter on S-compositions; LP and MILP feasibility per (s,t3)
import sys,time,numpy as np
from flagx import Flag,tvec
def make_filter(q,t):
    cache={}
    def reach(i,Pout):
        if i in cache: return cache[i]
        dims=(t[2]+1,t[3]+1,t[4]+1)
        E=[tuple(b[j-1]-(1 if j==i else 0) for j in (1,2,3,4)) for b in Pout if b[i-1]>=1]
        A=np.zeros(dims,bool); A[0,0,0]=True
        for step in range(q+1-i):
            B=np.zeros(dims,bool)
            for e in E:
                _,e2,e3,e4=e
                if e2>t[2] or e3>t[3] or e4>t[4]: continue
                B[e2:,e3:,e4:] |= A[:dims[0]-e2,:dims[1]-e3,:dims[2]-e4]
            A=B
        cache[i]=A; return A
    def f(i,prof,c,Pout):
        A=reach(i,Pout); n=q+1-i
        if c[1]>=A.shape[0] or c[2]>=A.shape[1] or c[3]>=A.shape[2]: return False
        if sum(c)!=n*q: return False   # each off point contributes sum_j(b_j-d_ij)=q
        return bool(A[c[1],c[2],c[3]])
    return f
if __name__=='__main__':
    q=int(sys.argv[1]); mode=sys.argv[3] if len(sys.argv)>3 else 'lp'
    for s in map(int,sys.argv[2].split(',')):
        res=[]
        for t3 in range(400):
            t=tvec(q,s,t3)
            if not t: continue
            t0=time.time()
            F=Flag(q,s,t,mfilter=make_filter(q,t))
            st,sol=F.solve(mode=='int',time_limit=600)
            res.append((t3,st)); print(' q',q,'s',s,'t3',t3,'t',t,'size',F.size(),mode,st,round(time.time()-t0,1),flush=True)
        print('SUMMARY q',q,'s',s,mode,res,flush=True)
