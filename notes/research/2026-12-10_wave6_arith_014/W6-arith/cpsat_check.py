import sys
from model import Model,tvec
q=int(sys.argv[1]); layers=tuple(sys.argv[2]); N=q*q+q+1
for s in map(int,sys.argv[3].split(',')):
    D=-(s*s-(4*q+5)*s+4*N)//2
    for t3 in range(D+1):
        t=tvec(q,s,t3)
        if t is None: continue
        M=Model(q,s,t,layers)
        st,_,_=M.solve_cpsat(60)
        r=M.solve_highs(True,60).status
        print(q,s,t3,t,'cpsat',st,'highs',{0:'F',2:'I'}.get(r,r),flush=True)
