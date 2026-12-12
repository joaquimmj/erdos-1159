import sys, flint
from load import *
from an2 import setup
A=allsets(); p=int(sys.argv[1]); n=int(sys.argv[2])
P,L=inc(p)
for S in A[p][:n]:
    ld=loads(p,S); tang=[i for i in range(len(L)) if ld[i]==1]
    for li in tang[:2]:
        aff,ctx,G,H=setup(p,S,li,P,L)
        D=G.resultant(G.derivative('T'),'T')
        Dd={k[1]:int(c) for k,c in D.to_dict().items()}
        pol=flint.nmod_poly([Dd.get(i,0) for i in range(max(Dd)+1)],p)
        c,fac=pol.factor()
        rat=[(f,e) for f,e in fac if f.degree()==1]; non=[(f.degree(),e) for f,e in fac if f.degree()>1]
        print(len(S), 'deg',pol.degree(),'rational part deg',sum(e for f,e in rat),'nonrational', sorted(non))
