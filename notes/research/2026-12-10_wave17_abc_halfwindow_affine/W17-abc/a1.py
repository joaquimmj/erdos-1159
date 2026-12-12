import sys
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from load import *
from collections import Counter
import flint, itertools
def Gspecs(p,S,li,P,L,Ss):
    u=P[li]; Qi=[j for j in L[li] if j in Ss][0]; Q=P[Qi]
    aff,inf=affine_coords(p,S,u,Q)
    ctx,R=redei(p,aff)
    G,H,rem=split(p,ctx,R); assert not rem
    d=len(aff)-p
    D=G.to_dict()
    degM=max(k[1] for k in D)
    specs=[]
    for m in range(p):
        c=[0]*(d+1)
        for (i,j),v in D.items(): c[i]=(c[i]+int(v)*pow(m,j,p))%p
        specs.append(flint.nmod_poly(c,p))
    # pencil stats per m
    st=[]
    for m in range(p):
        cnt=Counter()
        for (a,b) in aff: cnt[(b-m*a)%p]+=1
        x=Counter(cnt.values())
        st.append((x[2],x[3],x[4]))
    return d,degM,specs,st,G
def rank(vecs,p):
    M=flint.nmod_mat([list(v) for v in vecs],p) if vecs else None
    return M.rank()
if __name__=='__main__':
    A=allsets()
    for p in A:
        P,L=inc(p)
        out=Counter(); dep=0; tri=0
        for S in A[p]:
            Ss=set(S); ld=loads(p,S)
            tang=[i for i in range(len(L)) if ld[i]==1][:2]
            for li in tang:
                d,degM,specs,st,G=Gspecs(p,S,li,P,L,Ss)
                vecs=[[int(specs[m].coeffs()[k]) if k<len(specs[m].coeffs()) else 0 for k in range(d+1)] for m in range(p)]
                r=flint.nmod_mat(vecs,p).rank()
                ndep=0
                for a,b,c in itertools.combinations(range(p),3):
                    if flint.nmod_mat([vecs[a],vecs[b],vecs[c]],p).rank()<3: ndep+=1
                out[(len(S),d,degM,r,ndep)]+=1
        print('p',p)
        for k in sorted(out): print('  s,d,degM,rank,#dep triples',k,out[k])
