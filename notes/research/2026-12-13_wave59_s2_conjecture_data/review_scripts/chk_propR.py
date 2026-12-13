import sys; sys.path.insert(0,'.')
from mypg import *
from chk_a3 import inv3, apply
import numpy as np
def affine(G,S,line):
    F=G.F; q=G.q
    lp=[G.P[i] for i in np.nonzero(G.I[line])[0]]
    W,V=lp[0],lp[1]; O=[G.P[i] for i in range(G.N) if not G.I[line,i]][0]
    Bi=inv3(F,[[W[r],V[r],O[r]] for r in range(3)])
    A=[];inf=[]
    for i in S:
        v=apply(F,Bi,G.P[i])
        if v[2]==0: inf.append(v)
        else:
            iz=F.inv[v[2]]; A.append((int(F.mul[iz,v[0]]),int(F.mul[iz,v[1]])))
    return A,inf
def phihat(p,A):
    # dp[k][y] where k=|A| mod 2p
    dp=np.zeros((2*p,p,p),dtype=object); dp[0,0,0]=1
    for (a,b) in A:
        nd=dp.copy()
        nd=nd+np.roll(np.roll(np.roll(dp,1,axis=0),a,axis=1),b,axis=2)
        dp=nd
    ph=np.zeros((p,p,p),dtype=object)
    for r in range(p): ph[r]=dp[r]-dp[r+p]
    return ph
def const_along(p,ph,d):
    a,b=d
    for r in range(p):
        for x in range(p):
            for y in range(p):
                if ph[r,x,y]!=ph[r,(x+a)%p,(y+b)%p]: return False
    return True
S_all,pl=sets()
for lab,q,S in S_all:
    if lab not in ('q7_cap4','q11_cap4'): continue
    G=pl(q); x=G.loads(S)
    tang=[l for l in range(G.N) if x[l]==1]
    l0=tang[0]; A,inf=affine(G,S,l0); d0=inf[0]
    ph=phihat(q,A)
    # direction of d0 in affine coords
    dd=(d0[0],d0[1])
    others=[(1,m) for m in range(q) if (1,m)!=dd and (m*0+1,m)!=dd]+[(0,1)]
    others=[o for o in others if not (o[0]*dd[1]-o[1]*dd[0])%q==0]
    print(lab,'const along d0:',const_along(q,ph,dd),' const along another dir:',const_along(q,ph,others[0]))
    # damage: delete a point that is the unique point of a line not through d0
    loadsA={}
    for (a,b) in A: pass
    # find line not through d0 with exactly one affine point of S (and not meeting S at infinity)
    import itertools
    found=False
    for m in range(q):
        if (1,m)==dd or (dd[0]!=0 and m*dd[0]%q==dd[1]%q): continue
        for c in range(q):
            pts=[P for P in A if (P[1]-m*P[0])%q==c]
            if len(pts)==1:
                A2=[P for P in A if P!=pts[0]]
                print('  damaged copy const along d0:',const_along(q,phihat(q,A2),dd)); found=True; break
        if found: break
