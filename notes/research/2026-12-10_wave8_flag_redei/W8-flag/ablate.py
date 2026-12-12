import sys
from flag import Flag, tvec
q=int(sys.argv[1]); s=int(sys.argv[2])
fams=['x0','z0','F2','F1','U1','U2','U3','P2','SS','OS']
for t3 in range(0,200):
    t=tvec(q,s,t3)
    if t is None: continue
    F=Flag(q,s,t,minimal=False)
    allq=F.eqs
    fam=lambda tag: tag if isinstance(tag,str) else tag[0]
    keep=set(fams)
    for f in fams:
        F.eqs=[e for e in allq if fam(e[2]) in keep-{f}]
        if F.solve(False,60)[0]=='INFEAS': keep.discard(f)
    F.eqs=[e for e in allq if fam(e[2]) in keep]
    print(s,t3,t,'needed families:',sorted(keep),F.solve(False,60)[0],flush=True)
