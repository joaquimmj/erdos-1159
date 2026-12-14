from gf import GF
import collections
F=GF(3,3); q=F.q; n=F.n
one=F.exp[0]
X=[(x,F.add(x,one)) for x in range(1,q) if F.add(x,one)!=0]
m1=F.neg(one)
S0=set(X)|{(F.mul(m1,x),y) for x,y in X}
k=len(X); e=13; mu=k/e
L=collections.Counter()
for al in range(1,q):
    for be in range(1,q):
        L[sum(1 for (x,y) in S0 if y==F.add(F.mul(al,x),be))]+=1
def ff(x,j):
    r=1
    for i in range(j): r*=x-i
    return r
for j in (2,3,4):
    Mj=sum(c*ff(l,j) for l,c in L.items())/n**2
    print(j,k,len(S0),round(Mj,4),round(Mj/mu**j,3), 'bound',round(2*ff(k,j)/n**2,4))
print(dict(L))
