import ind
from ind import *
# GF(9)=F3[i]/(i^2+1), element a+3b
def mul(u,v):
    a,b=u%3,u//3; c,d=v%3,v//3
    return ((a*c-b*d)%3)+3*((a*d+b*c)%3)
def add(u,v): return (u%3+v%3)%3+3*((u//3+v//3)%3)
def plane9():
    q=9; pts=[(x,y,1) for x in range(q) for y in range(q)]+[(x,1,0) for x in range(q)]+[(1,0,0)]
    idx={p:i for i,p in enumerate(pts)}
    lines=[[i for i,(x,y,z) in enumerate(pts) if add(add(mul(a,x),mul(b,y)),mul(c,z))==0] for (a,b,c) in pts]
    assert all(len(L)==10 for L in lines); return pts,idx,lines
ind.plane=lambda q: plane9()
for sh in ('U3','U2','B0'):
    pts,lines,R=ind.rows(9,sh,[(0,0,1),(0,1,1),(1,0,1)]); ok,S=solve(len(pts),R); print(9,sh,ok,len(S) if ok else '')
