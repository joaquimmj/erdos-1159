# minimal GF(p^r) via log tables, own code
import itertools
def find_irred(p,r):
    # monic irreducible primitive poly of degree r, coeffs low->high
    for c in itertools.product(range(p),repeat=r):
        poly=list(c)+[1]
        if poly[0]==0: continue
        # test primitivity by generating powers of x
        q=p**r; n=q-1
        cur=[0]*r; cur[0]=1
        seen=set()
        ok=True
        for k in range(1,n+1):
            # multiply cur by x mod poly
            top=cur[-1]; cur=[0]+cur[:-1]
            cur=[(cur[i]-top*poly[i])%p for i in range(r)]
            key=tuple(cur)
            if key==tuple([1]+[0]*(r-1)):
                if k==n: return poly
                ok=False;break
        if r==1:
            pass
    return None
class GF:
    def __init__(s,p,r):
        s.p,s.r,s.q=p,r,p**r; s.n=s.q-1
        if r==1:
            # find primitive root
            for g in range(2,p):
                if len({pow(g,k,p) for k in range(p-1)})==p-1: break
            s.exp=[pow(g,k,p) for k in range(s.n)]
            s.addt=None
        else:
            poly=find_irred(p,r)
            cur=[1]+[0]*(r-1); s.exp=[]
            for k in range(s.n):
                s.exp.append(sum(cur[i]*p**i for i in range(r)))
                top=cur[-1]; cur=[0]+cur[:-1]; cur=[(cur[i]-top*poly[i])%p for i in range(r)]
        s.log={v:k for k,v in enumerate(s.exp)}
        assert len(s.log)==s.n
    def add(s,a,b):
        if s.r==1: return (a+b)%s.p
        res=0;m=1
        for i in range(s.r):
            res+=((a%s.p+b%s.p)%s.p)*m; a//=s.p;b//=s.p;m*=s.p
        return res
    def neg(s,a):
        if s.r==1: return (-a)%s.p
        res=0;m=1
        for i in range(s.r):
            res+=((-(a%s.p))%s.p)*m; a//=s.p; m*=s.p
        return res
    def mul(s,a,b):
        if a==0 or b==0: return 0
        return s.exp[(s.log[a]+s.log[b])%s.n]
