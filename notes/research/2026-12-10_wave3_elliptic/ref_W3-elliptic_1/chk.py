import json,sys,itertools
from collections import Counter
def pts(p):
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
def ec(a,b,p):
    out=[(0,1,0)]
    for x in range(p):
        for y in range(p):
            if (y*y-x**3-a*x-b)%p==0: out.append((x,y,1))
    return out
def ecadd(P,Q,a,p):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q: l=(3*P[0]*P[0]+a)*pow(2*P[1],p-2,p)%p
    else: l=(Q[1]-P[1])*pow(Q[0]-P[0],p-2,p)%p
    x=(l*l-P[0]-Q[0])%p; return (x,(l*(P[0]-x)-P[1])%p)
def run(f):
    d=json.load(open(f)); p,C,a,b,S=d['p'],d['C'],d['a'],d['b'],d['S']
    P=pts(p); lines=P
    SP=[P[i] for i in S]; Sset=set(S)
    assert len(set(S))==len(S)
    inc=lambda l,x:(l[0]*x[0]+l[1]*x[1]+l[2]*x[2])%p==0
    loads=[sum(inc(l,x) for x in SP) for l in lines]
    print(f,"p",p,"|S|",len(S),"min",min(loads),"max",max(loads),sorted(Counter(loads).items()))
    # find embedded curves contained in S: all embeddings |2O+P0|
    aff=[q for q in ec(a,b,p)[1:]]
    Epts=[None]+[(x,y) for (x,y,z) in aff]
    N=len(Epts)
    found=[]
    for P0 in Epts:
        cand=[]
        for x in P:
            X,Y,Z=x
            if P0 is None: v=(Y*Y*Z-(X**3+a*X*Z*Z+b*Z**3))%p
            else:
                x0,y0=P0; v=(Y*Y*X-x0*Y*Y*Z-2*y0*Y*Z*Z-X*X*Z-x0*X*Z*Z-(x0*x0+a)*Z**3)%p
            if v==0: cand.append(x)
        ci=set(P.index(c) for c in cand)
        if len(ci)==N and ci<=Sset: found.append((P0,len(ci)))
    print(" N=",N,"embeddings contained in S:",found[:5],len(found))
    return p,S,P,found,a,b
if __name__=="__main__":
    for f in sys.argv[1:]: run(f)
