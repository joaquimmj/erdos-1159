# compute exact x,z,w,u and per-line histograms for a real set in PG(2,p)
import sys, itertools
from collections import Counter
def plane(p):
    pts=[]
    for a in range(p):
        for b in range(p): pts.append((a,b,1))
    for a in range(p): pts.append((a,1,0))
    pts.append((1,0,0))
    lines=pts[:]
    inc=[[i for i,P in enumerate(pts) if sum(x*y for x,y in zip(P,L))%p==0] for L in lines]
    return pts,inc
def norm(P,p):
    P=tuple(c%p for c in P)
    for c in reversed(P):
        if c: inv=pow(c,p-2,p); return tuple(x*inv%p for x in P)
def load(f,p):
    S=[]
    for l in open(f):
        if l.startswith('#') or not l.strip(): continue
        S.append(norm(tuple(map(int,l.split())),p))
    return S
def data(p,S):
    pts,inc=plane(p); idx={P:i for i,P in enumerate(pts)}
    Sset={idx[P] for P in S}
    ltype=[len(Sset.intersection(L)) for L in inc]
    assert min(ltype)>=1 and max(ltype)<=4, (min(ltype),max(ltype))
    through=[[] for _ in pts]
    for li,L in enumerate(inc):
        for P in L: through[P].append(li)
    prof=[tuple(sum(1 for li in through[P] if ltype[li]==j) for j in (1,2,3,4)) for P in range(len(pts))]
    x=Counter(prof[P] for P in Sset); z=Counter(prof[P] for P in range(len(pts)) if P not in Sset)
    t=Counter(ltype)
    return x,z,t,prof,inc,ltype,Sset
if __name__=='__main__':
    p=int(sys.argv[2]); S=load(sys.argv[1],p)
    x,z,t,prof,inc,ltype,Sset=data(p,S)
    t3=t[3]; print('s',len(S),'t',dict(t)); print('x',dict(x)); print('z',dict(z))
    from hist import build,cpsolve
    F,H=build(p,len(S),t3,dict(x),dict(z),star=True,pairs=True)
    print('model with real x,z:',cpsolve(F,tl=300)[0])
