# Check: F = l1*f1 + l2*f2 + l3*f3, f1=x^p y - x y^p, f2 = y^p z - y z^p, f3 = z^p x - z x^p
# with (l2,l3,l1)(P) = M P, M companion of irreducible cubic. Verify F vanishes at all rational points
# with multiplicity exactly 1 (gradient nonzero), by direct polynomial differentiation.
import sys, itertools
from pg import points
def polymul(a,b,p):
    r={}
    for ea,ca in a.items():
        for eb,cb in b.items():
            e=tuple(i+j for i,j in zip(ea,eb)); r[e]=(r.get(e,0)+ca*cb)%p
    return {e:c for e,c in r.items() if c}
def polyadd(a,b,p):
    r=dict(a)
    for e,c in b.items(): r[e]=(r.get(e,0)+c)%p
    return {e:c for e,c in r.items() if c}
def deriv(a,i,p):
    r={}
    for e,c in a.items():
        if e[i]:
            e2=list(e); e2[i]-=1; cc=(c*e[i])%p
            if cc: r[tuple(e2)]=(r.get(tuple(e2),0)+cc)%p
    return r
def ev(a,v,p):
    return sum(c*pow(v[0],e[0],p)*pow(v[1],e[1],p)*pow(v[2],e[2],p) for e,c in a.items())%p
def irr_cubic(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if all((t**3+a*t*t+b*t+c)%p for t in range(p)): return (a,b,c)
p=int(sys.argv[1])
a,b,c=irr_cubic(p)
M=[[0,0,-c%p],[1,0,-b%p],[0,1,-a%p]]  # companion
lin=lambda row:{(1,0,0):row[0]%p,(0,1,0):row[1]%p,(0,0,1):row[2]%p}
l2,l3,l1=[{e:cc for e,cc in lin(r).items() if cc} for r in M]
f1={(p,1,0):1,(1,p,0):p-1}; f2={(0,p,1):1,(0,1,p):p-1}; f3={(1,0,p):1,(p,0,1):p-1}
F=polyadd(polyadd(polymul(l1,f1,p),polymul(l2,f2,p),p),polymul(l3,f3,p),p)
G=[deriv(F,i,p) for i in range(3)]
pts=points(p)
bad=[v for v in pts if ev(F,v,p)!=0 or all(ev(g,v,p)==0 for g in G)]
print(p,'deg',max(sum(e) for e in F),'points',len(pts),'violations',len(bad))
