import json,sys,re
from fractions import Fraction as Fr
from pgp import *
from gen import affine
from sings import sing_data
from hj import cval
from pg import pg
from tst import status
def check(S,p,P,Lines,dopg=True):
    aff,ld=affine(S,p,P,Lines)
    out=sing_data(aff,p)
    cnt={}; tot=0; deg0=0; o4=0
    for line in out.split("\n"):
        mm=re.match(r"(AFF|INF) kappa (\d+) (-?\d+)",line)
        if mm:
            k=int(mm.group(2)); n=int(mm.group(3)); 
            if n>0: cnt[k]=cnt.get(k,0)+n
        mm=re.match(r"(AFF|INF) det0 (\d+)",line)
        if mm: deg0+=int(mm.group(2))
        mm=re.match(r"ORIG4 sing (\d+)",line)
        if mm: o4=int(mm.group(1))
        mm=re.match(r"ORIG4 trdet (-?\d+) (-?\d+)",line)
        if mm and o4:
            t,dd=int(mm.group(1))%p,int(mm.group(2))%p
            if dd==0: deg0+=1
            else:
                k=t*t*pow(dd,-1,p)%p; cnt[k]=cnt.get(k,0)+1
        mm=re.match(r"AFF total (\d+) d (\d+)",line)
        if mm: d=int(mm.group(2))
    N=sum(cnt.values())
    Sc=Fr(0)
    for k,n in cnt.items():
        qs=[q for q in range(1,p) if ((1+q)**2-k*q)%p==0]
        if not qs: return ("kappa w/o F_p ratio",k)
        Sc+=n*cval(p,qs[0])
    K2=Fr(((p-1)*(d-1)-3)**2,p)
    chi=(3+K2+Sc)/12
    pgv=pg(aff,p)[2] if dopg else None
    return dict(s=len(S),cap=max(ld),d=d,N=N,expectedN=d*d+d+1,deg0=deg0,types=cnt,chi_pred=chi,pg=pgv,status=status(S,p,P,Lines))
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p)
    sols=json.load(open(sys.argv[2]))
    for i in map(int,sys.argv[3].split(",")):
        print(check(sols[i],p,P,Lines,dopg=(len(sys.argv)<5)))
