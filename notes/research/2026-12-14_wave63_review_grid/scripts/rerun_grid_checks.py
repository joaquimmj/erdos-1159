# Copy of grid_checks.py from the external notes (research/alteration, fc1a5e3); only the repo root path is changed so it reads this repo's W3/W4 data. Not modified otherwise.
"""Finite consistency tests for grid_dispersion.md. No third-party packages."""
import json
from itertools import combinations, permutations, product
from pathlib import Path


def normal(u,p):
    t=next(x for x in u if x%p)
    return tuple(x*pow(t,-1,p)%p for x in u)


def cross(u,v,p):
    return tuple((u[i-2]*v[i-1]-u[i-1]*v[i-2])%p for i in range(3))


def triples(U,p,exact):
    lines={}
    for i,j in combinations(range(len(U)),2):
        lines.setdefault(normal(cross(U[i],U[j],p),p),set()).update((i,j))
    assert max(map(len,lines.values()))<=4
    op=[[set() for _ in U] for _ in U]
    for L in lines.values():
        if exact and len(L)!=3:
            continue
        for i,j,k in permutations(L,3):
            op[i][j].add(k)
    return op


def grids(op):
    # Direct completion of the leading square.
    n=len(op)
    count=0
    for x,y,z,w in permutations(range(n),4):
        for a,b,c,d in product(op[x][y],op[z][w],op[x][z],op[y][w]):
            used={x,y,z,w,a,b,c,d}
            if len(used)==8:
                count+=len((op[a][b]&op[c][d])-used)
    return count


def by_views(op):
    # Independent traversal from the last column and two anchors.
    n=len(op)
    count=0
    for a,b,y,z in permutations(range(n),4):
        for m,x,w in product(op[a][b],op[a][y],op[b][z]):
            for c,d in product(op[x][z],op[y][w]):
                if m in op[c][d] and len({a,b,y,z,m,x,w,c,d})==9:
                    count+=1
    return count


def audit(name,op):
    n=len(op)
    g=grids(op)
    assert g==by_views(op) and g%72==0
    print(name,n,g,"ordered grids",g//72,"up to row/column permutations and transpose")


def algebra(p):
    for a,b,c,f,h,l in product(range(1,p),repeat=6):
        g=b*pow(a,-1,p)*f%p
        k=c*pow(a,-1,p)*h%p
        m=c*pow(b,-1,p)*l%p
        t=h*pow(f,-1,p)%p
        assert (t*g*pow(l,-1,p)-k*pow(m,-1,p))%p==0
        # A basis of the formal coefficient dependence.
        assert (t*g-h*b*pow(a,-1,p))%p==0
        assert (k-h*c*pow(a,-1,p))%p==0


def chart(p):
    # H = alpha*Vi + beta*Vj = gamma*Wi + delta*Wj.
    H=(1,3,2)
    samples=0
    for x,y in product(range(p),repeat=2):
        V=(x,1,1)
        W=(0,y,1)
        alpha=(x+1)%p
        gamma=(y+1)%p
        if not alpha*gamma:
            continue
        Vj=tuple((a-alpha*b)%p for a,b in zip(H,V))
        Wj=tuple((a-gamma*b)%p for a,b in zip(H,W))
        z=cross(cross(V,W,p),cross(Vj,Wj,p),p)
        if any(z):
            assert normal(z,p)==normal(tuple(alpha*a-gamma*b for a,b in zip(V,W)),p)
            samples+=1
    assert samples>0


if __name__=="__main__":
    root=Path("/home/user/erdos-1159")
    for p in (5,7,11):
        algebra(p)
        chart(p)
    research=root/"notes/research"
    path=next(research.glob("*wave4_fp*/W4*/ksttg_p11_19.txt"))
    U=[tuple(map(int,row.split())) for row in path.read_text().splitlines()[1:] if row]
    table=triples(U,11,True)
    assert all(len(table[i][j])==1 for i,j in permutations(range(19),2))
    audit("STS19",table)
    W=json.loads(next(research.glob("*wave3_elliptic/W3*/w_p11_C4_1_0.json")).read_text())
    plane=[(a,b,1) for a,b in product(range(11),repeat=2)]+[(a,1,0) for a in range(11)]+[(1,0,0)]
    S=[plane[i] for i in W["S"]]
    R=[(x,y,z) for x,y,z in S if (y*y*z-x*x*x-x*z*z)%11]
    audit("W3 residual",triples(R,11,True))
    audit("W3 all triples",triples(S,11,False))
    audit("smooth cubic",triples([P for P in S if P not in R],11,True))
    # Additive graph of x^3 over F_27, labelled by F_3^3.
    F=list(product(range(3),repeat=3))
    table=[[{F.index(tuple((-x-y)%3 for x,y in zip(a,b)))} if a!=b else set()
            for b in F] for a in F]
    audit("affine F27 graph",table)
