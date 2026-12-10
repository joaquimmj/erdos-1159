# Singer cyclic model of PG(2,p): points Z_N, lines L_j = D + j. Finds D with p*D = D (multiplier-fixed).
import sys
def mul(a,b,f,p):
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]=(r[i+j]+a[i]*b[j])%p
    for k in (4,3):
        c=r[k]; r[k]=0; r[k-3]=(r[k-3]+c*f[0])%p; r[k-2]=(r[k-2]+c*f[1])%p
    return r[:3]
def pw(a,e,f,p):
    r=[1,0,0]
    while e:
        if e&1: r=mul(r,a,f,p)
        a=mul(a,a,f,p); e>>=1
    return r
def scalar(v): return v[1]==0 and v[2]==0
def singer(p):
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
    # find translate fixed by multiplier p
    Ds=set(D)
    for t in range(N):
        T=set((d+t)%N for d in D)
        if set((p*x)%N for x in T)==T:
            D=sorted(T); break
    else: raise Exception("no fixed translate")
    # verify difference set
    diff=[0]*N
    for a in D:
        for b in D:
            if a!=b: diff[(a-b)%N]+=1
    assert all(diff[i]==1 for i in range(1,N)), "not a planar difference set"
    return N,D
if __name__=="__main__":
    p=int(sys.argv[1]); N,D=singer(p); print(N,D)
