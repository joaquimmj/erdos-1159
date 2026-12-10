# PG(2,4) over GF(4): elements 0,1,w,w^2 as 0..3; build plane; check Baer subplane and Hermitian unital
import itertools
add=lambda a,b:a^b
L=[0,1,2,3]; exp=[1,2,3]; log={1:0,2:1,3:2}
def mul(a,b):
    if a==0 or b==0: return 0
    return exp[(log[a]+log[b])%3]
def norm(v):
    for x in v:
        if x: inv=exp[(-log[x])%3]; return tuple(mul(inv,y) for y in v)
pts=sorted({norm(v) for v in itertools.product(L,repeat=3) if any(v)})
dot=lambda u,v: add(add(mul(u[0],v[0]),mul(u[1],v[1])),mul(u[2],v[2]))
lines=[[i for i,p in enumerate(pts) if dot(p,l)==0] for l in pts]
q=4
def analyse(S,name):
    S=set(S); s=len(S)
    load=[len(S&set(l)) for l in lines]
    print(name,'s=',s,'loads',sorted(set(load)))
    for C in [4]:
        on=set();off=set()
        for X in range(len(pts)):
            th=[load[j] for j,l in enumerate(lines) if X in l]
            b1=th.count(1); d=2*th.count(2)+th.count(3)
            assert 3*b1==4*q+4-s-d-(q if X in S else 0)
            (on if X in S else off).add((b1,d))
        print(' tangents/delta on S',on,' off S',off)
frob=lambda a: mul(a,a)
U=[i for i,p in enumerate(pts) if add(add(mul(p[0],frob(p[0])),mul(p[1],frob(p[1]))),mul(p[2],frob(p[2])))==0]
B=[i for i,p in enumerate(pts) if all(x in (0,1) for x in p)]
analyse(B,'Baer'); analyse(U,'Unital')
