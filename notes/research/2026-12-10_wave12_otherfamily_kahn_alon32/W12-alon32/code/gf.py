# small finite fields GF(p^h) and PG(2,q) incidence
import itertools
IRR={4:(2,[1,1,1]),8:(2,[1,1,0,1]),9:(3,[1,0,1]),16:(2,[1,1,0,0,1]),25:(5,[2,0,1]),27:(3,[1,2,0,1]),49:(7,[3,0,1])}
# poly coeffs low->high, monic; x^2+x+1, x^3+x+1, x^2+1 (irr mod 3), x^4+x+1, x^2+2 mod5 (2 nonres), x^3+2x+1 mod 3, x^2+3 mod 7
def field(q):
    for p in range(2,q+1):
        if q%p==0: break
    h=0;t=q
    while t>1: t//=p;h+=1
    if h==1:
        add=[[(a+b)%q for b in range(q)] for a in range(q)]
        mul=[[(a*b)%q for b in range(q)] for a in range(q)]
        return add,mul
    p_,poly=IRR[q]; assert p_==p
    els=list(itertools.product(range(p),repeat=h))
    idx={e:i for i,e in enumerate(els)}
    def pm(a,b):
        r=[0]*(2*h-1)
        for i in range(h):
            for j in range(h): r[i+j]=(r[i+j]+a[i]*b[j])%p
        for d in range(2*h-2,h-1,-1):
            c=r[d]
            if c:
                for k in range(h+1): r[d-h+k]=(r[d-h+k]-c*poly[k])%p
        return tuple(r[:h])
    add=[[idx[tuple((x+y)%p for x,y in zip(a,b))] for b in els] for a in els]
    mul=[[idx[pm(a,b)] for b in els] for a in els]
    # check field
    for a in range(1,q): assert any(mul[a][b]==1 for b in range(q)),q
    return add,mul
def pg(q):
    add,mul=field(q)
    pts=[]
    for x in range(q):
        for y in range(q): pts.append((x,y,1))
    for x in range(q): pts.append((x,1,0))
    pts.append((1,0,0))
    lines=[]
    for l in pts:
        on=[]
        for i,P in enumerate(pts):
            s=0
            for a,b in zip(P,l): s=add[s][mul[a][b]]
            if s==0: on.append(i)
        assert len(on)==q+1
        lines.append(on)
    return pts,lines
if __name__=="__main__":
    for q in [2,3,4,5,7,8,9]:
        pts,L=pg(q)
        # check any two lines meet once
        S=[set(l) for l in L]
        assert all(len(S[i]&S[j])==1 for i in range(len(S)) for j in range(i+1,len(S)))
        print(q,len(pts),"ok")
