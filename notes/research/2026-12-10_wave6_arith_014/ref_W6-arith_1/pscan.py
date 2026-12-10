import sys, numpy as np, math
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
def profs(q,w):
    out=[]
    for a4 in range(q+2):
        for a3 in range(q+2-a4):
            a2=w-2*a3-3*a4
            if a2<0 or a2+a3+a4>q+1: continue
            out.append((q+1-a2-a3-a4,a2,a3,a4))
    return out
def tvec(q,s,t3):
    N=q*q+q+1
    # solve t1,t2,t4
    A=np.array([[1,1,1],[1,2,4],[0,2,12]],float)
    b=np.array([N-t3, s*(q+1)-3*t3, s*(s-1)-6*t3],float)
    x=np.linalg.solve(A,b); xr=np.round(x)
    if np.max(abs(x-xr))>1e-9 or min(xr)<0: return None
    return {1:int(xr[0]),2:int(xr[1]),3:t3,4:int(xr[2])}
def run(q,s,t,integer=False,minimal=False):
    N=q*q+q+1
    PS=profs(q,s-1); PO=profs(q,s-q-1)
    if minimal: PS=[a for a in PS if a[0]>=1]
    V=[(1,a) for a in PS]+[(0,a) for a in PO]
    rows=[];rhs=[]
    rows.append([1 if v[0] else 0 for v in V]); rhs.append(s)
    rows.append([0 if v[0] else 1 for v in V]); rhs.append(N-s)
    for i in range(4):
        rows.append([v[1][i] if v[0] else 0 for v in V]); rhs.append((i+1)*t[i+1])
        rows.append([0 if v[0] else v[1][i] for v in V]); rhs.append((q-i)*t[i+1])
        for j in range(i,4):
            rows.append([v[1][i]*v[1][j] for v in V]); rhs.append(t[i+1]*t[j+1]+(q*t[i+1] if i==j else 0))
    A=np.array(rows,float);b=np.array(rhs,float)
    if not integer:
        r=linprog(np.zeros(len(V)),A_eq=A,b_eq=b,bounds=(0,None),method='highs')
        return r.status==0
    r=milp(np.zeros(len(V)),constraints=LinearConstraint(A,b,b),integrality=np.ones(len(V)),bounds=Bounds(0,np.inf))
    return r.status==0
q=int(sys.argv[1]); integer=len(sys.argv)>2
N=q*q+q+1
for s in range(1,3*q):
    D=-(s*s-(4*q+5)*s+4*N)/2
    if D<0: continue
    feas=[]
    for t3 in range(0,int(D)+1):
        t=tvec(q,s,t3)
        if t is None: continue
        if run(q,s,t,integer): feas.append(t3)
    print(q,s,'D',D,'feasible t3:',feas,flush=True)
