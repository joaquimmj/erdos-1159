import sys
from gf import plane
q=int(sys.argv[1]); d=int(sys.argv[2])
p,A,M,pts,lines=plane(q)
n=len(pts)
# system: rows lines, unknowns w (n) and lambda: A w - lambda*1 = 0 mod d (d prime)
rows=[[0]*(n+1) for _ in lines]
for j,L in enumerate(lines):
    for i in L: rows[j][i]=1
    rows[j][n]=d-1
r=0;cols=n+1
for c in range(cols):
    piv=next((i for i in range(r,len(rows)) if rows[i][c]%d),None)
    if piv is None: continue
    rows[r],rows[piv]=rows[piv],rows[r]
    iv=pow(rows[r][c],d-2,d); rows[r]=[x*iv%d for x in rows[r]]
    for i in range(len(rows)):
        if i!=r and rows[i][c]%d:
            f=rows[i][c]; rows[i]=[(x-f*y)%d for x,y in zip(rows[i],rows[r])]
    r+=1
print(q,d,"solution dim",cols-r)
