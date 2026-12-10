import sys, math, time
from model import Model, tvec
q=int(sys.argv[1]); layers=tuple(sys.argv[2]); integer=sys.argv[3]=='int'
tl=float(sys.argv[4]) if len(sys.argv)>4 else 60
N=q*q+q+1
lo=math.ceil((4*q+5)/2-math.sqrt(24*q+9)/2); hi=math.floor((4*q+5)/2+math.sqrt(24*q+9)/2)
t0=time.time()
summary={}
for s in range(lo,hi+1):
    D2=-(s*s-(4*q+5)*s+4*N)
    if D2<0 or D2%2: continue
    D=D2//2
    res=[]
    for t3 in range(D+1):
        t=tvec(q,s,t3)
        if t is None: continue
        M=Model(q,s,t,layers)
        r=M.solve_highs(integer=integer,time_limit=tl)
        st={0:'F',2:'I',1:'?'}.get(r.status,str(r.status))
        res.append((t3,st))
    feas=[t3 for t3,st in res if st=='F']; unk=[t3 for t3,st in res if st=='?']
    summary[s]=(D,feas,unk)
    print(f"q={q} s={s} D={D} s%3={s%3} feasible t3={feas} unknown={unk} tested={len(res)}",flush=True)
fs=[s for s in summary if summary[s][1] or summary[s][2]]
print("SUMMARY q",q,layers,'int' if integer else 'lp',"surviving s:",fs,"minD",min((summary[s][0] for s in fs),default=None),"time",round(time.time()-t0,1))
