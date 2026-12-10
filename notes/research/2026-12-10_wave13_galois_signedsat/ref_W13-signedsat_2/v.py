q=5
import itertools
pts=[]
for x in range(q):
  for y in range(q): pts.append((1,x,y))
for y in range(q): pts.append((0,1,y))
pts.append((0,0,1))
def norm(p):
  for c in p:
    if c%q: inv=pow(c,-1,q); return tuple((v*inv)%q for v in p)
lines=pts
T=[(0,1,0),(0,1,4),(1,0,0),(1,0,1),(1,0,2),(1,0,3),(1,0,4),(1,1,0),(1,1,4),(1,2,0),(1,2,2),(1,3,1),(1,3,3),(1,4,3),(1,4,4)]
T=[norm(t) for t in T]; assert len(set(T))==15
m={p:0 for p in pts}
for t in T: m[t]+=1
m[(0,0,1)]-=1
S=[sum(m[p] for p in pts if sum(a*b for a,b in zip(p,l))%q==0) for l in lines]
print(sorted(S), min(S),max(S), m[(0,0,1)])
