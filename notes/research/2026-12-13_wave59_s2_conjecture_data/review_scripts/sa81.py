import sys; sys.path.insert(0,'.')
from rv import gf
for r in (4,5):
    F,add,mul=gf(3,r); q=3**r
    neg={a:next(b for b in F if add(a,b)==0) for a in F}
    cube=lambda x: mul(x,mul(x,x)); sq={mul(x,x) for x in F if x}; nu=next(a for a in F if a and a not in sq)
    G=[(x,cube(x)) for x in F]+[(x,mul(nu,cube(x))) for x in F if x]  # O shared
    ok=True; cnt=0
    for m in F:
        for b in F:
            ld=sum(1 for (x,y) in G if y==add(mul(m,x),b))
            inD = ld in (2,3); pred = (m==0 and b!=0) or (m!=0 and b==0)
            ok &= (inD==pred) and 1<=ld<=4; cnt+=inD
    print('q',q,'nonvertical lines consistent with Lemma 2a:',ok,'count',cnt,'pred',2*(q-1))
