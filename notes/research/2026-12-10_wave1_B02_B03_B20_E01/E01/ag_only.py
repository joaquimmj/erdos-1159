import sys,time
from sat_cap import solve
from geom import aff_lines
p=int(sys.argv[1]); C=int(sys.argv[2])
n,A=aff_lines(p); t=time.time(); r,S=solve(n,A,C); print('AG',p,C,r,len(S) if S else None,round(time.time()-t,1),S)
