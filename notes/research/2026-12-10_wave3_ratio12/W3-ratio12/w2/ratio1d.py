import json,sys
from collections import Counter
import flint
from pgp import *
from gen import affine
from oned import phiP
def ratios(S,p,P,Lines):
    aff,ld=affine(S,p,P,Lines)
    out=Counter()
    for Pab in aff:
        phi,F=phiP(aff,Pab,p)
        w=flint.nmod_poly([0,p-1]+[0]*(p-2)+[1],p)
        c=(F-phi)//w
        assert c*w+phi==F
        dphi=phi.derivative()
        for f,e in phi.factor()[1]:
            # ratio normal/tangent = c/phi' mod f
            # inverse of dphi mod f via xgcd
            g,s,t=dphi.xgcd(f) if hasattr(dphi,'xgcd') else (None,None,None)
            r=(c*s)%f
            # line count type for rational root
            typ='nonrat' if f.degree()>1 else 'rat'
            if f.degree()==1:
                a=(-int(f[0])*pow(int(f[1]),-1,p))%p
                typ='rat e=%d'%sum(1 for (x,y) in aff if (x,y)!=Pab and ((Pab[1]-Pab[0]*a)+x*a-y)%p==0)
            out[(typ,f.degree(),e,str(r))]+=1
    return out
p=int(sys.argv[1]); P,idx,Lines=build(p)
for S in json.load(open(sys.argv[2]))[:int(sys.argv[3])]:
    for k,v in sorted(ratios(S,p,P,Lines).items()): print(k,v)
    print()
