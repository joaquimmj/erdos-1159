import sys, random, numpy as np
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pgfast import incidence
def coords(p):
    C=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
    return np.array(C,dtype=np.int64)
def cubic_vals(C,coef,p):
    x,y,z=C[:,0],C[:,1],C[:,2]
    M=np.stack([x**3,y**3,z**3,x*x*y,x*x*z,y*y*x,y*y*z,z*z*x,z*z*y,x*y*z],1)%p
    return (M@np.array(coef,dtype=np.int64))%p==0
def test(p,cE,cG,label,sing=None):
    L=incidence(p); C=coords(p)
    onE=cubic_vals(C,cE,p); onG=cubic_vals(C,cG,p)
    if sing is not None: onG[sing]=False
    onG &= ~onE
    e=onE[L].sum(1); g=onG[L].sum(1)
    sel=(g==3)
    h=np.bincount(e[sel],minlength=4)
    print(label,'p',p,'#E',onE.sum(),'#Gns\\E',onG.sum(),'lines g=3:',sel.sum(),'e-dist among them',h, 'fractions', np.round(h/sel.sum(),3))
for p in [31,37,43]:
    # E: y^2 z = x^3 + x z^2 + 3 z^3 ; coef order x3,y3,z3,x2y,x2z,y2x,y2z,z2x,z2y,xyz
    cE=[1,0,3,0,0,0,-1,1,0,0]
    rnd=random.Random(p)
    cG=[rnd.randrange(p) for _ in range(10)]
    test(p,cE,cG,'random smooth G')
    # cuspidal G: y^2 z = (x-1 z)^3 shifted: y^2 z - x^3 with x->x-2z
    # build cuspidal: (x-2z)^3 - y^2 z expanded
    cusp=[1,0,(-8)%p,0,(-6)%p,0,(-1)%p,12%p,0,0]
    C=coords(p); sing=np.where((C[:,0]==2)&(C[:,1]==0)&(C[:,2]==1))[0]
    test(p,cE,cusp,'cuspidal G',sing)
    # nodal: y^2 z = x^2 (x + z) shifted x->x-5z: (x-5z)^2(x-4z) - y^2 z
    # (x^2-10xz+25z^2)(x-4z)= x^3 -14x^2 z +65 x z^2 -100 z^3
    nod=[1,0,(-100)%p,0,(-14)%p,0,(-1)%p,65%p,0,0]
    sing=np.where((C[:,0]==5)&(C[:,1]==0)&(C[:,2]==1))[0]
    test(p,cE,nod,'nodal G',sing)
