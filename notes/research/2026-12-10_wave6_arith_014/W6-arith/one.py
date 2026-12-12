import sys,time
from model import Model,tvec
q,s,t3=map(int,sys.argv[1:4]); layers=tuple(sys.argv[4]); integer=sys.argv[5]=='int'
t=tvec(q,s,t3); M=Model(q,s,t,layers)
t0=time.time(); r=M.solve_highs(integer=integer,time_limit=float(sys.argv[6]) if len(sys.argv)>6 else 300)
print(q,s,t3,t,layers,'vars',len(M.vars),'eqs',len(M.eqs),'status',r.status,r.message,round(time.time()-t0,1))
