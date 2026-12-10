import sys, json, random, itertools
import numpy as np
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pg import build

def load(path):
    if path.endswith('.json'):
        d=json.load(open(path)); p=d['p']; N,C=build(p)
        pts=[tuple(int(t) for t in C[i]) for i in d['points']]
        return p,pts
    p=None; pts=[]
    for line in open(path):
        if line.startswith('#'):
            import re
            m=re.search(r'PG\(2,(\d+)\)',line)
            if m: p=int(m.group(1))
            continue
        t=line.split()
        if len(t)==3: pts.append(tuple(int(x) for x in t))
    return p,pts

def monos(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]

def rank_mod(M,p):
    M=[list(r) for r in M]; r=0; rows=len(M); cols=len(M[0]) if rows else 0
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i][c]%p: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow(M[r][c],p-2,p)
        M[r]=[(x*inv)%p for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r

def kernel(M,p):
    # nullspace of M (rows x cols) mod p
    M=[list(r) for r in M]; rows=len(M); cols=len(M[0]); r=0; pivs=[]
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i][c]%p: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow(M[r][c],p-2,p); M[r]=[(x*inv)%p for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        pivs.append(c); r+=1
    free=[c for c in range(cols) if c not in pivs]
    basis=[]
    for f in free:
        v=[0]*cols; v[f]=1
        for i,c in enumerate(pivs): v[c]=(-M[i][f])%p
        basis.append(v)
    return basis

def evalrow(pt,ms,p):
    x,y,z=pt
    return [pow(x,a,p)*pow(y,b,p)*pow(z,c,p)%p for a,b,c in ms]

def mindeg(pts,p):
    for d in range(1,40):
        ms=monos(d)
        M=[evalrow(q,ms,p) for q in pts]
        if rank_mod(M,p)<len(ms): return d, len(ms)-rank_mod(M,p)
    return None

def allpoints(p):
    N,C=build(p); return [tuple(int(t) for t in C[i]) for i in range(N)]

def maxcurve(pts,p,d,trials,rng):
    ms=monos(d); k=len(ms)-1
    E=np.array([evalrow(q,ms,p) for q in pts],dtype=np.int64)
    best=0
    for _ in range(trials):
        sub=rng.sample(range(len(pts)),k)
        ker=kernel([[int(x) for x in E[i]] for i in sub],p)
        for v in ker[:1]:
            cnt=int(np.sum((E@np.array(v,dtype=np.int64))%p==0))
            best=max(best,cnt)
    return best

def maxline(pts,p):
    A=allpoints(p); P=np.array(pts,dtype=np.int64); best=0
    for l in A:
        best=max(best,int(np.sum((P@np.array(l))%p==0)))
    return best

if __name__=='__main__':
    rng=random.Random(1)
    for path in sys.argv[1:]:
        p,pts=load(path)
        s=len(pts)
        md=mindeg(pts,p)
        gen=next(d for d in range(1,60) if (d+1)*(d+2)//2>s)
        # random baseline
        A=allpoints(p)
        rnd=rng.sample(A,s)
        mdr=mindeg(rnd,p)
        tr=3000 if p<40 else 1500
        c2=maxcurve(pts,p,2,tr,rng); c2r=maxcurve(rnd,p,2,tr,rng)
        c3=maxcurve(pts,p,3,tr,rng); c3r=maxcurve(rnd,p,3,tr,rng)
        print(f"{path.split('/')[-1]}: p={p} s={s} cap={maxline(pts,p)} mindeg(S)={md} generic={gen} mindeg(rand)={mdr} maxconic S/rand={c2}/{c2r} maxcubic S/rand={c3}/{c3r}",flush=True)
