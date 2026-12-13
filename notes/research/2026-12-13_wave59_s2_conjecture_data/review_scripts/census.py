import sys
from gf import plane
q=int(sys.argv[1]); S=set(map(int,open(sys.argv[2]).read().split()))
p,A,M,pts,lines=plane(q)
N=len(pts); pl=[[] for _ in range(N)]
for j,L in enumerate(lines):
    for i in L: pl[i].append(j)
load=[sum(i in S for i in L) for L in lines]
print("q",q,"|S|",len(S),"loads",sorted(set(load)))
dmax=int(sys.argv[3]) if len(sys.argv)>3 else 5
for d in range(2,dmax+1):
  for r in range(d):
    best=(0,None);bestall=(0,None)
    for j,L in enumerate(lines):
        cnt=0;cntall=0
        for m in L:
            ls=[load[l] for l in pl[m] if l!=j]
            if m in S: ls=[x-1 for x in ls]
            ok=all(x%d==r for x in ls)
            if ok:
                cntall+=1
                if m not in S: cnt+=1
        if cnt>best[0]: best=(cnt,j)
        if cntall>bestall[0]: bestall=(cntall,j)
    if best[0] or bestall[0]: print(f"d={d} r={r} maxD(m notin S)={best} maxD(incl S_inf, affine loads)={bestall}")
# constant load
best=0
for j,L in enumerate(lines):
    c=sum(1 for m in L if m not in S and len(set(load[l] for l in pl[m] if l!=j))==1)
    best=max(best,c)
print("const-load max",best)
