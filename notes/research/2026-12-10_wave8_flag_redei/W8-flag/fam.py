"""Reduced flag+pair system for the W6 Theorem-B data, q=3r+1, s=2q+3, t3=0 (see header in memo)."""
import sys
from mini import Sys
def build(r, betas=(0,1,2)):
    q=3*r+1; s=2*q+3; N=q*q+q+1; k=(3*r*r-3*r-4)//2
    nA,nB=4*r+1,2*r+4
    Z={2:r+2+k,1:r*(6*r+5),0:k}
    assert sum(Z.values())==N-s
    t4=(q*q+q+1)//3
    S=Sys()
    for c in ('AA','AB','BB'): S.var('w'+c)
    for j in range(5): S.var('F%d'%j)
    lines=['TA','TB','AA','AB','BB']+['F%d'%j for j in range(5)]
    nconst={'TA':(r-2)*nA,'TB':r*nB}
    nvar={'AA':'wAA','AB':'wAB','BB':'wBB'}; nvar.update({'F%d'%j:'F%d'%j for j in range(5)})
    o={'TA':q,'TB':q,'AA':q-1,'AB':q-1,'BB':q-1}; o.update({'F%d'%j:q-3 for j in range(5)})
    sig={'TA':3*r,'TB':3*r+1,'AA':4*r-1,'AB':4*r,'BB':4*r+1}; sig.update({'F%d'%j:3*r-j for j in range(5)})
    Acnt={'TA':1,'TB':0,'AA':2,'AB':1,'BB':0}; Acnt.update({'F%d'%j:j for j in range(5)})
    kind={'TA':1,'TB':1,'AA':2,'AB':2,'BB':2}; kind.update({'F%d'%j:4 for j in range(5)})
    U={(l,b):S.var(('u',l,b)) for l in lines for b in betas if not (kind[l]==2 and b==0)}
    F=lambda j:'F%d'%j
    S.eq({'wAA':2,'wAB':1},4*nA,'A2'); S.eq({'wAB':1,'wBB':2},nB,'B2')
    S.eq({F(j):1 for j in range(5)},t4,'t4')
    S.eq({F(j):j for j in range(5)},2*r*nA,'A4')
    S.eq({F(j):4-j for j in range(5)},(2*r+1)*nB,'B4')
    S.eq({'wAA':2,**{F(j):j*(j-1) for j in range(5)}},nA*(nA-1),'QAA')
    S.eq({'wAB':1,**{F(j):j*(4-j) for j in range(5)}},nA*nB,'QAB')
    S.eq({'wBB':2,**{F(j):(4-j)*(3-j) for j in range(5)}},nB*(nB-1),'QBB')
    for l in lines:
        row={U[l,b]:1 for b in betas if (l,b) in U}; row2={U[l,b]:b for b in betas if (l,b) in U}
        if l in nconst:
            S.eq(row,o[l]*nconst[l],('U1',l)); S.eq(row2,sig[l]*nconst[l],('U2',l))
        else:
            row[nvar[l]]=-o[l]; row2[nvar[l]]=-sig[l]
            S.eq(row,0,('U1',l)); S.eq(row2,0,('U2',l))
    for b in betas:
        for kk,cnt in ((1,2*r+1-2*b),(2,3*b),(4,r+1-b)):
            S.eq({U[l,b]:1 for l in lines if kind[l]==kk and (l,b) in U},cnt*Z[b],('U3',b,kk))
        S.eq({U[l,b]:Acnt[l] for l in lines if (l,b) in U},nA*Z[b],('Q2',b))
    return S
if __name__=='__main__':
    for r in range(int(sys.argv[1]),int(sys.argv[2])):
        S=build(r)
        st,sol=S.solve()
        print(r,st,sol and {k:v for k,v in sol.items() if isinstance(k,str)}, sol and S.check(sol))
