# returns N, D (same as singer.singer) and idx: dict normalized vector -> Singer index
from singer import mul, pw, scalar
def norm(v,p):
    for c in v:
        if c%p:
            inv=pow(c,p-2,p); return tuple((x*inv)%p for x in v)
def singer_full(p):
    N=p*p+p+1
    fac=[q for q in range(2,N+1) if N%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    f=None
    for f0 in range(1,p):
        for f1 in range(p):
            ff=(f0,f1)
            if not scalar(pw([0,1,0],N,ff,p)): continue
            if any(scalar(pw([0,1,0],N//q,ff,p)) for q in fac): continue
            f=ff;break
        if f: break
    pts=[];v=[1,0,0]
    for i in range(N): pts.append(v); v=mul(v,[0,1,0],f,p)
    D=[i for i in range(N) if pts[i][2]==0]
    Ds=set(D)
    for t in range(N):
        T=set((d+t)%N for d in D)
        if set((p*x)%N for x in T)==T: D=sorted(T); break
    idx={norm(pts[i],p):i for i in range(N)}
    return N,D,idx
