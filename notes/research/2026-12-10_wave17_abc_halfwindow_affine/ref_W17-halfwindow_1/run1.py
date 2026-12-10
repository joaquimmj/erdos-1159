from mine import *
import core
A=LD.allsets()
A[11]=A[11]+[json.load(open('/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/best_p11.json'))['points']]
res=Counter(); bad=[]
for p in A:
    P=pts(p); Ls=lines_of(p,P); ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
    seen=set()
    for S in A[p]:
        if tuple(sorted(S)) in seen: continue
        seen.add(tuple(sorted(S)))
        for r in analyze(p,S,P,Ls,ctx):
            d=r['d']; G=r['G']; s=r['s']
            # their G
            ctx2,R2=core.redei(p,r['aff']); G2,H2,rem=core.split(p,ctx2,R2)
            G2d={k:int(c) for k,c in G2.to_dict().items()}
            Gd={k:int(c) for k,c in G.to_dict().items()}
            same = (G2d==Gd)
            tdeg2=max(a+b for a,b in G2d); tdeg=max(a+b for a,b in Gd)
            # fibres of G2
            fibok=all(sorted(G2(ctx2.from_dict({(1,0):1}), ctx2.from_dict({(0,0):m})).to_dict().items())==sorted(G(ctx.from_dict({(1,0):1}),ctx.from_dict({(0,0):m})).to_dict().items()) for m in range(p)) if False else None
            f=G2.factor()
            cA=cB=cU=0; maxe=0
            for g,e in f[1]:
                dg=max(a for a,b in g.to_dict()); e=int(e); maxe=max(maxe,e)
                if e%3==1:cA+=dg
                elif e%3==2:cB+=dg
                cU+=dg*(e//3)
            res[(p,s,d,'same' if same else 'diff',tdeg2,tdeg,maxe)]+=1
for k in sorted(res): print(k,res[k])
