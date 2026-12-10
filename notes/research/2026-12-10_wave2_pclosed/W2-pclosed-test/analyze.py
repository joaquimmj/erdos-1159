import numpy as np, json, sys
from fol import *
from collections import Counter

def cofactors(F,aff,vT,vm,d):
    D=d+2
    cofs=[]
    for (a,b) in aff:
        P=F.add(pad(vT,D),F.mul(a,pad(vm,D)))
        Qp,rem=div_line(F,P,a,b)
        assert not np.any(rem), "line not invariant!"
        cofs.append(Qp)
    return cofs

def fp_null_dim(F,basis):
    # dimension over F_p of {lambda in F_p^n} in F_q-span(basis): solve via expanding
    if F.h==1: return len(basis)
    # vectors lambda in F_q-nullspace with all coords in F_p. Equivalent: lambda in nullspace of M over F_q and lambda^p=lambda.
    # brute: nullspace N (k-dim over F_q). Write lambda = sum c_j b_j. Condition frob(lambda)=lambda is F_p-linear in c.
    # Do F_p-linear algebra: represent F_q as F_p^h.
    p,h,q=F.p,F.h,F.q
    k=len(basis); n=len(basis[0]) if k else 0
    if k==0: return 0
    def vec(x): return [(x//p**i)%p for i in range(h)]
    # unknowns: c_j in F_q -> h*k F_p unknowns; map to lambda - frob(lambda) in F_q^n -> F_p^{hn}
    cols=[]
    for j in range(k):
        for t in range(h):
            c=p**t  # basis element alpha^t encoded as p**t
            lam=[int(F.MUL[c,x]) for x in basis[j]]
            diff=[int(F.ADD[F.frob(x),F.NEG[x]]) for x in lam]
            col=[]
            for x in diff: col+=vec(x)
            cols.append(col)
    M=[[cols[c][r] for c in range(len(cols))] for r in range(len(cols[0]))]
    Fp=Field(p)
    r,_=rank_nullspace(Fp,M)
    return h*k-r  # F_p-dim of solutions c; these give F_p-dim of F_p-rational lambdas

def analyze(F,S,pts,lines,want_cof=True):
    ld=loads(S,lines); s=len(S)
    spec=Counter(ld)
    if affine_redei(F,S,pts,lines,ld) is None: return dict(s=s,d=-1,maxload=max(ld),spec=dict(sorted(spec.items())),pclosed=None,nontangent=True)
    aff,vT,vm,d=setup(F,S,pts,lines,ld)
    a,b,w=pcurv(F,vT,vm,d)
    pc=not w.any()
    res=dict(s=s,d=d,maxload=max(ld),spec=dict(sorted(spec.items())),pclosed=pc)
    if pc:
        # v^p = f v ; degree of f
        if vT.any():
            res['vp_zero']=not (a.any() or b.any())
            res['fdeg']=(degree(a)-degree(vT)) if vT.any() else (degree(b)-degree(vm))
    if want_cof and d>=1:
        cofs=cofactors(F,aff,vT,vm,d)
        # coefficient vectors of degree<=d-1 polys
        mons=[(i,j) for i in range(d) for j in range(d-i)]
        M=[[int(c[i,j]) for c in cofs] for (i,j) in mons]
        r,basis=rank_nullspace(F,M)
        res['cof_rank']=r; res['log_null']=len(basis); res['log_null_Fp']=fp_null_dim(F,basis)
    return res

if __name__=="__main__":
    q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F)
    for fn in sys.argv[2:]:
        if fn.endswith('.json'):
            sets=json.load(open(fn))
        else:
            sets=[read_set(fn,F,idx)]
        for S in sets:
            print(fn, analyze(F,S,pts,lines),flush=True)
