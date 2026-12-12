"""Exact check of the closed-form flag+pair family (q=3r+1, s=2q+3, t3=0) inside the full Flag model."""
import sys
from fractions import Fraction as Fr
from collections import defaultdict
from flag import Flag, tvec, TYPES
def family(r):
    q=3*r+1; k=(3*r*r-3*r-4)//2
    A=(r-2,4,0,2*r); B=(r,1,0,2*r+1)
    beta=lambda b:(2*r+1-2*b,3*b,0,r+1-b)
    x={A:4*r+1,B:2*r+4}; z={beta(0):k,beta(1):r*(6*r+5),beta(2):r+2+k}
    if r%2==0:
        c=0; v0=r//2+1; v2=2*r*r+4*r; v4=(2*r*r-3*r)//2; Y=(6*r**3-11*r*r-4*r)//4; assert 4*Y==6*r**3-11*r*r-4*r
    else:
        c=2; v0=(r+1)//2; v2=2*r*r+4*r+1; v4=(2*r*r-3*r-1)//2
        e=0 if r%4==3 else 2; Y=(6*r**3-11*r*r-r+e)//4; assert 4*Y==6*r**3-11*r*r-r+e
    M={'TA':(1,(A,)),'TB':(1,(B,)),'AA':(2,(A,A)),'AB':(2,(A,B)),'BB':(2,(B,B)),
       'F0':(4,(B,B,B,B)),'F2':(4,(A,A,B,B)),'F4':(4,(A,A,A,A))}
    n={'TA':(r-2)*(4*r+1),'TB':r*(2*r+4),'AA':7*r+c,'AB':2*r+4-2*c,'BB':c,'F0':v0,'F2':v2,'F4':v4}
    o={'TA':q,'TB':q,'AA':q-1,'AB':q-1,'BB':q-1,'F0':q-3,'F2':q-3,'F4':q-3}
    sig={'TA':3*r,'TB':3*r+1,'AA':4*r-1,'AB':4*r,'BB':4*r+1,'F0':3*r,'F2':3*r-2,'F4':3*r-4}
    y={'AA':n['AA']*(sig['AA']-o['AA']),'AB':n['AB']*(sig['AB']-o['AB']),'BB':n['BB']*(sig['BB']-o['BB']),
       'F4':0,'F2':Y}
    y['F0']=(3*r**3-4*r*r+r)//2-Y-0 if r%2==0 else None
    # use general solved formulas for F0,TA,TB
    if r%2==0:
        y['F0']=Fr(3*r**3-4*r*r+r,2)-Y; y['TA']=Fr(12*r**3-33*r*r+19*r,2)-2*Y; y['TB']=-3*r**3+11*r*r-8*r+2*Y
    else:
        y['F0']=Fr(3*r**3-4*r*r+r,2)-Y; y['TA']=Fr(12*r**3-33*r*r+19*r,2)-2*Y+4; y['TB']=-3*r**3+11*r*r-8*r+2*Y-4
    sol={}
    for a,v in x.items(): sol[('x',a)]=v
    for b,v in z.items(): sol[('z',b)]=v
    for l,(i,MM) in M.items():
        if n[l]: sol[('w',i,MM)]=n[l]
        u2=y[l]; u1=n[l]*sig[l]-2*u2; u0=n[l]*o[l]-n[l]*sig[l]+u2
        for bb,val in ((2,u2),(1,u1),(0,u0)):
            assert val>=0 and Fr(val).denominator==1, (r,l,bb,val)
            if val: sol[('u',i,MM,beta(bb))]=int(val)
    return sol, x, z
def pairs_check(F, sol):
    """Q1 and Q2 exactly."""
    X={a:sol.get(('x',a),0) for a in F.Pin}; Z={b:sol.get(('z',b),0) for b in F.Pout}
    bad=0
    for a in F.Pin:
        for a2 in F.Pin:
            lhs=sum(v*M.count(a)*(M.count(a2)-(a==a2)) for (kk,i,*rest),v in [] ) if False else 0
            lhs=0
            for key,v in sol.items():
                if key[0]=='w' and key[1]>=2:
                    M=key[2]; lhs+=v*M.count(a)*(M.count(a2)-(1 if a==a2 else 0))
            if lhs!=X[a]*X[a2]-(X[a] if a==a2 else 0): bad+=1
    for b in F.Pout:
        for a in F.Pin:
            lhs=sum(v*key[2].count(a) for key,v in sol.items() if key[0]=='u' and key[3]==b)
            if lhs!=Z[b]*X[a]: bad+=1
    return bad
for r in range(int(sys.argv[1]),int(sys.argv[2])):
    q=3*r+1; s=2*q+3; t=tvec(q,s,0)
    sol,x,z=family(r)
    F=Flag(q,s,t)
    missing=[k for k in sol if k not in F.vidx]
    print('r',r,'q',q,'t',t,'missing',missing[:2],'linear violations',F.check(sol)[:3],'pair violations',pairs_check(F,sol),flush=True)
