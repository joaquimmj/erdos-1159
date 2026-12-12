# PG(2,q) for prime powers q (own code). Points/lines as index lists.
import itertools
IRRED={4:(2,0b111),8:(2,0b1011),9:(3,[2,2,1]),16:(2,0b10011),25:(5,[2,4,1]) }
class GF:
    def __init__(s,q):
        s.q=q
        if q in (4,8,16):
            n=q.bit_length()-1; poly=IRRED[q][1]
            def mul(a,b):
                r=0
                while b:
                    if b&1: r^=a
                    b>>=1; a<<=1
                    if a>>n &1: a^=poly
                return r
            s.add=[[a^b for b in range(q)] for a in range(q)]
            s.mul=[[mul(a,b) for b in range(q)] for a in range(q)]
        elif q in (9,25):
            p,_c=IRRED[q][0],IRRED[q][1]  # x^2 = -(c0 + c1 x) with poly x^2+c1x+c0: [c0,c1,1]
            c0,c1=_c[0],_c[1]
            enc=lambda a,b:a+p*b
            dec=lambda x:(x%p,x//p)
            s.add=[[enc((dec(x)[0]+dec(y)[0])%p,(dec(x)[1]+dec(y)[1])%p) for y in range(q)] for x in range(q)]
            def mul(x,y):
                a,b=dec(x);c,d=dec(y)
                # (a+bX)(c+dX)=ac+(ad+bc)X+bdX^2, X^2=-c0-c1X
                r0=a*c - b*d*c0; r1=a*d+b*c - b*d*c1
                return enc(r0%p,r1%p)
            s.mul=[[mul(x,y) for y in range(q)] for x in range(q)]
        else:
            s.add=[[(a+b)%q for b in range(q)] for a in range(q)]
            s.mul=[[(a*b)%q for b in range(q)] for a in range(q)]
        s.inv=[None]+[next(b for b in range(1,q) if s.mul[a][b]==1) for a in range(1,q)]
        s.neg=[next(b for b in range(q) if s.add[a][b]==0) for a in range(q)]
def pg(q):
    F=GF(q)
    pts=[(x,y,1) for x in range(q) for y in range(q)]+[(x,1,0) for x in range(q)]+[(1,0,0)]
    idx={p:i for i,p in enumerate(pts)}
    def dot(a,b):
        r=0
        for i in range(3): r=F.add[r][F.mul[a[i]][b[i]]]
        return r
    lines=[[i for i,p in enumerate(pts) if dot(p,L)==0] for L in pts]
    return F,pts,lines,idx
def incidence(lines,n):
    pl=[[] for _ in range(n)]
    for j,L in enumerate(lines):
        for i in L: pl[i].append(j)
    return pl
if __name__=='__main__':
    for q in (7,8,9,11,13,16,17):
        F,pts,lines,idx=pg(q); n=len(pts)
        assert all(len(L)==q+1 for L in lines)
        # every two points on unique line
        import random
        pl=incidence(lines,n)
        for _ in range(200):
            a,b=random.sample(range(n),2)
            assert len(set(pl[a])&set(pl[b]))==1
        print(q,'ok',n)
