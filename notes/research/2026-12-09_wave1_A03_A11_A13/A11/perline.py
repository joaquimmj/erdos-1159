import sys, ast, flint
from theta import theta
from pg import inc
p=int(sys.argv[1])
for line in open(sys.argv[2]):
    S=ast.literal_eval(line)
    ctx,(x,y,z),F,(a,b,c),k,P,Ss=theta(p,S)
    V=(b,c,a)
    Pl,L=inc(p); loads=[len(Ss.intersection(l)) for l in L]
    res=[]
    for qi in S:
        Q=P[qi]
        # basis of Q^perp
        cand=[(1,0,0),(0,1,0),(0,0,1)]
        import itertools
        vecs=[]
        for v in itertools.product(range(p),repeat=3):
            if any(v) and sum(Q[i]*v[i] for i in range(3))%p==0:
                if not vecs: vecs.append(v)
                else:
                    w=vecs[0]; cr=(w[1]*v[2]-w[2]*v[1],w[2]*v[0]-w[0]*v[2],w[0]*v[1]-w[1]*v[0])
                    if any(c%p for c in cr): vecs.append(v); break
        e1,e2=vecs
        n=next(v for v in cand if sum(Q[i]*v[i] for i in range(3))%p)
        R1=flint.nmod_poly([0,1],p)  # t
        # P = t*e1 + e2
        Pt=[flint.nmod_poly([e2[i],e1[i]],p) for i in range(3)]
        def evalpoly(G):
            r=flint.nmod_poly([0],p)
            for e,cf in G.to_dict().items():
                r+= int(cf)*Pt[0]**e[0]*Pt[1]**e[1]*Pt[2]**e[2]
            return r
        Vt=[evalpoly(G) for G in V]
        cr=[Pt[1]*Vt[2]-Pt[2]*Vt[1], Pt[2]*Vt[0]-Pt[0]*Vt[2], Pt[0]*Vt[1]-Pt[1]*Vt[0]]
        phi=cr[0]*n[0]+cr[1]*n[1]+cr[2]*n[2]
        fac=phi.factor()
        nonlin=sorted([f.degree() for f,m in fac[1] if f.degree()>1 for _ in range(m)])
        # tangents through Q
        tau=sum(1 for j in range(len(L)) if loads[j]==1 and qi in L[j])
        res.append((tau,phi.degree(),nonlin))
    print('s',len(S),'k',k,res)
