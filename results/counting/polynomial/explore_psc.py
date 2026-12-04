"""Exploration on a real set: per line, EX_m per row, subresultants psc_k(G, G_X) (degree, orders at M rows)."""
import sys
from geom import *
from check_real import frame, apply

def psc(f, g, k, p):
    """k-th principal subresultant coefficient of f,g (lists low-first of GF(p)[Y] polys)."""
    m, n = len(f)-1, len(g)-1
    rows=[]
    size_=m+n-2*k
    for i in range(n-k):  # x^{n-k-1-i} f
        sh=n-k-1-i; row=[[] for _ in range(size_)]
        for d,c in enumerate(f):
            col=(m+n-k-1)-(d+sh)
            if 0<=col<size_: row[col]=list(c)
        rows.append(row)
    for i in range(m-k):
        sh=m-k-1-i; row=[[] for _ in range(size_)]
        for d,c in enumerate(g):
            col=(m+n-k-1)-(d+sh)
            if 0<=col<size_: row[col]=list(c)
        rows.append(row)
    return det_poly(rows,p)

if __name__=='__main__':
    p=int(sys.argv[2]); S=load(sys.argv[1],p); s=len(S); pts,size,v=structure(S,p)
    for L in pts:
        w=size[L]; e=s-w-p
        if not (0<=e<=p-2 and s<3*p+3-2*w): continue
        V=next(R for R in S if on(L,R,p)); U=next(R for R in pts if on(L,R,p) and R!=V); O=next(R for R in pts if not on(L,R,p))
        M=frame([U,V,O],p); A=[]; Sm=set()
        for B in S:
            b=apply(M,B,p); Sm.add(b)
            if b[2]: zi=pow(b[2],-1,p); A.append((b[0]*zi%p,b[1]*zi%p))
        R=[[1]]
        for a_,b_ in A:
            lin=trim([(-b_)%p,a_%p]); new=[[] for _ in range(len(R)+1)]
            for i,c in enumerate(R): new[i+1]=padd(new[i+1],c,p); new[i]=padd(new[i],pmul(c,lin,p),p)
            R=new
        G=R[p:p+e+1]; GX=[pmul([i],G[i],p) for i in range(1,e+1)]
        Mdir=[m for m in range(p) if norm((1,m,0),p) not in Sm]
        EX={m:sum(max(sum(1 for a,b in A if (b-m*a)%p==c)-2,0) for c in range(p)) for m in Mdir}
        out=[f'w={w} e={e} EX={sum(EX.values())} rowsEX>0={sum(1 for x in EX.values() if x)}']
        for k in range(0,4):
            P_=psc(G,GX,k,p)
            if not P_: out.append(f'k={k}:ZERO'); continue
            o=sum(ordat(P_,m,p) for m in Mdir)
            out.append(f'k={k}:deg{len(P_)-1}/{(e-k)*(e-k-1)} ordM={o} needLB={sum(max(x-k,0) for x in EX.values())}')
        print(' | '.join(out))
