import sys; sys.path.insert(0,'.')
from rv import *
q,F,add,mul,inv,pts,idx,inc=plane(7,1); N=len(pts); I=inc.astype(np.int64)
res={}
for line in open('../../../../notes/research/2026-12-13_wave55_d3_lemma/out/sets_q7.txt'):
    h,s=line.split(':'); qq,sz,seed=map(int,h.split()); S=list(map(int,s.split()))
    x=np.zeros(N,dtype=np.int64); x[S]=1; ld=I@x; assert ld.min()>=1 and ld.max()<=4
    D=np.where((ld==2)|(ld==3))[0]; f=len(D); a=sz-2*q
    assert f==3*q-(a-1)*(a-4)//2
    d=I[D].sum(0); assert d.sum()==f*(q+1) and (d*(d-1)).sum()==f*(f-1)
    # Lemma N
    for P in range(N):
        g=np.bincount(ld[I[:,P]==1],minlength=5)
        tot=g[2]+2*g[3]+3*g[4]
        assert tot==(2*q+a-1 if x[P] else q+a-1)
        if d[P]<=2:
            assert 3*g[4]>= (2*q+a-5 if x[P] else q+a-5)
    t=tau(inc,list(D),3,120); sig=f+t[0]-3.5*(q+1)
    res.setdefault(sz,[]).append(sig)
print({k:v for k,v in sorted(res.items())})
