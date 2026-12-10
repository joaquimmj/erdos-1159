import itertools
# GF(4): elements 0,1,2(=w),3(=w^2)
add=lambda a,b:a^b
mt=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
pts=[]
for x in range(4):
  for y in range(4): pts.append((x,y,1))
for x in range(4): pts.append((x,1,0))
pts.append((1,0,0))
lines=[]
for L in pts:
  lines.append(frozenset(i for i,P in enumerate(pts) if (mt[L[0]][P[0]]^mt[L[1]][P[1]]^mt[L[2]][P[2]])==0))
assert all(len(l)==5 for l in lines)
cnt=0
for S in itertools.combinations(range(21),11):
  s=set(S)
  if all(len(l&s) in (1,2,4) for l in lines): cnt+=1
print("type124 size11 in PG(2,4):",cnt)
