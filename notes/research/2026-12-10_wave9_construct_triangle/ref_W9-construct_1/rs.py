import sys; sys.path.insert(0,'scratch/atk/W9-construct')
from singer import singer
from singer_scan import solve_1d
for p,m,C in [(37,201,5),(53,409,6),(61,291,6)]:
    N,D=singer(p)
    mu=[0]*m
    for d in D: mu[d%m]+=1
    st,T=solve_1d(m,mu,C,tlim=150.0)
    print(p,m,C,st,T if st=='SAT' else '',flush=True)
