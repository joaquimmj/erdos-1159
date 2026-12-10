import json, math, sys
import numpy as np
def plane(p):
    N=p*p+p+1; C=np.zeros((N,3),dtype=np.int64)
    for x in range(p):
        for y in range(p): C[x*p+y]=(x,y,1)
    for x in range(p): C[p*p+x]=(x,1,0)
    C[p*p+p]=(1,0,0)
    inc=((C@C.T)%p==0)   # inc[l,P]
    return N,C,inc
def idx(v,p):
    x,y,z=[int(t)%p for t in v]
    if z: i=pow(z,p-2,p); return ((x*i)%p)*p+(y*i)%p
    if y: i=pow(y,p-2,p); return p*p+(x*i)%p
    return p*p+p
def load_txt(fn,p):
    S=set()
    for ln in open(fn):
        ln=ln.strip()
        if ln and not ln.startswith('#'): S.add(idx(ln.split()[:3],p))
    return S
def analyze(name,p,S):
    N,C,inc=plane(p); s=len(S)
    v=np.zeros(N,dtype=np.int64); v[list(S)]=1
    n=inc.astype(np.int64)@v
    Cap=int(n.max()); assert n.min()>=1, name
    t=[int((n==i).sum()) for i in range(Cap+1)]
    # identities
    assert sum(t)==N and sum(i*t[i] for i in range(len(t)))==s*(p+1) and sum(i*(i-1)*t[i] for i in range(len(t)))==s*(s-1)
    beta=s*(p+1)/N; var=p*s*(N-s)/N**2
    assert abs(((n-beta)**2).mean()-var)<1e-9
    best=None; succ=0; viol=0
    for b in range(0,p+4):
        for c in range(-b,4*p):
            if b==0 and c==0: continue
            mu_max=max(b,b+c)
            R=N*b*(b+1)+s*c*(2*b+c+1)
            V=np.sort(b*(p+1)+c*n)[::-1]
            Dm=0
            for D in range(1,N+1):
                if V[D-1]>=D: Dm=D
                else: break
            if Dm>=1:
                m=Dm*(Dm+1)-R
                if best is None or m>best[0]: best=(m,b,c,Dm)
                if m>0: succ+=1
            # Cantelli check: for each threshold family
    # Cantelli |{n>=k}|<=X
    cv=0
    for k in range(1,Cap+1):
        for up in (1,0):
            r=(k-beta) if up else (beta-k)
            if r<=0: continue
            X=N*var/(var+r*r)
            x=int((n>=k).sum()) if up else int((n<=k).sum())
            if x>X+1e-9: cv+=1
    print(name,"q",p,"s",s,"cap",Cap,"t",t,"t2+t3",t[2]+t[3] if Cap>=3 else None,"primal best",best,"#success",succ,"cantelli viol",cv,flush=True)
R='/home/user/erdos-1159/results/'
B='/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/'
for fn,p in [('q7_cap4.txt',7),('q11_cap4.txt',11),('q13_cap5.txt',13),('q13_cap5_illes_pisinger24.txt',13),('q17_cap5.txt',17),('q19_cap5.txt',19)]:
    analyze(fn,p,load_txt(R+fn,p))
for p in [11,17,19,29,31]:
    d=json.load(open(B+f'best_p{p}.json')); analyze(f'best_p{p}',p,set(d['points']))
