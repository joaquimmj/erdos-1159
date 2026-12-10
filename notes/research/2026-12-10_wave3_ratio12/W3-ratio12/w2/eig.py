import json,sys
from collections import Counter,defaultdict
from pgp import *
from redei import *
from foliation import div_mpm
from gen import affine
def ev(Pd,T,m,p): return sum(c*pow(T,i,p)*pow(m,j,p) for (i,j),c in Pd.items())%p
def dT(Pd,p): return {(i-1,j):c*i%p for (i,j),c in Pd.items() if i and c*i%p}
def dm(Pd,p): return {(i,j-1):c*j%p for (i,j),c in Pd.items() if j and c*j%p}
def neg(Pd,p): return {k:(-c)%p for k,c in Pd.items()}
def analyze(S,p,P,Lines):
    aff,ld=affine(S,p,P,Lines)
    H=H_of(aff,p); G,R=divTpT(H,p); K=div_mpm(R,p)
    v1=neg(K,p); v2=G
    out=Counter()
    for T in range(p):
        for m in range(p):
            k=sum(1 for (a,b) in aff if (T+a*m-b)%p==0)
            a=ev(v1,T,m,p); b=ev(v2,T,m,p)
            if a or b:
                out[(k,'nonsing')]+=1; continue
            J=[[ev(dT(v1,p),T,m,p),ev(dm(v1,p),T,m,p)],[ev(dT(v2,p),T,m,p),ev(dm(v2,p),T,m,p)]]
            tr=(J[0][0]+J[1][1])%p; det=(J[0][0]*J[1][1]-J[0][1]*J[1][0])%p
            # eigenvalues in F_p?
            eig=sorted(x for x in range(p) if (x*x-tr*x+det)%p==0)
            radial = J[0][1]==0 and J[1][0]==0 and J[0][0]==J[1][1]
            out[(k,'rad' if radial else 'nr',tuple(eig) if eig else ('tr',tr,'det',det))]+=1
    return out
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p); sols=json.load(open(sys.argv[2]))
    for S in sols[:int(sys.argv[3])]:
        o=analyze(S,p,P,Lines); print(len(S),dict(sorted(o.items(),key=str)))
