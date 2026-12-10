import sys, numpy as np, collections
def inc(p):
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    A=np.array(pts); M=((A@A.T)%p==0).astype(np.int32)  # M[l,P]
    return M
p=int(sys.argv[1]); C=int(sys.argv[2]); M=inc(p); N=len(M)
stats=collections.Counter(); rows=[]
for line in open(sys.argv[3]):
    v=list(map(int,line.split())); s=v[0]; S=np.zeros(N,int); S[v[1:]]=1
    load=M@S; assert load.min()>=1 and load.max()<=C
    tang=(load==1).astype(int)
    a1=M.T@tang  # number of tangents through each point
    spec=tuple(int((load==i).sum()) for i in range(1,C+1))
    aS=a1[S==1]; aO=a1[S==0]
    rows.append((s,spec,aS.min(),aS.max(),aO.min(),aO.max(),int((aO==0).sum()), int((aS==1).sum())))
for r in sorted(set(rows))[:60]: print(r, rows.count(r))
