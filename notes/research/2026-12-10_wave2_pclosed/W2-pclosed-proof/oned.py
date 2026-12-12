import json,sys
from collections import Counter
from pgp import *
from redei import *
from gen import affine
from tst import status
import flint
def phiP(aff,P_ab,p):
    a0,b0=P_ab
    # line l_P: T = b0 - a0 m ; param t=m
    F=flint.nmod_poly([1],p)
    for (a,b) in aff:
        if (a,b)==P_ab: continue
        # T + a m - b with T=b0-a0 m -> (a-a0) m + (b0-b)
        F*=flint.nmod_poly([(b0-b)%p,(a-a0)%p],p)
    w=flint.nmod_poly([0,p-1]+[0]*(p-2)+[1],p)
    return F%w, F
def oned_mult(phi,p):
    # check (phi d)^p == phi d : iterate D(g)=phi*g'
    g=flint.nmod_poly([0,1],p)
    for _ in range(p): g=phi*g.derivative()
    return g==phi
def info(S,p,P,Lines):
    aff,ld=affine(S,p,P,Lines)
    out=Counter()
    for Pab in aff:
        phi,F=phiP(aff,Pab,p)
        if phi==0: out['phi0']+=1; continue
        roots=[a for a in range(p) if phi(a)==0]
        fac=phi.factor()[1]
        sqf=all(e==1 for f,e in fac)
        nonrat=sum(f.degree()*e for f,e in fac if f.degree()>1)
        out[(phi.degree(),len(roots),nonrat,sqf,oned_mult(phi,p))]+=1
    return out
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p)
    for S in json.load(open(sys.argv[2]))[:int(sys.argv[3])]:
        print(len(S),max(loads(S,Lines)),status(S,p,P,Lines),dict(info(S,p,P,Lines)))
