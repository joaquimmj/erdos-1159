import sys, json
from flag import Flag, tvec
from quad import solve_quad
q,s=int(sys.argv[1]),int(sys.argv[2])
t3=[t3 for t3 in range(3*q*q) if tvec(q,s,t3) and tvec(q,s,t3)[2]==0][0]
t=tvec(q,s,t3); F=Flag(q,s,t)
st,sol=F.solve(True,60); print(q,s,t,'Pin',F.Pin,'flag',st,flush=True)
qs,qsol=solve_quad(F,90,2); print('flag+Q',qs)
if qsol:
    json.dump({str(k):v for k,v in qsol.items()},open(f'q134_q{q}_s{s}.json','w'))
    for k,v in sorted(qsol.items(),key=str):
        if k[0] in 'xzw': print(k,v)
