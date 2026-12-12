import json,sys
from pc import *

def rank_mod(M,p):
    M=[r[:] for r in M]; rk=0; nr=len(M); nc=len(M[0]) if M else 0
    for c in range(nc):
        piv=None
        for r in range(rk,nr):
            if M[r][c]%p: piv=r;break
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; inv=pow(M[rk][c],-1,p)
        M[rk]=[x*inv%p for x in M[rk]]
        for r in range(nr):
            if r!=rk and M[r][c]%p:
                f=M[r][c]; M[r]=[(a-f*b)%p for a,b in zip(M[r],M[rk])]
        rk+=1
    return rk
def pg(v1,v2,p,e):
    dv=add(diffT(v1,p),diffm(v2,p),p)
    mons=[(i,j) for i in range(e+1) for j in range(e+1-i)]
    cols=[]
    for (i,j) in mons:
        h={(i,j):1}
        img=add(add(mul(v1,diffT(h,p),p),mul(v2,diffm(h,p),p),p),mul(dv,h,p),p)
        cols.append(img)
    keys=sorted(set(k for c in cols for k in c))
    M=[[c.get(k,0) for c in cols] for k in keys]
    return len(mons)-(rank_mod(M,p) if keys else 0)
p=int(sys.argv[1]); P,idx,Lines=build(p)
for i in map(int,sys.argv[3].split(',')):
    S=json.load(open(sys.argv[2]))[i]
    aff=affchart(S,p,P,Lines); G,K=GK(aff,p)
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    d=max(i+j for (i,j) in list(v1)+list(v2)); e=(p-1)*(d-1)-3
    ld=loads(S,Lines); t3=sum(1 for x in ld if x>=3); N2=d*d+d+1-t3
    pred=Fr=(p-1)*((p+1)*N2-6*d*(p-d))/(24*p)
    print(len(S),max(ld),'d',d,'e',e,'pg',pg(v1,v2,p,e),'pred chi-1',pred)
