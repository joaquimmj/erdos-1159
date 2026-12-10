import sys; sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane
p=5; pts,idx,lines=plane(p)
T=[(0,1,0),(0,1,4),(1,0,0),(1,0,1),(1,0,2),(1,0,3),(1,0,4),(1,1,0),(1,1,4),(1,2,0),(1,2,2),(1,3,1),(1,3,3),(1,4,3),(1,4,4)]
m={idx[P]:1 for P in T}; m[idx[(0,0,1)]]=-1
assert len(set(T))==15
L=[sum(m.get(i,0) for i in l) for l in lines]
from collections import Counter
print(Counter(L))
M=sum(m.values()); E=sum(v*(v-1) for v in m.values()); q=p; a=M-2*q
print('M',M,'E',E,'a',a,'N23',sum(1 for x in L if x in(2,3)),'formula',(q*(6-E)+(a-1)*(4-a))/2)
onL=[[j for j,l in enumerate(lines) if i in l] for i in range(len(pts))]
print('terminal 1pts', all(any(L[j]==1 for j in onL[i]) for i in m if m[i]==1))
print('hole on 4-line', any(L[j]==4 for j in onL[idx[(0,0,1)]]))
# can it reduce?
print('removable 1pts',[pts[i] for i in m if m[i]==1 and all(L[j]>=2 for j in onL[i])])
