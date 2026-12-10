# independent check (own code, Fractions-free integers) of a saved flag-layer witness:
# point-profile identities (E0,E1,E2), line-composition consistency, per-line identity realizability (own DP)
import json,sys,ast,itertools
from collections import defaultdict
d=json.load(open(sys.argv[1])); q,s=d['q'],d['s']; t={int(k):v for k,v in d['t'].items()}; N=q*q+q+1
sol={ast.literal_eval(k[0]):v for k,v in d['sol']}
x={k[1]:v for k,v in sol.items() if k[0]=='x'}; z={k[1]:v for k,v in sol.items() if k[0]=='z'}
w={(k[1],k[2]):v for k,v in sol.items() if k[0]=='w'}
assert all(v>0 and isinstance(v,int) for v in sol.values())
assert sum(t.values())==N and sum(i*t[i] for i in t)==(q+1)*s and sum(i*(i-1)*t[i] for i in t)==s*(s-1)
assert sum(x.values())==s and sum(z.values())==N-s
for a in x: assert sum(a)==q+1 and sum((i-1)*a[i-1] for i in (1,2,3,4))==s-1 and a[0]>=1
for b in z: assert sum(b)==q+1 and sum(i*b[i-1] for i in (1,2,3,4))==s
for i in (1,2,3,4):
    assert sum(v*a[i-1] for a,v in x.items())==i*t[i]
    assert sum(v*a[i-1] for a,v in x.items())+sum(v*b[i-1] for b,v in z.items())==(q+1)*t[i]
    for j in (1,2,3,4):
        lhs=sum(v*a[i-1]*a[j-1] for a,v in x.items())+sum(v*b[i-1]*b[j-1] for b,v in z.items())
        assert lhs==t[i]*t[j]+(q*t[i] if i==j else 0),(i,j)
# lines
for i in (1,2,3,4):
    assert sum(v for (ii,M),v in w.items() if ii==i)==t[i]
    for a in x:
        assert sum(v*M.count(a) for (ii,M),v in w.items() if ii==i)==x[a]*a[i-1]
# per-line identity: off part of each used composition must be realizable by q+1-i off profiles (any profile with b_i>=1
# that occurs in z)
def realizable(i,c):
    E=[tuple(b[j]-(1 if j==i-1 else 0) for j in range(4)) for b in z if b[i-1]>=1]
    R={(0,0,0,0)}
    for _ in range(q+1-i):
        R={tuple(r[j]+e[j] for j in range(4)) for r in R for e in E if all(r[j]+e[j]<=c[j] for j in range(4))}
    return tuple(c) in R
bad=0
for (i,M),v in w.items():
    c=[t[j]-(1 if j==i else 0)-sum(a[j-1]-(1 if j==i else 0) for a in M) for j in (1,2,3,4)]
    if min(c)<0 or not realizable(i,c): bad+=1
print(sys.argv[1],'q',q,'s',s,'t',t,'x types',len(x),'z types',len(z),'line classes',len(w),'unrealizable',bad,'OK' if bad==0 else 'FAIL')
