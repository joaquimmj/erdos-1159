import sys
from collections import Counter, defaultdict
from plane import pg, read_set
from flag import Flag, tvec, TYPES, d
p=int(sys.argv[1]); path=sys.argv[2]
P=pg(p); pts,idx,lines,on=P
S=read_set(path,idx,p); Ss=set(S); N=len(pts)
ty=[len(L&Ss) for L in lines]
assert 1<=min(ty) and max(ty)<=4
t=Counter(ty); t={i:t[i] for i in TYPES}
s=len(S)
assert tvec(p,s,t[3])==t
prof=[]
for x in range(N):
    a=[0]*5
    for li in on[x]: a[ty[li]]+=1
    prof.append(tuple(a[1:]))
F=Flag(p,s,t,minimal=False,poly=True)
sol=defaultdict(int)
for x in range(N):
    sol[('x' if x in Ss else 'z',prof[x])]+=1
for li,L in enumerate(lines):
    i=ty[li]; M=tuple(sorted((prof[y] for y in L if y in Ss), key=lambda a:F.Pin.index(a)))
    sol[('w',i,M)]+=1
    for X in L:
        if X not in Ss: sol[('u',i,M,prof[X])]+=1
missing=[k for k in sol if k not in F.vidx]
print('s',s,'t',t,'size',F.size(),'missing vars',missing[:3])
print('violations',F.check(sol)[:10])
