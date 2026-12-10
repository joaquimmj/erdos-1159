import sys; sys.path.insert(0,'.')
from ell import *
import numpy as np, random, json, glob
ok=0
for p in (11,13,17,19,23):
    P,inc=plane(p)
    for lab,on in all_cubic_classes(p,P):
        N=int(on.sum()); e=inc[:,on].sum(1)
        # flexes: points of E on a line with e==1 that is tangent... compute F via m-counts check instead
        m=[int((e==k).sum()) for k in range(4)]
        F=N-m[2]
        assert 6*m[3]==N*N-3*N+2*F and m[1]==N*(p+1)-N*(N+1)//2+F and 3*m[0]==3*(p*p+p+1-N*(p+1))+N*N-F, (p,lab)
        off=np.nonzero(~on)[0]; R=np.zeros(len(P),bool); R[random.sample(list(off),random.randint(1,len(off)))]=True
        r=inc[:,R].sum(1); rho=int(R.sum()); u=p+1-N
        assert r[e==0].sum()==rho*u+r[e==2].sum()+2*r[e==3].sum()
        ok+=1
print('identities verified on',ok,'(curve,random R) instances')
# C=4 budget identity check on any C=4-feasible? use C=5 witnesses to check general form
for f in sorted(glob.glob('sym*_C5_*.json')):
    d=json.load(open(f)); p=d['p']; P,inc=plane(p); on=embedded_cubic(d['a'],d['b'],p,None,P)
    S=np.zeros(len(P),bool); S[d['S']]=True; R=S&~on; e=inc[:,on].sum(1); r=inc[:,R].sum(1)
    N=int(on.sum()); F=N-int((e==2).sum()); rho=int(R.sum()); u=p+1-N; C=5
    lhs=(r[e==0]-1).sum()+(C-2-r[e==2]).sum()+2*(C-3-r[e==3]).sum()
    rhs=rho*u-(p*p+p+1-N*(p+1)+(N*N-F)//3)+(C-2)*(N-F)+2*(C-3)*(N*N-3*N+2*F)//6
    assert lhs==rhs
print('budget identity verified on witnesses')
