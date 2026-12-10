import numpy as np, itertools
from math import comb, factorial
from kappa2 import kap
def fixdist(d):
    # distribution of # fixed points of uniform perm in S_d
    # D_n derangements
    D=[1,0]
    for n in range(2,d+1): D.append((n-1)*(D[-1]+D[-2]))
    return [comb(d,j)*D[d-j]/factorial(d) for j in range(d+1)]
def thin(p,t):
    q=[0.0]*len(p)
    for n,w in enumerate(p):
        for j in range(n+1): q[j]+=w*comb(n,j)*t**j*(1-t)**(n-j)
    return q
for d in range(2,9):
    p=fixdist(d)
    out=[]
    for r in [1.0,4/3,1.5,2.0]:
        best=min((kap(thin(p,t),r),t) for t in np.linspace(0.05,1,39))
        out.append((round(r,3),round(best[0],4),round(best[1],3)))
    print(d,np.round(p,4),out)
