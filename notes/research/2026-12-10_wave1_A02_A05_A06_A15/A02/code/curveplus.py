# Search: S = X(F_p) ∪ E, X a plane cubic (Weierstrass y^2 z = x^3 + a x z^2 + b z^3), E off-curve, cap <= C, blocking.
import sys, time, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pg import build

def setup(p):
    N,Cc=build(p)
    inc=((Cc@Cc.T)%p==0)   # inc[l,P] (lines use same coords)
    return N,Cc,inc

def curve_points(Cc,p,a,b):
    x,y,z=Cc[:,0],Cc[:,1],Cc[:,2]
    v=(y*y%p*z - (x**3 + a*x*z*z + b*z**3))%p
    return v==0

def solve(p,C,a,b,N,Cc,inc,timelimit=120,minimize=True):
    on=curve_points(Cc,p,a,b)
    curvecnt=inc[:,on].sum(axis=1)       # per line
    if curvecnt.max()>C: return None
    off=np.nonzero(~on)[0]
    A=inc[:,off].astype(float)
    lo=np.maximum(1-curvecnt,0); hi=C-curvecnt
    cons=LinearConstraint(A,lo,hi)
    c=np.ones(len(off)) if minimize else np.zeros(len(off))
    res=milp(c,constraints=[cons],integrality=np.ones(len(off)),bounds=Bounds(0,1),options={'time_limit':timelimit,'disp':False})
    if res.x is None: return ('fail',res.status,res.message)
    E=off[np.round(res.x)>0.5]
    S=np.concatenate([np.nonzero(on)[0],E])
    loads=inc[:,S].sum(axis=1)
    assert loads.min()>=1 and loads.max()<=C
    return ('ok',int(on.sum()),len(E),len(S),sorted(S.tolist()))

if __name__=='__main__':
    p=int(sys.argv[1]); C=int(sys.argv[2]); tl=float(sys.argv[3]) if len(sys.argv)>3 else 60
    N,Cc,inc=setup(p)
    curves={}
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b)%p==0: continue
            n=int(curve_points(Cc,p,a,b).sum())
            curves.setdefault(n,[]).append((a,b))
    print('point counts',{k:len(v) for k,v in sorted(curves.items())},flush=True)
    for n in sorted(curves,reverse=True)[:4]:
        a,b=curves[n][0]
        t=time.time(); r=solve(p,C,a,b,N,Cc,inc,tl)
        print(p,C,'curve',(a,b),'#E',n,'->',r if r is None or r[0]!='ok' else r[:4],'%.1fs'%(time.time()-t),flush=True)
        if r and r[0]=='ok':
            print('SET',r[4],flush=True)
