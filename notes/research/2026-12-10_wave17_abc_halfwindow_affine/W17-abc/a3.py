# Generic: from a point set S (indices into core.points(p)), tangent line at P0 as l_inf,
# G_m(T)=prod_c (T-c)^{x_{m,c}-1}. Tests: rank of {G_m}, dependent triples, Davenport/Mason lemma D_k.
import sys, glob, itertools, random
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from core import *
from collections import Counter
import flint
def raddeg(f):
    if f.degree()<=0: return 0
    c,fac=f.factor(); return sum(g.degree() for g,e in fac)
def Gm_list(p,S,li,P,L,Ss):
    u=P[li]; Q=P[[j for j in L[li] if j in Ss][0]]
    aff,inf=affine_coords(p,S,u,Q)
    d=len(aff)-p; out=[]
    for m in range(p):
        cnt=Counter((b-m*a)%p for (a,b) in aff)
        g=flint.nmod_poly([1],p); T=flint.nmod_poly([0,1],p)
        for c,x in cnt.items(): g*= (T-c)**(x-1)
        out.append((g,Counter(cnt.values())))
    return d,out
def kroot_poly(G,k,p):
    # polynomial part of G^{1/k}, G monic deg d=k n
    d=G.degree(); n=d//k
    # work with reversed: G(T)=T^d g(1/T), g(0)=1; compute g^{1/k} mod z^{n+1}
    c=[int(x) for x in G.coeffs()][::-1]  # c[0]=1 leading
    h=[1]+[0]*n; invk=pow(k,p-2,p)
    # h^k = c mod z^{n+1}, solve iteratively
    for j in range(1,n+1):
        # coefficient of z^j in h^k with h_j=0
        hp=flint.nmod_poly(h[:j],p)
        cur=int((hp**k).coeffs()[j]) if (hp**k).degree()>=j else 0
        h[j]=(c[j]-cur)*invk%p
    return flint.nmod_poly(h[::-1],p)
def lemmaD(G,k,p):
    d=G.degree(); n=d//k
    Pp=kroot_poly(G,k,p); r=G-Pp**k
    if r==0: return None
    g=(Pp**k).gcd(G)
    rho=raddeg(G)
    lb=(k-1)*n+1-rho-g.degree()
    return r.degree(), lb, (k-1)*n-1
def analyse(p,S,k,ntang=2,triples=True):
    P,L=inc(p); Ss=set(S); ld=[len(Ss.intersection(l)) for l in L]
    res=[]
    for li in [i for i in range(len(L)) if ld[i]==1][:ntang]:
        d,out=Gm_list(p,S,li,P,L,Ss)
        vecs=[]
        for g,_ in out:
            c=[int(x) for x in g.coeffs()]; vecs.append(c+[0]*(d+1-len(c)))
        rk=flint.nmod_mat(vecs,p).rank()
        nd=0
        if triples:
            for a,b,c in itertools.combinations(range(p),3):
                if flint.nmod_mat([vecs[a],vecs[b],vecs[c]],p).rank()<3: nd+=1
        D=[]
        if d%k==0:
            for g,_ in out: D.append(lemmaD(g,k,p))
        res.append((d,rk,nd,D))
    return res
