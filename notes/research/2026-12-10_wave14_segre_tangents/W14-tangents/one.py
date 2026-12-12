import sys,time
from sat1j4 import solve
p,j,s,m=map(int,sys.argv[1:5]); t=time.time(); r,sol=solve(p,j,s,m,0)
print(p,(1,j,4),'s=',s,'min' if m else 'any','SAT' if r else 'UNSAT',round(time.time()-t,1),sol if r else '',flush=True)
