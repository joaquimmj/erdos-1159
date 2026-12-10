from mine import *
A=LD.allsets()
res=Counter(); clean=Counter(); cor2=Counter()
for p in A:
    P=pts(p); Ls=lines_of(p,P); ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
    Lset=[set(l) for l in Ls]
    for S in A[p]:
        s=len(S); d=s-p-1
        Ss=set(S); ld=[len(Ss&l) for l in Lset]
        # clean points on tangents (s<=2p)
        if s<=2*p:
            nonclean=set()
            for i in range(len(Ls)):
                if ld[i] in (2,3): nonclean|=Lset[i]
            mx=max(sum(1 for X in Ls[li] if X not in Ss and X not in nonclean) for li in range(len(Ls)) if ld[li]==1)
            clean[(p,s,d,mx)]+=1
        if s>2*p+1: continue
        for r in analyze(p,S,P,Ls,ctx):
            P0=r['P0']; G=r['G']
            tp={k:sum(1 for i in range(len(Ls)) if ld[i]==k and P0 not in Lset[i]) for k in (2,3,4)}
            # check fibre counts
            n1=sum(sum(1 for e in r['fib'][m].values() if e==1) for m in range(p))
            n2=sum(sum(1 for e in r['fib'][m].values() if e==2) for m in range(p))
            n3=sum(sum(1 for e in r['fib'][m].values() if e==3) for m in range(p))
            assert (n1,n2,n3)==(tp[2],tp[3],tp[4])
            D=G.discriminant('T')
            Dd={k[1]:int(c) for k,c in D.to_dict().items()}
            # univariate in M: ords at m in F_p
            import flint as F
            dp=F.nmod_poly([Dd.get(i,0) for i in range(max(Dd)+1)] if Dd else [0],p)
            ords=0
            for m in range(p):
                q=dp
                lin=F.nmod_poly([(-m)%p,1],p)
                while q!=0 and q(m)==0: q=q//lin; ords+=1
            lhs=(2*d*p-2*tp[2]-tp[3])
            assert lhs%3==0
            res[(p,s,d,d*(d-1),dp.degree(),ords,tp[3]+2*tp[4],lhs//3)]+=1
            # Corollary 2 inequality with cA=d,cB=0
            Dp=tp[2]+tp[3]
            cor2[(p,s, d*p <= Dp+1.5*d*(d-1))]+=1
for k in sorted(res): print('disc',k,res[k])
for k in sorted(clean): print('clean',k,clean[k])
for k in sorted(cor2): print('cor2',k,cor2[k])
