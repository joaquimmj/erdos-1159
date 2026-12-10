import numpy as np, lp2
from scipy.optimize import linprog
import math
def run(q,s,t3):
    N=q*q+q+1; D=-(s*s-(4*q+5)*s+4*N)//2; t2=D-t3
    t4=(s*(q+1)-2*t2-3*t3-N+D)//3; t1=N-D-t4; t=[t1,t2,t3,t4]
    Po=lp2.profiles(q,s-q-1); Pi=lp2.profiles(q,s-1); no,ni=len(Po),len(Pi)
    A=[];b=[]
    r=np.zeros(no+ni); r[:no]=1; A.append(r); b.append(N-s)
    r=np.zeros(no+ni); r[no:]=1; A.append(r); b.append(s)
    for i in range(4):
        r=np.zeros(no+ni); r[:no]=Po[:,i]; A.append(r); b.append((q-i)*t[i])
        r=np.zeros(no+ni); r[no:]=Pi[:,i]; A.append(r); b.append((i+1)*t[i])
    for i in range(4):
        for j in range(i,4):
            A.append(np.concatenate([Po[:,i]*Po[:,j],Pi[:,i]*Pi[:,j]])); b.append(t[i]*t[j]+(q*t[i] if i==j else 0))
    A=np.array(A);b=np.array(b,float)
    res=linprog(np.zeros(no+ni),A_eq=A,b_eq=b,bounds=[(0,None)]*(no+ni),method='highs')
    print(q,s,D,t,res.status, np.abs(A@res.x-b).max() if res.status==0 else None, (res.x.min() if res.status==0 else None))
run(7,22,7); run(11,19,4); run(19,49,22); run(37,88,46); run(5,9,4)
