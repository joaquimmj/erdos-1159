#!/usr/bin/env python3
"""CNF generator: (0,1,4)-sets with >=2 blocks in PG(2,p), p prime.
Symmetry breaking (see README in result): a block B of minimal j-invariant class
is the line z=0 with points (1,0,0),(0,1,0),(1,1,0),(1,lam,0); O=(0,0,1) in S;
(1,0,1) in S; no collinear 4-subset with j-class < j(lam) lies in S.
usage: gen014.py p lam out.cnf [v]   (optional v: exact size)
"""
import sys, itertools

def build(p):
    P=[]
    for a in range(p):
        for b in range(p): P.append((a,b,1))
    for a in range(p): P.append((a,1,0))
    P.append((1,0,0))
    idx={pt:i for i,pt in enumerate(P)}
    def norm(v):
        v=[x%p for x in v]
        for k in (2,1,0):
            if v[k]:
                inv=pow(v[k],p-2,p); return tuple((x*inv)%p for x in v)
    Lines=[]; Lc=[]
    for L in P:
        Lines.append([i for i,pt in enumerate(P) if (pt[0]*L[0]+pt[1]*L[1]+pt[2]*L[2])%p==0]); Lc.append(L)
    return P,idx,Lines,Lc,norm

def jinv(l,p):
    # j(l) = (l^2-l+1)^3 / (l^2 (l-1)^2), l != 0,1
    num=pow(l*l-l+1,3,p); den=(l*l*(l-1)*(l-1))%p
    return num*pow(den,p-2,p)%p

def cross(x,y,p):
    return ((x[1]*y[2]-x[2]*y[1])%p,(x[2]*y[0]-x[0]*y[2])%p,(x[0]*y[1]-x[1]*y[0])%p)

def crossratio(a,b,c,d,n,p):
    # [x,y] := (x cross y)_k / n_k  for k with n_k != 0
    k=[i for i in range(3) if n[i]%p][0]
    inv=pow(n[k],p-2,p)
    br=lambda x,y: cross(x,y,p)[k]*inv%p
    num=br(a,c)*br(b,d)%p; den=br(a,d)*br(b,c)%p
    return num*pow(den,p-2,p)%p

def main():
    p=int(sys.argv[1]); lam=int(sys.argv[2])%p; out=sys.argv[3]
    vexact=int(sys.argv[4]) if len(sys.argv)>4 else None
    assert lam not in (0,1)
    P,idx,Lines,Lc,norm=build(p); N=len(P)
    j0=jinv(lam,p)
    cls=[]; nv=N
    def lit(i): return i+1
    # unit clauses
    fixed=[(1,0,0),(0,1,0),(1,1,0),(1,lam,0),(0,0,1),(1,0,1)]
    for f in fixed: cls.append([lit(idx[norm(f)])])
    nexcl=0
    for L,n in zip(Lines,Lc):
        v=[lit(i) for i in L]
        # at most 4: forbid 5-subsets
        for c in itertools.combinations(v,5): cls.append([-x for x in c])
        # two in S -> at least 3; three in S -> at least 4
        for a,b in itertools.combinations(range(len(v)),2):
            cls.append([-v[a],-v[b]]+[v[t] for t in range(len(v)) if t not in (a,b)])
        for a,b,c in itertools.combinations(range(len(v)),3):
            cls.append([-v[a],-v[b],-v[c]]+[v[t] for t in range(len(v)) if t not in (a,b,c)])
        # lex-leader on j-class: forbid blocks with j < j0
        for quad in itertools.combinations(L,4):
            cr=crossratio(*[P[i] for i in quad],n,p)
            if jinv(cr,p)<j0:
                cls.append([-lit(i) for i in quad]); nexcl+=1
    if vexact is not None:
        from pysat.card import CardEnc, EncType
        e=CardEnc.equals([lit(i) for i in range(N)],bound=vexact,top_id=nv,encoding=EncType.totalizer)
        nv=max(nv,e.nv); cls+=e.clauses
        q=p; r=(vexact-1)//3; assert 3*r==vexact-1
        bl=[]
        for L in Lines:
            nv+=1; b=nv; bl.append(b)
            v=[lit(i) for i in L]
            for a_,b_ in itertools.combinations(v,2): cls.append([-a_,-b_,b])
            for i in range(len(v)): cls.append([-b]+[v[t] for t in range(len(v)) if t!=i])
        e=CardEnc.equals(bl,bound=vexact*(vexact-1)//12,top_id=nv,encoding=EncType.totalizer); nv=max(nv,e.nv); cls+=e.clauses
        lo=max(0,-(-(vexact-q-1)//3)); hi=vexact//4
        for P_ in range(N):
            through=[bl[k] for k,L in enumerate(Lines) if P_ in L]
            x=lit(P_)
            e=CardEnc.equals(through,bound=r,top_id=nv,encoding=EncType.totalizer); nv=max(nv,e.nv); cls+=[[-x]+c for c in e.clauses]
            e=CardEnc.atmost(through,bound=hi,top_id=nv,encoding=EncType.totalizer); nv=max(nv,e.nv); cls+=[[x]+c for c in e.clauses]
            if lo>0:
                e=CardEnc.atleast(through,bound=lo,top_id=nv,encoding=EncType.totalizer); nv=max(nv,e.nv); cls+=[[x]+c for c in e.clauses]
    with open(out,'w') as f:
        f.write("p cnf %d %d\n"%(nv,len(cls)))
        for c in cls: f.write(" ".join(map(str,c))+" 0\n")
    print("p=%d lam=%d j0=%d vars=%d clauses=%d excluded_quads=%d"%(p,lam,j0,nv,len(cls),nexcl),file=sys.stderr)

if __name__=="__main__": main()
