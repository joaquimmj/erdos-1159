import itertools, numpy as np
class GF:
    def __init__(s,p,poly):  # poly: monic coeffs low->high, length k+1
        s.p=p; s.k=len(poly)-1; s.q=p**s.k; s.poly=poly
        s.els=list(range(s.q))
        def vec(a): return [(a//p**i)%p for i in range(s.k)]
        def num(v): return sum(c*p**i for i,c in enumerate(v))
        s.add=np.zeros((s.q,s.q),int); s.mul=np.zeros((s.q,s.q),int)
        for a in range(s.q):
            for b in range(s.q):
                va,vb=vec(a),vec(b)
                s.add[a,b]=num([(x+y)%p for x,y in zip(va,vb)])
                prod=[0]*(2*s.k)
                for i in range(s.k):
                    for j in range(s.k): prod[i+j]+=va[i]*vb[j]
                for d in range(2*s.k-1,s.k-1,-1):
                    c=prod[d]%p
                    if c:
                        for i in range(s.k+1): prod[d-s.k+i]-=c*poly[i]
                s.mul[a,b]=num([x%p for x in prod[:s.k]])
        s.neg=[int(np.where(s.add[a]==0)[0][0]) for a in range(s.q)]
        s.inv=[None]+[int(np.where(s.mul[a]==1)[0][0]) for a in range(1,s.q)]
        # primitive element
        for g in range(2,s.q) if s.q>2 else [1]:
            x=1;o=0
            while True:
                x=s.mul[x,g];o+=1
                if x==1:break
            if o==s.q-1: s.g=g;break
def plane(F):
    q=F.q;pts=[]
    for a in range(q):
        for b in range(q): pts.append((a,b,1))
    for a in range(q): pts.append((a,1,0))
    pts.append((1,0,0))
    idx={P:i for i,P in enumerate(pts)}
    def norm(v):
        for c in (2,1,0):
            if v[c]:
                iv=F.inv[v[c]]; return tuple(int(F.mul[iv,x]) for x in v)
    lines=pts  # dual coords
    inc=np.zeros((len(pts),len(pts)),bool)
    for j,l in enumerate(lines):
        for i,P in enumerate(pts):
            s=0
            for c in range(3): s=F.add[s,F.mul[l[c],P[c]]]
            if s==0: inc[j,i]=True
    return pts,idx,norm,inc
