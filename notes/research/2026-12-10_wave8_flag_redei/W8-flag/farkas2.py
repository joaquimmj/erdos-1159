import sys, json
import numpy as np
from fractions import Fraction
from scipy.optimize import linprog
from flag import Flag, tvec
from farkas import verify
q,s=int(sys.argv[1]),int(sys.argv[2]); fams=sys.argv[3].split(',')
for t3 in range(0,200):
    t=tvec(q,s,t3)
    if t is None: continue
    F=Flag(q,s,t,minimal=False)
    fam=lambda tag: tag if isinstance(tag,str) else tag[0]
    F.eqs=[e for e in F.eqs if fam(e[2]) in fams]
    used=set(v for row,_,_ in F.eqs for v in row)
    vs=sorted(used,key=str); ix={v:i for i,v in enumerate(vs)}
    m=len(F.eqs); A=np.zeros((m,len(vs))); b=np.zeros(m)
    for k,(row,rhs,tag) in enumerate(F.eqs):
        for v,c in row.items(): A[k,ix[v]]=c
        b[k]=rhs
    # find vertex ray: min sum(yp+yn) s.t. A^T y >=0, b.y=-1
    res=linprog(np.concatenate([np.ones(m),np.ones(m)]),A_ub=np.hstack([-A.T,A.T]),b_ub=np.zeros(len(vs)),A_eq=np.concatenate([b,-b]).reshape(1,-1),b_eq=[-1],bounds=(0,None),method='highs-ds')
    y=res.x[:m]-res.x[m:]
    found=None
    for den in range(1,100000):
        Y=[Fraction(round(v*den),den) for v in y]
        ok,msg=verify(F,Y)
        if ok: found=(Y,msg); break
    print(q,s,t3,t,'CERT '+found[1] if found else 'NOCERT', [ (str(F.eqs[k][2]),str(found[0][k])) for k in range(m) if found and found[0][k]] if found else '')
