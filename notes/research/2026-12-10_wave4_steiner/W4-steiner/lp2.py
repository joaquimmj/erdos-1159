# local-profile LP with first AND second moment identities, cap-4 blocking sets
import numpy as np, sys, math
from scipy.optimize import linprog
def profiles(q,R):
    out=[]
    for a4 in range(R//3+1):
        for a3 in range((R-3*a4)//2+1):
            a2=R-3*a4-2*a3; a1=q+1-a2-a3-a4
            if a1>=0: out.append((a1,a2,a3,a4))
    return np.array(out,dtype=float)
def feasible(q,s,t2,t3,second=True):
    N=q*q+q+1; D=t2+t3
    num=s*(q+1)-2*t2-3*t3-N+D
    if num%3: return None
    t4=num//3; t1=N-D-t4
    if t1<0 or t4<0: return None
    # consistency with pair identity
    if 2*t2+6*t3+12*t4!=s*(s-1): return None
    t=[t1,t2,t3,t4]
    Po=profiles(q,s-q-1); Pi=profiles(q,s-1)
    no,ni=len(Po),len(Pi)
    A=[];b=[]
    r=np.zeros(no+ni); r[:no]=1; A.append(r); b.append(N-s)
    r=np.zeros(no+ni); r[no:]=1; A.append(r); b.append(s)
    for i in range(4):
        r=np.zeros(no+ni); r[:no]=Po[:,i]; A.append(r); b.append((q+1-(i+1))*t[i])
        r=np.zeros(no+ni); r[no:]=Pi[:,i]; A.append(r); b.append((i+1)*t[i])
    if second:
        for i in range(4):
            for j in range(i,4):
                r=np.concatenate([Po[:,i]*Po[:,j],Pi[:,i]*Pi[:,j]]); A.append(r)
                b.append(t[i]*t[j]+(q*t[i] if i==j else 0))
    A=np.array(A); b=np.array(b,dtype=float)
    sc=np.maximum(1,np.abs(b)); A=A/sc[:,None]; b=b/sc
    res=linprog(np.zeros(no+ni),A_eq=A,b_eq=b,bounds=[(0,None)]*(no+ni),method='highs')
    return res.status==0
if __name__=="__main__":
    second = sys.argv[1]=='2'
    for q in [int(x) for x in sys.argv[2:]]:
        lo=math.ceil((4*q+5)/2-math.sqrt(24*q+9)/2); hi=math.floor((4*q+5)/2+math.sqrt(24*q+9)/2)
        best=None; feas_s=[]
        for s in range(lo,hi+1):
            D=-(s*s-(4*q+5)*s+4*(q*q+q+1))//2
            ok=False
            for t3 in range(D+1):
                f=feasible(q,s,D-t3,t3,second)
                if f: ok=True; break
            if ok:
                feas_s.append(s)
                if best is None or D<best[0]: best=(D,s,t3)
        print(q,"window",lo,hi,"feasible s",feas_s[0] if feas_s else None,"..",feas_s[-1] if feas_s else None,len(feas_s),"min D",best, "3q+9/8=",3*q+1.125,flush=True)
