import math, sys
from scipy.optimize import linprog
def polybound(q,s,k,up,bmax,cmax):
    N=q*q+q+1; best=None; arg=None
    for b in range(0,bmax):
        crange = range(1,cmax) if up else range(-b,0)
        for c in crange:
            u=b*(q+1)+c*k
            R=N*b*(b+1)+s*c*(2*b+c+1)
            D0=(math.isqrt(4*R+1)-1)//2   # max D with D(D+1)<=R
            if u> D0 and (best is None or D0<best): best=D0; arg=(b,c)
    return best,arg
def lpmax(q,s,k,C,up,lo=1):
    N=q*q+q+1; js=list(range(lo,C+1))
    A=[[1]*len(js),[j for j in js],[j*(j-1) for j in js]]
    bb=[N,s*(q+1),s*(s-1)]
    obj=[-(1 if ((j>=k) if up else (j<=k)) else 0) for j in js]
    r=linprog(obj,A_eq=A,b_eq=bb,bounds=[(0,None)]*len(js),method='highs')
    if r.status!=0: return None
    return -r.fun
if __name__=="__main__":
    C=int(sys.argv[1]); qs=[int(a) for a in sys.argv[2:]]
    for q in qs:
        hits=[]
        for s in range((3*q+3)//2,(C-1)*(q+1)+2):
            for k in range(1,C+1):
                for up in (True,False):
                    L=lpmax(q,s,k,C,up)
                    if L is None: continue
                    P,arg=polybound(q,s,k,up,q+3,2*q+4)
                    if P is not None and P < math.floor(L+1e-9):
                        hits.append((s,k,up,P,round(L,2),arg))
        feas=[s for s in range((3*q+3)//2,(C-1)*(q+1)+2) if lpmax(q,s,1,C,True) is not None]
        print("C",C,"q",q,"LP-feasible s:",(min(feas),max(feas)) if feas else None,"hits:",len(hits),flush=True)
        for h in hits[:15]: print("   ",h)
