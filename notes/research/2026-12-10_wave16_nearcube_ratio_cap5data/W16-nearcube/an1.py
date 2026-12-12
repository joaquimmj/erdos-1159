import sys
from load import *
from collections import Counter
def cubepart_deg(f):
    c,fac=f.factor()
    cube=0;tot=0
    for g,e in fac:
        cube+=g.total_degree()*3*(e//3); tot+=g.total_degree()*e
    return tot-cube, [(g.total_degree(),e) for g,e in fac]
def analyse(p,S,maxlines=3):
    P,L=inc(p); ld=loads(p,S); Ss=set(S)
    res=[]
    tang=[i for i in range(len(L)) if ld[i]==1]
    for li in tang[:maxlines]:
        u=P[li]; Qi=[j for j in L[li] if j in Ss][0]; Q=P[Qi]
        aff,inf=affine_coords(p,S,u,Q)
        assert inf and inf[0][0]==0
        ctx,R=redei(p,aff)
        G,H,rem=split(p,ctx,R)
        assert not rem
        d=len(aff)-p
        Vg,fac=cubepart_deg(G)
        # per-specialisation defects
        sv=0
        for m in range(p):
            Gm=G.subs({'M':m}) if False else G.compose(ctx.gens()[0],ctx.from_dict({(0,0):m}))
            vm,_=cubepart_deg(Gm) if not Gm.is_constant() else (0,None)
            sv+=vm
        res.append((len(S),d,G.total_degree(),Vg,sv,fac))
    return res
if __name__=='__main__':
    A=allsets()
    p=int(sys.argv[1]); n=int(sys.argv[2])
    for S in A[p][:n]:
        for r in analyse(p,S): print(p,r)
