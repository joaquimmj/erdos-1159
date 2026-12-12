"""Exceptional primitive subgroups of PGL(3,p) by generators; BFS closure modulo scalars."""
import numpy as np, itertools
def proj_norm(g,p):
    g=np.array(g,dtype=np.int64)%p
    f=g.flatten()
    for a in f:
        if a: inv=pow(int(a),p-2,p); return tuple(((f*inv)%p).tolist())
def closure(gens,p,limit=5000):
    gens=[np.array(g,dtype=np.int64)%p for g in gens]
    I=proj_norm(np.eye(3,dtype=np.int64),p)
    seen={I:np.eye(3,dtype=np.int64)}; frontier=[np.eye(3,dtype=np.int64)]
    while frontier:
        nf=[]
        for h in frontier:
            for g in gens:
                k=(g@h)%p; key=proj_norm(k,p)
                if key not in seen:
                    seen[key]=k; nf.append(k)
                    if len(seen)>limit: raise ValueError('too big')
        frontier=nf
    return list(seen.values())
def root_of_unity(n,p):
    assert (p-1)%n==0
    for g in range(2,p):
        z=pow(g,(p-1)//n,p)
        if all(pow(z,n//q,p)!=1 for q in range(2,n+1) if n%q==0 and all(q%r for r in range(2,q))): return z
def sqrt_mod(a,p):
    for x in range(p):
        if x*x%p==a%p: return x
def hesse(p):
    w=root_of_unity(3,p)
    T=[[0,1,0],[0,0,1],[1,0,0]]; D=[[1,0,0],[0,w,0],[0,0,w*w]]
    F=[[1,1,1],[1,w,w*w],[1,w*w,w]]; S=[[1,0,0],[0,1,0],[0,0,w]]
    return closure([T,D,F,S],p)
def klein(p):
    z=root_of_unity(7,p)
    T=[[0,1,0],[0,0,1],[1,0,0]]; D=[[z,0,0],[0,z**4%p,0],[0,0,z**2%p]]
    a=lambda k:(pow(z,k,p)-pow(z,7-k,p))%p
    H=[[a(1),a(2),a(4)],[a(2),a(4),a(1)],[a(4),a(1),a(2)]]
    return closure([T,D,H],p)
def icosa(p):
    r5=sqrt_mod(5,p); i2=pow(2,p-2,p); phi=(1+r5)*i2%p; iphi=pow(phi,p-2,p)
    T=[[0,1,0],[0,0,1],[1,0,0]]; D=[[1,0,0],[0,p-1,0],[0,0,p-1]]
    R=[[1,(-phi)%p,iphi],[phi,iphi,p-1],[iphi,1,phi]]
    return closure([T,D,R],p)
if __name__=='__main__':
    print('hesse p=7',len(hesse(7)),'p=13',len(hesse(13)),'p=19',len(hesse(19)))
    print('klein p=29',len(klein(29)),'p=43',len(klein(43)))
    print('icosa p=11',len(icosa(11)),'p=19',len(icosa(19)),'p=29',len(icosa(29)))
def octa(p):
    T=[[0,1,0],[0,0,1],[1,0,0]]; Sw=[[0,1,0],[1,0,0],[0,0,1]]; D=[[p-1,0,0],[0,1,0],[0,0,1]]
    return closure([T,Sw,D],p)
def tetra(p):
    T=[[0,1,0],[0,0,1],[1,0,0]]; D=[[p-1,0,0],[0,p-1,0],[0,0,1]]
    return closure([T,D],p)
def hesse_sub(p):
    w=root_of_unity(3,p)
    T=[[0,1,0],[0,0,1],[1,0,0]]; D=[[1,0,0],[0,w,0],[0,0,w*w]]
    F=[[1,1,1],[1,w,w*w],[1,w*w,w]]
    return closure([T,D,F],p)
def hesse36(p):
    w=root_of_unity(3,p)
    T=[[0,1,0],[0,0,1],[1,0,0]]; D=[[1,0,0],[0,w,0],[0,0,w*w]]
    F=[[1,1,1],[1,w,w*w],[1,w*w,w]]; F2=(np.array(F)@np.array(F))%p
    return closure([T,D,F2],p)
