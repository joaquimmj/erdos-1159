import sys
from core import *
def load(fn):
    S=[]
    for line in open(fn):
        line=line.strip()
        if not line or line[0]=='#': continue
        S.append(tuple(int(t) for t in line.split()[:3]))
    return S
def det3(A,p):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))%p
def standardize(Wt,p,Linf,P0):
    """Wt: dict point->weight (homog normalized). Linf: line vector with sum..., P0 on it.
    returns affine weight dict (a,b)->w, plus weights on ideal points, in coords where Linf: z=0, P0=(0:1:0)."""
    pts=pg_points(p)
    for X in pts:
        if sum(X[i]*P0[i] for i in range(3))%p==0 and norm(X,p)!=norm(Linf,p):
            for Y in pts:
                A=[list(X),list(Y),list(Linf)]
                if det3(A,p) and sum(Y[i]*P0[i] for i in range(3))%p: break
            else: continue
            break
    def tr(P): return norm([sum(A[r][i]*P[i] for i in range(3)) for r in range(3)],p)
    out={}
    for P,w in Wt.items():
        out[tr(P)]=out.get(tr(P),0)+w
    assert tr(P0)==(0,1,0)
    return out
def E_y_from_weights(Wa,p):
    """Wa: dict normalized point -> integer weight, with z=0 line having weight only at (0,1,0) (=1).
    E[m][c] = (sum of w on y=mx+c) - 1 ; y_a = sum of w on affine part of x=a."""
    E=[]
    for m in range(p):
        Em={}
        for c in range(p):
            L=sum(Wa.get((x,(m*x+c)%p,1),0) for x in range(p))
            # ideal point (1:m:0)
            L+=Wa.get((1,m,0),0)
            e=L-1
            assert e>=0, ("negative mult",m,c,L)
            if e: Em[c]=e
        E.append(Em)
    y=[sum(Wa.get((a,b,1),0) for b in range(p)) for a in range(p)]
    return E,y
def full_check(E,p,label,cap=3,truth=None):
    d,r=G_from_E(E,p)
    R_ok=check_R(r,p)
    maxmult=max([max(Em.values()) if Em else 0 for Em in E])
    V_ok,yy,W=check_V(r,d,p,cap)
    res={'label':label,'p':p,'d':d,'s':p+d+1,'maxmult':maxmult,'R':R_ok,'W':W,'V':V_ok}
    if yy is not None:
        lhs,rhs=second_moment(E,yy,p); res['ii']=(lhs==rhs); res['ii_lhs_minus_rhs']=lhs-rhs
        w,s=reconstruct(E,yy,p)
        vals=[v for k,v in w.items() if k!='P0']
        res['w_values']=sorted(set(map(str,vals)))
        res['E_excess']=sum(v*(v-1) for v in vals if isinstance(v,int))
        if truth is not None:
            res['recon_matches_truth']=all(w[(a,b)]==truth.get((a,b,1),0) for a in range(p) for b in range(p))
    return res
if __name__=='__main__':
    fn=sys.argv[1]; p=int(sys.argv[2])
    S=[norm(P,p) for P in load(fn)]
    Wt={P:1 for P in S}
    lines=pg_lines(p)
    cnt=0; bad=0
    for L in lines:
        on_=[P for P in S if on(P,L,p)]
        if len(on_)!=1: continue
        Wa=standardize(Wt,p,L,on_[0])
        E,y=E_y_from_weights(Wa,p)
        res=full_check(E,p,fn,truth=Wa)
        cnt+=1
        ok = res['R'] and res['V'] and res['ii'] and res['recon_matches_truth'] and res['maxmult']<=3
        if not ok: bad+=1; print(res)
    print(fn,'tangent choices tested',cnt,'failures',bad, 'last:',{k:res[k] for k in ('d','s','maxmult','R','V','ii','w_values')})
