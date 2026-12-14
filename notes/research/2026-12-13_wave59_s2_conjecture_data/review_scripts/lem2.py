import sys, itertools
p=int(sys.argv[1]); S=list(map(int,open(sys.argv[2]).read().split())); d=int(sys.argv[3]); r=int(sys.argv[4])
from gf import plane
_,A,Mu,pts,lines=plane(p)
Sset=set(S)
def solve_basis(u):
    # two independent points on line u, one off
    on=[P for P in pts if sum(x*y for x,y in zip(u,P))%p==0]
    e1=on[0]; e2=next(P for P in on[1:] if any((e1[i]*P[j]-e1[j]*P[i])%p for i in range(3) for j in range(3)))
    e3=next(P for P in pts if sum(x*y for x,y in zip(u,P))%p)
    return e1,e2,e3
def coords(e1,e2,e3,x):
    # solve x = a e1 + b e2 + g e3 mod p (brute)
    for a in range(p):
        for b in range(p):
            for g in range(p):
                if all((a*e1[i]+b*e2[i]+g*e3[i]-x[i])%p==0 for i in range(3)): return a,b,g
inv=lambda x:pow(x,p-2,p)
best=None
for j,L in enumerate(lines):
    u=pts[j]; e1,e2,e3=solve_basis(u)
    aff=[];Sinf=[]
    for i in S:
        a,b,g=coords(e1,e2,e3,pts[i])
        if g==0: Sinf.append((a,b))
        else: aff.append((a*inv(g)%p,b*inv(g)%p))
    # directions: m in F_p (e1+m e2) or vertical (e2); m in S_inf?
    def proj(m):
        if m=='v': return [a for a,b in aff]
        return [(b-m*a)%p for a,b in aff]
    def inS(m):
        for (a,b) in Sinf:
            if m=='v' and a==0: return True
            if m!='v' and a!=0 and (b*inv(a))%p==m: return True
        return False
    D=[]
    for m in list(range(p))+['v']:
        if inS(m): continue
        pr=proj(m); k=[pr.count(c) for c in range(p)]
        if all(x%d==r for x in k): D.append(m)
    if best is None or len(D)>len(best[1]): best=(j,D,aff,Sinf)
j,D,aff,Sinf=best
N=len(aff); M=(N-r*p)//d; assert (N-r*p)%d==0
J=min(len(D),p-1)
print("line",j,"D",D,"N",N,"M",M,"J",J)
def es(m):
    if m=='v': pr=[a for a,b in aff]
    else: pr=[(b-m*a)%p for a,b in aff]
    s=[None]+[sum(pow(x,k,p) for x in pr)*inv(d)%p for k in range(1,p-1)]
    e=[1]
    for jj in range(1,p-1):
        e.append(sum((-1)**(i-1)*e[jj-i]*s[i] for i in range(1,jj+1))*inv(jj)%p)
    return e
for jj in range(1,p-1):
    z=[m for m in list(range(p))+['v'] if es(m)[jj]==0]
    print("e_%d zero at %d/%d slopes%s"%(jj,len(z),p+1, " (predicted all)" if M<jj<J else ""))
# Theorem Q check at finite slopes not in S_inf
def polmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for k,y in enumerate(b): c[i+k]=(c[i+k]+x*y)%p
    return c
def deg(a):
    for i in range(len(a)-1,-1,-1):
        if a[i]%p: return i
    return -1
ok=0;tot=0;degs=[]
for m in range(p):
    pr=[(b-m*a)%p for a,b in aff]
    load=[pr.count(c) for c in range(p)]
    inf=any(a!=0 and b*inv(a)%p==m for a,b in Sinf)
    g=[load[c]-r for c in range(p)]  # affine loads
    e=es(m)
    # Psi = T^M - e1 T^{M-1} + e2 ... coefficients low->high
    Psi=[0]*(M+1)
    for jj in range(M+1): Psi[M-jj]=((-1)**jj*e[jj])%p
    dPsi=[(i*Psi[i])%p for i in range(1,M+1)] or [0]
    Apol=[0]
    for c in range(p):
        prod=[1]
        for c2 in range(p):
            if c2!=c: prod=polmul(prod,[(-c2)%p,1])
        Apol=[ (x+y)%p for x,y in itertools.zip_longest(Apol,[g[c]*t for t in prod],fillvalue=0)]
    TpT=[0]*(p+1); TpT[p]=1; TpT[1]=p-1
    Q=[(x-d*y)%p for x,y in itertools.zip_longest(polmul(Apol,Psi),polmul(dPsi,TpT),fillvalue=0)]
    degs.append(deg(Q))
    for c in range(p):
        val=sum(Q[i]*pow(c,i,p) for i in range(len(Q)))%p
        pv=sum(Psi[i]*pow(c,i,p) for i in range(len(Psi)))%p
        tot+=1; ok+= (val==(-g[c]*pv)%p)
print("ThmQ identity",ok,"/",tot,"degs",degs,"bound",p+M-J-1)
