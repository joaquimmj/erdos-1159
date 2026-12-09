import numpy as np, sys
from scipy.optimize import linprog
def profiles(q,s,inside):
    out=[]
    tot=q+1; target=(s-1) if inside else s
    # inside: sum (i-1)a_i = s-1 ; outside: sum i a_i = s  <=> sum (i-1) a_i = s-q-1
    R = (s-1) if inside else (s-q-1)
    for a4 in range(0,R//3+1):
        for a3 in range(0,(R-3*a4)//2+1):
            a2=R-3*a4-2*a3
            a1=tot-a2-a3-a4
            if a2>=0 and a1>=0: out.append((a1,a2,a3,a4))
    return out
def feasible(q,s):
    N=q*q+q+1
    Po=profiles(q,s,False); Pi=profiles(q,s,True)
    no,ni=len(Po),len(Pi)
    nv=4+no+ni  # t1..t4, x, y
    A=[];b=[]
    def row(): return np.zeros(nv)
    r=row(); r[:4]=1; A.append(r); b.append(N)
    r=row(); r[:4]=[1,2,3,4]; A.append(r); b.append(s*(q+1))
    r=row(); r[:4]=[0,2,6,12]; A.append(r); b.append(s*(s-1))
    r=row(); r[4:4+no]=1; A.append(r); b.append(N-s)
    r=row(); r[4+no:]=1; A.append(r); b.append(s)
    for i in range(4):
        r=row(); r[4:4+no]=[pp[i] for pp in Po]; r[i]=-(q+1-(i+1)); A.append(r); b.append(0)
        r=row(); r[4+no:]=[pp[i] for pp in Pi]; r[i]=-(i+1); A.append(r); b.append(0)
    res=linprog(np.zeros(nv),A_eq=np.array(A),b_eq=np.array(b),bounds=[(0,None)]*nv,method='highs')
    return res.status==0
if __name__=="__main__":
    for q in [int(x) for x in sys.argv[1:]]:
        lo=int(np.ceil((4*q+5)/2-np.sqrt(24*q+9)/2)); hi=int(np.floor((4*q+5)/2+np.sqrt(24*q+9)/2))
        feas=[s for s in range(lo,hi+1) if feasible(q,s)]
        w2=( (4*q+5)/2-np.sqrt(16*q+17)/2, (4*q+5)/2+np.sqrt(16*q+17)/2)
        print(q,"window",lo,hi,"LP-feasible s:",feas[0] if feas else None,"..",feas[-1] if feas else None,len(feas),"of",hi-lo+1," D>=q-1 window %.1f..%.1f"%w2, flush=True)
