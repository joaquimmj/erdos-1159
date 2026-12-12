import sys,numpy as np,glob,re
for fn in sorted(glob.glob('scratch/atk/W12-kahn/sol_p*_r1.00.txt')):
    p,C=map(int,re.findall(r'p(\d+)_C(\d+)',fn)[0])
    # all normalized points: first nonzero coordinate =1
    pts=[]
    for a in range(p):
        for b in range(p): pts.append((1,a,b))
    for b in range(p): pts.append((0,1,b))
    pts.append((0,0,1))
    P=np.array(pts,dtype=np.int64)
    def norm(v):
        v=[x%p for x in v]
        for i in range(3):
            if v[i]: inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
    # map ls2 indices to normalized
    def co(i):
        if i<p*p: return (i//p,i%p,1)
        if i<p*p+p: return (i-p*p,1,0)
        return (1,0,0)
    S=[int(x) for x in open(fn)]
    Sv=np.array([norm(co(i)) for i in S]); assert len(set(map(tuple,Sv)))==len(S)
    cnt=((P@Sv.T)%p==0).sum(1)
    print(p,C,len(S),cnt.min(),cnt.max(),'OK' if cnt.min()>=1 and cnt.max()<=C else 'FAIL')
