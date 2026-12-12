import sys, math
from model import Model,tvec
for q in map(int,sys.argv[1:]):
    N=q*q+q+1; res=[]
    for s in (math.floor((4*q+5)/2), math.ceil((4*q+5)/2)):
        D=-(s*s-(4*q+5)*s+4*N)//2; ok=[]
        for t3 in range(D+1):
            t=tvec(q,s,t3)
            if t is None: continue
            M=Model(q,s,t,('P','m'))
            r=M.solve_highs(True,60)
            if r.status==0:
                val={v:int(round(r.x[M.vidx[v]])) for v in M.vars}
                if not M.check(val): ok.append(t3); break
        res.append((s,D,ok))
    print(q,res,flush=True)
