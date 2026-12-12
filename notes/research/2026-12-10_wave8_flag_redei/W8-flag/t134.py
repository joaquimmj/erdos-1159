import sys, time
from flag import Flag, tvec
from quad import solve_quad
for q in map(int,sys.argv[1].split(',')):
    for s in range(q,3*q+5):
        for t3 in range(0,3*q*q):
            t=tvec(q,s,t3)
            if not t or t[2]!=0: continue
            F=Flag(q,s,t); st,sol=F.solve(True,60)
            qs='-'
            if st=='FEAS':
                qs,_=solve_quad(F,60,2)
            print(q,s,t,'Pin',len(F.Pin),'flag',st,'flag+Q',qs,flush=True)
