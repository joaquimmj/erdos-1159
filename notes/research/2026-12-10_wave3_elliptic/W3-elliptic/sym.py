import sys,time,json,itertools; sys.path.insert(0,'scratch/atk/W3-elliptic')
from ell import *
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def wpt(Q,p): # Weierstrass point -> plane vector (d=0 embedding)
    return (0,1,0) if Q is None else (Q[0],Q[1],1)

def matrix_from_corr(pairs,p):
    rows=[]
    for v,w in pairs:
        # M v x w = 0 ; unknown M (9 entries)
        # (Mv)_i w_j - (Mv)_j w_i = 0
        for (i,j) in ((0,1),(0,2),(1,2)):
            r=[0]*9
            for k in range(3):
                r[3*i+k]=(r[3*i+k]+v[k]*w[j])%p
                r[3*j+k]=(r[3*j+k]-v[k]*w[i])%p
            rows.append(r)
    ker=kernel_mod(rows,p)
    assert len(ker)==1,len(ker)
    return np.array(ker[0],dtype=np.int64).reshape(3,3)

def auts(a,b,p):
    """automorphisms [eps] of E as functions on affine points"""
    out=[lambda Q:Q, lambda Q:None if Q is None else (Q[0],(-Q[1])%p)]
    if a%p==0 and p%3==1:
        z=next(z for z in range(2,p) if pow(z,3,p)==1)
        for zz in (z,z*z%p):
            for s in (1,-1):
                out.append(lambda Q,zz=zz,s=s: None if Q is None else ((zz*Q[0])%p,(s*Q[1])%p))
    if b%p==0 and p%4==1:
        i=next(i for i in range(2,p) if i*i%p==p-1)
        for s in (1,-1):
            out.append(lambda Q,s=s: None if Q is None else ((-Q[0])%p,(s*i*Q[1])%p))
    return out

def sym_group(a,b,p,use_aut=True,use_trans=True):
    pts=ec_points(a,b,p)
    T3=[T for T in pts if ec_mul(3,T,a,p) is None] if use_trans else [None]
    A=auts(a,b,p) if use_aut else auts(a,b,p)[:1]
    mats=[]
    for e in A:
        for T in T3:
            f=lambda Q: ec_add(e(Q),T,a,p)
            pairs=[(wpt(Q,p),wpt(f(Q),p)) for Q in pts]
            M=matrix_from_corr(pairs,p)
            mats.append(M)
    return mats

def orbits(Pv,mats,p):
    n=len(Pv); lab=-np.ones(n,dtype=np.int64)
    imgs=[]
    for M in mats:
        W=(Pv@M.T)%p
        imgs.append(np.array([idx(w,p) for w in W]))
    orbs=[]
    for i in range(n):
        if lab[i]>=0: continue
        o={i}; st=[i]
        while st:
            x=st.pop()
            for im in imgs:
                y=int(im[x])
                if y not in o: o.add(y); st.append(y)
        for x in o: lab[x]=len(orbs)
        orbs.append(sorted(o))
    return orbs,lab

def solve_sym(p,a,b,C,mats,P,inc,tl=60,minimize=False,on=None):
    if on is None: on=embedded_cubic(a,b,p,None,P)
    orbs,lab=orbits(P,mats,p)
    ec=inc[:,on].sum(1)
    if ec.max()>C: return 'capviol',None,len(orbs)
    offorbs=[k for k,o in enumerate(orbs) if not on[o[0]]]
    col={k:i for i,k in enumerate(offorbs)}
    # line orbits: lines are indexed like points (dual coordinates); use same orbit structure? lines transform by inverse transpose;
    # simpler: use all lines but dedupe identical rows
    A=np.zeros((inc.shape[0],len(offorbs)))
    for k in offorbs:
        A[:,col[k]]=inc[:,orbs[k]].sum(1)
    lo=np.maximum(1-ec,0).astype(float); hi=(C-ec).astype(float)
    M=np.concatenate([A,lo[:,None],hi[:,None]],axis=1)
    _,ui=np.unique(M,axis=0,return_index=True)
    A=A[ui]; lo=lo[ui]; hi=hi[ui]
    c=np.array([len(orbs[k]) for k in offorbs],dtype=float) if minimize else np.zeros(len(offorbs))
    res=milp(c,constraints=[LinearConstraint(A,lo,hi)],integrality=np.ones(len(offorbs)),bounds=Bounds(0,1),options={'time_limit':tl,'disp':False})
    if res.status==2: return 'INFEASIBLE',None,len(offorbs)
    if res.x is None: return 'UNKNOWN(%d)'%res.status,None,len(offorbs)
    R=[x for k in offorbs if res.x[col[k]]>0.5 for x in orbs[k]]
    S=np.nonzero(on)[0].tolist()+R
    ld=inc[:,S].sum(1); assert ld.min()>=1 and ld.max()<=C
    return 'SAT',R,len(offorbs)

if __name__=='__main__':
    p=int(sys.argv[1]); C=int(sys.argv[2]); tl=float(sys.argv[3])
    P,inc=plane(p)
    for a,b in j_classes(p):
        n=len(ec_points(a,b,p))
        mats=sym_group(a,b,p)
        t=time.time()
        st,R,nv=solve_sym(p,a,b,C,mats,P,inc,tl)
        print(p,C,(a,b),'N=',n,'|H|=',len(mats),'vars',nv,st,len(R) if R else '', '%.1fs'%(time.time()-t),flush=True)
        if st=='SAT':
            S=sorted(np.nonzero(embedded_cubic(a,b,p,None,P))[0].tolist()+R)
            json.dump({'p':p,'C':C,'a':a,'b':b,'S':S},open(f'scratch/atk/W3-elliptic/symsol_p{p}_C{C}_{a}_{b}.json','w'))
