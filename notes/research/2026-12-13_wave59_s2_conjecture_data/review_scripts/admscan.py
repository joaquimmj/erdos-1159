# fast admissibility scan for prime p: for each line l and V in S∩l, directions m (R_m not in S):
# v_C(m), d_m = e - k v_C, admissible iff d<p and h<=p-2. Report count of admissible dirs and best class.
import sys, os, re, numpy as np
sys.path.insert(0,'.')
from indep import readset, F
def scan(path,p):
    Fd=F(p); S=np.array(readset(path,Fd)); n=len(S)
    # all lines
    L=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    L=np.array(L)
    inc=((L@S.T)%p==0)
    ld=inc.sum(1); C=ld.max(); k=C-1
    assert ld.min()>=1
    tot_adm=0; best=0; bestcls=0
    for li in range(len(L)):
        on=np.nonzero(inc[li])[0]; off=np.nonzero(~inc[li])[0]
        # lines through each point of l other than... : pencil at point R on l: lines through R except l
        # points of l:
        l=L[li]
        pts=[pt for pt in [np.array(v) for v in ([(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)])] if (l@pt)%p==0] if False else None
        # lines meeting l: each other line meets l in a point; group lines by intersection point
        others=np.array([j for j in range(len(L)) if j!=li])
        X=np.cross(np.repeat(l[None,:],len(others),0),L[others])%p
        # normalise
        keys=[]
        for v in X:
            v=[int(t) for t in v]
            for i in (2,1,0):
                if v[i]: iv=pow(v[i],p-2,p); v=tuple(t*iv%p for t in v); break
            keys.append(v)
        Sset=set()
        for s in S:
            v=[int(t) for t in s]
            for i in (2,1,0):
                if v[i]: iv=pow(v[i],p-2,p); v=tuple(t*iv%p for t in v); break
            Sset.add(v)
        e=n-len(on)-p
        groups={}
        for j,kk in zip(others,keys): groups.setdefault(kk,[]).append(j)
        cls={}
        for R,js in groups.items():
            if R in Sset: continue
            loadsA=ld[js]  # R not in S, l∩line = R, so load = |A∩line|
            vC=int((loadsA==C).sum()); d=e-k*vC
            h=(e+(k-1)*d)/k
            if d<p and h<=p-2:
                tot_adm+=1; cls[d]=cls.get(d,0)+1
        if cls: bestcls=max(bestcls,max(cls.values()))
    return C,n,tot_adm,bestcls
W3='../../../../notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/'
for f in sys.argv[1:]:
    p=int(re.search(r'p(\d+)',f).group(1))
    print(f,p,scan(W3+f,p),flush=True)
