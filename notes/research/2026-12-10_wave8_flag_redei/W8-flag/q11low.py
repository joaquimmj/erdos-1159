import sys
from flag import Flag, tvec
from quad import solve_quad
q=int(sys.argv[1])
for s in map(int,sys.argv[2].split(',')):
    for t3 in range(0,3*q*q):
        t=tvec(q,s,t3)
        if not t: continue
        F=Flag(q,s,t); st,_=F.solve(True,60)
        qs='-'
        if st=='FEAS': qs,_=solve_quad(F,100,2)
        print(q,s,t3,t,'flag',st,'flag+Q',qs,flush=True)
