import sys; sys.path.insert(0,'.')
from rlp import *
for q in map(int,sys.argv[1].split(',')):
    N=q*q+q+1; W=[s for s in range(1,N+1) if s*s-(4*q+5)*s+4*N<=0]
    bf=[];pf=[];t2z=[]
    for s in W:
        lab,R,B,cols=build(q,s)
        ok,_=feas_float(R,B) if R[0] else (False,None)
        if ok: bf.append(s)
        ft=[]
        for t in tvecs(q,s):
            lab,R,B,cols=build(q,s,t,True)
            if cols and feas_float(R,B)[0]: ft.append(t)
        if ft: pf.append(s)
        if ft and all(t[1]==0 for t in ft): t2z.append((s,ft))
    print(q,'window',W[0],W[-1],'base feas',bf,'LP2 feas',pf,'t2=0 only',t2z,flush=True)
