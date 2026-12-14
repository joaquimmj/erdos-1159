import numpy as np
from scipy.optimize import linprog
from math import comb, factorial
def ff(x,j):
    r=1
    for i in range(j): r*=(x-i)
    return r
def feasible(C,j,mu):
    # vars p_1..p_C >=0, sum=1, sum p_x (x)_i = mu^i for i=1..j ; maximise slack via LP: minimise 0, test feasibility with tolerance
    A=[[1.0]*C]+[[ff(x,i)/max(1,mu**i) for x in range(1,C+1)] for i in range(1,j+1)]
    b=[1.0]+[1.0 for i in range(1,j+1)]
    r=linprog(np.zeros(C),A_eq=A,b_eq=b,bounds=[(0,None)]*C,method='highs')
    return r.status==0
for C in range(4,15):
    out=[]
    for j in range(2,10):
        feas=[mu for mu in np.linspace(1,C,2001) if feasible(C,j,mu)]
        out.append((j,len(feas), (min(feas),max(feas)) if feas else None))
        if not feas: break
    print(C,out[-2:],flush=True)
