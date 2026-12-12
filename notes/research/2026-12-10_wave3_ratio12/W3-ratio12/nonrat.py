import sys,json
from core import *
from pcl import pstatus
def minimal(S,Lines,ld):
    return all(any(x in L and ld[li]==1 for li,L in enumerate(Lines)) for x in S)
def ratio_types(aff,p):
    W=tpt(p); out=Counter()
    for P0 in aff:
        F=F_P(aff,P0,p); phi=F%W; c=(F-phi)//W; dphi=phi.derivative()
        if phi==0: out['phi0']+=1; continue
        for f,e in phi.factor()[1]:
            if e>1: out[('nonreduced',f.degree())]+=1; continue
            cf=c%f; df=dphi%f
            if cf==0 or df==0: out[('zero-eig',f.degree())]+=1; continue
            # ratio r = c/phi' mod f
            g,s,t=df.xgcd(f); r=(cf*s)%f
            out[('Fp' if r.degree()<=0 else 'notFp', f.degree()>1)]+=1
    return out
p=int(sys.argv[1]);P,Lines=build(p); res=Counter()
for fn in sys.argv[3:]:
    for S in json.load(open(fn))[:int(sys.argv[2])]:
        ld=loads(S,Lines)
        if len(S)-p-1>=p or not minimal(S,Lines,ld): continue
        aff=affine(S,p,P,Lines);G,K=redei(aff,p); st=pstatus(G,K,p)
        o=ratio_types(aff,p)
        key=(st, 'notFp' if any(k[0]=='notFp' for k in o if isinstance(k,tuple)) else '-', 'nonred' if any(k[0]=='nonreduced' for k in o if isinstance(k,tuple)) else '-', 'zero' if any(k[0]=='zero-eig' for k in o if isinstance(k,tuple)) else '-')
        res[key]+=1
for k,v in sorted(res.items(),key=str): print(k,v)
