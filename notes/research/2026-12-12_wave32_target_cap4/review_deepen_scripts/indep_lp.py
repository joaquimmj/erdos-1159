# Independent re-implementation of the level-1 type LP + Cor T*/Lemma T cut (written from the definitions).
import sys, json
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
def spectrum(p,s,t4):
    N=p*p+p+1
    # sum_i C(i,2) t_i = C(s,2), sum i t_i=(p+1)s, sum t_i=N  (no 0-lines, max load 4)
    for t3 in range(0,N):
        t2x2 = s*(s-1)-6*t3-12*t4
        if t2x2<0: break
        if t2x2%2: continue
        t2=t2x2//2; t1=(p+1)*s-2*t2-3*t3-4*t4
        if t1>=0 and t1+t2+t3+t4==N: return [t1,t2,t3,t4]
def types(p,total):
    out=[]
    for u2 in range(p+2):
        for u3 in range(p+2-u2):
            for u4 in range(p+2-u2-u3):
                u1=p+1-u2-u3-u4
                if u1+2*u2+3*u3+4*u4==total: out.append((u1,u2,u3,u4))
    return out
def build(p,s,k,t):
    N=p*p+p+1
    S=[(1,u) for u in types(p,s-1+(p+1)) ]  # point of S: sum_i (i-1)u_i = s-1  <=> sum i u_i = s-1+p+1
    S=[(1,u) for _,u in S if u[0]>=1 and u[3]<=k]
    O=[(0,u) for u in types(p,s)]
    cols=S+O
    def row(c):
        ins,u=c; r=[ins,1-ins]
        for i in range(4): r+= [u[i], ins*u[i]]
        for i in range(4):
            for j in range(i,4): r.append(u[i]*(u[i]-1)//2 if i==j else u[i]*u[j])
        return r
    b=[s,N-s]
    for i in range(4): b+=[(p+1)*t[i],(i+1)*t[i]]
    for i in range(4):
        for j in range(i,4): b.append(t[i]*(t[i]-1)//2 if i==j else t[i]*t[j])
    return cols,[row(c) for c in cols],b
def cube_inc(c,w):
    ins,u=c
    if ins: return 0
    # R off S is cube direction of a w-line l through it iff all other lines through R have load 1 or 4
    if u[w-1]==0: return 0
    rest=list(u); rest[w-1]-=1
    return u[w-1] if rest[1]==0 and rest[2]==0 else 0
def cuts(p,s,t,cols):
    res={}
    for w in range(1,5):
        r=s-w-p
        if r>=3 and r%3==0 and r//3<=p-2 and t[w-1]>0:
            f=r//3; a=[cube_inc(c,w) for c in cols]
            if any(a): res[w]=(f,a,((p+2*f)//3)*t[w-1])
    return res
def run(p,k,s,t4):
    t=spectrum(p,s,t4); cols,R,b=build(p,s,k,t)
    A=np.array(R,float).T; kr=[-(1 if c[0] and c[1][3]==k else 0) for c in cols]
    base=linprog(np.zeros(len(cols)),A_ub=[kr],b_ub=[-1],A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    C=cuts(p,s,t,cols); rho={}
    for w,(f,a,bd) in C.items():
        r=linprog(-np.array(a,float),A_ub=[kr],b_ub=[-1],A_eq=A,b_eq=b,bounds=(0,None),method='highs')
        rho[w]=round(-r.fun/bd,4) if r.status==0 else None
    Aub=[kr]+[C[w][1] for w in C]; bub=[-1]+[C[w][2] for w in C]
    cut=linprog(np.zeros(len(cols)),A_ub=Aub,b_ub=bub,A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    return dict(p=p,k=k,s=s,t4=t4,t=t,base=base.status==0,cut_feas=cut.status==0,rho=rho)
if __name__=='__main__':
    p,k,s=map(int,sys.argv[1:4])
    for t4 in map(int,sys.argv[4].split(',')): print(json.dumps(run(p,k,s,t4)),flush=True)
