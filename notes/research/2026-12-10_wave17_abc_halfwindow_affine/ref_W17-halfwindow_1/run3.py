from mine import *
A=LD.allsets(); res=Counter()
for p in (5,7):
    P=pts(p); Ls=lines_of(p,P); ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
    for S in A[p]:
        if len(S)<=2*p: continue
        for r in analyze(p,S,P,Ls,ctx):
            f=r['G'].factor(); me=max(int(e) for g,e in f[1])
            res[(p,r['s'],me,r['G'].total_degree())]+=1
print(res)
