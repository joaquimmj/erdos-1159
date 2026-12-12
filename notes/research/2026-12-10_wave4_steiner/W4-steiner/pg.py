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
    Lines=[]
    for L in P:  # dual coords
        Lines.append([i for i,pt in enumerate(P) if (pt[0]*L[0]+pt[1]*L[1]+pt[2]*L[2])%p==0])
    return P,idx,Lines,norm
